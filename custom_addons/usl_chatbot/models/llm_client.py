# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""Ollama client — single place that knows how to reach the local LLM.

Configuration lives in System Parameters (Settings → Technical → System
Parameters), following the project convention — nothing hardcoded:

    usl_chatbot.ollama_url   default http://localhost:11434
    usl_chatbot.ollama_model default qwen3:0.6b
    usl_chatbot.ollama_timeout default 60 (seconds)
    usl_chatbot.ollama_num_ctx default 4096 (the planner prompt alone is
                               ~1.5k tokens; the old 2048 would truncate it)

Swap the model later by editing the parameter — no code change.

Transport is plain `requests` HTTP (declared in the manifest's external_dependencies).
"""
import json
import logging

import requests

from odoo import api, models
from odoo.exceptions import AccessError

_logger = logging.getLogger(__name__)

DEFAULT_URL = "http://localhost:11434"
DEFAULT_MODEL = "qwen3:0.6b"
DEFAULT_TIMEOUT = 60
DEFAULT_NUM_CTX = 4096


class LlmClient(models.AbstractModel):
    """Thin Ollama wrapper. All prompts go through here so token usage
    and errors are logged in exactly one place."""

    _name = "usl_chatbot.llm_client"
    _description = "Ollama LLM Client"

    @api.model
    def _config(self):
        ICP = self.env["ir.config_parameter"].sudo()
        return {
            "url": (ICP.get_param("usl_chatbot.ollama_url", DEFAULT_URL)
                    or DEFAULT_URL).rstrip("/"),
            "model": ICP.get_param("usl_chatbot.ollama_model", DEFAULT_MODEL)
                    or DEFAULT_MODEL,
            "timeout": int(ICP.get_param(
                "usl_chatbot.ollama_timeout", DEFAULT_TIMEOUT) or DEFAULT_TIMEOUT),
            "num_ctx": int(ICP.get_param(
                "usl_chatbot.ollama_num_ctx", DEFAULT_NUM_CTX)
                or DEFAULT_NUM_CTX),
        }

    @api.model
    def chat(self, messages, format_schema=None, options=None, timeout=None,
             model=None):
        """One non-streaming Ollama chat call → message content string.

        format_schema: JSON-schema dict constrains the output (routing).
        options: e.g. {"temperature": 0}.
        model: optional per-call model override (e.g. a larger model for
        the planner only — usl_chatbot.planner_model).
        timeout: per-call override (seconds); defaults to the system
        parameter. The orchestrator uses it to keep a first call +
        degenerate-retry inside ONE configured timeout — the frontend
        aborts the chat request at exactly that budget.
        Raises LlmError on any failure — callers convert to a safe reply.

        Speed budget (CPU-only box, ~9 tok/s on qwen3:1.7b): generation
        length dominates latency — an uncapped ramble is what made
        answers take minutes. The defaults below enforce the prompt's
        own "2-4 sentences" rule at the engine level:
          num_predict 256 — hard stop; a 10-item task list still fits.
          num_ctx 4096  — configurable (usl_chatbot.ollama_num_ctx). The
                          planner prompt (tool catalogue + examples) is
                          ~1.5k tokens, narration prompts ~0.8k. Keep it
                          the SAME for every call: changing num_ctx
                          between requests makes Ollama reload the model.
          keep_alive 30m — the model stays resident between questions
                          (a cold reload of 1.4 GB costs 5-15 s).
        Caller options win over these defaults.
        """
        cfg = self._config()
        # repeat/frequency/presence penalties: with thinking disabled,
        # qwen3:1.7b occasionally falls into a degenerate loop (the same
        # clause 5x in a row) — measured fix, same answers otherwise.
        merged = {
            "num_predict": 256,
            "num_ctx": cfg["num_ctx"],
            "repeat_penalty": 1.15,
            "frequency_penalty": 0.4,
            "presence_penalty": 0.3,
            **(options or {}),
        }
        payload = {
            "model": model or cfg["model"],
            "messages": messages,
            "stream": False,
            "think": False,
            "keep_alive": "30m",
            "options": merged,
        }
        if format_schema:
            payload["format"] = format_schema
        try:
            resp = requests.post(
                cfg["url"] + "/api/chat", json=payload,
                timeout=timeout or cfg["timeout"],
            )
            resp.raise_for_status()
            body = resp.json()
            content = body["message"]["content"]
            # num_predict stop: mark the cut instead of ending mid-word
            if body.get("done_reason") == "length" and content:
                content = content.rstrip() + " …"
            _logger.info(
                "usl_chatbot llm ok model=%s in_msgs=%d out_chars=%d",
                cfg["model"], len(messages), len(content or ""),
            )
            return content
        except requests.RequestException as exc:
            _logger.error("usl_chatbot llm unreachable: %s", exc)
            raise LlmError("assistant is offline") from None
        except (KeyError, ValueError) as exc:
            _logger.error("usl_chatbot llm malformed response: %s", exc)
            raise LlmError("assistant returned an unreadable answer") from None

    @api.model
    def warmup(self, messages, options=None):
        """Fire a tiny request so the model + the static planner prompt
        prefix are resident before the first real question. Never raises."""
        try:
            self.chat(messages, options={"num_predict": 1, **(options or {})})
            return True
        except LlmError:
            return False

    @api.model
    def health(self):
        """Cheap probe for the /ai/status endpoint."""
        # Same model-layer gate as ai.chat.orchestrator.handle_message:
        # callable via /web/dataset/call_kw by any logged-in user, so
        # the group is enforced here too.
        if not self.env.user.has_group(
                "usl_chatbot.group_usl_chatbot_user"):
            raise AccessError("You do not have access to the AI Assistant.")
        cfg = self._config()
        try:
            r = requests.get(cfg["url"] + "/api/tags", timeout=5)
            r.raise_for_status()
            models_ = [m.get("name") for m in r.json().get("models", [])]
            return {
                "ollama": "up",
                "model": cfg["model"],
                "model_available": cfg["model"] in models_,
            }
        except requests.RequestException:
            return {"ollama": "down", "model": cfg["model"],
                    "model_available": False}


class LlmError(Exception):
    """Raised on any LLM-side failure; never leaks internals."""
