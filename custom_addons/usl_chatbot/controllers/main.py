# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""Session-cookie JSON-RPC endpoint (kept from the original prototype).

Phase-1 testing happens through usl_api's JWT endpoint
(/api/v1/ai/chat — see usl_api/controllers/ai.py); this controller
remains for Odoo-web / any same-session caller.
"""
import logging

from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class AiChatController(http.Controller):

    # Permission gate: the assistant (icon + endpoints) is opt-in per
    # user via the "AI Assistant User" group (Settings → Users). The
    # systray icon hides itself client-side; this closes the direct
    # call path for anyone not granted the group.
    @staticmethod
    def _ensure_ai_access():
        return request.env.user.has_group(
            "usl_chatbot.group_usl_chatbot_user")

    @http.route("/ai/chat", type="json", auth="user", methods=["POST"],
                csrf=False)
    def chat(self, message=None, conversation_id=None, context=None,
             **kwargs):
        if not self._ensure_ai_access():
            return {"error": "you do not have access to the AI assistant"}
        if not message or not str(message).strip():
            return {"error": "message is required"}
        # optional UI context {model, record_id} — validated server-side
        ctx = None
        if isinstance(context, dict) and context.get("model") \
                and context.get("record_id") is not None:
            ctx = {"model": str(context["model"])[:64],
                   "id": context["record_id"]}
        try:
            return request.env["ai.chat.orchestrator"].handle_message(
                str(message).strip(),
                conversation_id=int(conversation_id)
                if conversation_id else None,
                context=ctx,
            )
        except Exception as exc:  # noqa: BLE001 — never leak internals
            _logger.error("ai chat failed: %s", exc, exc_info=True)
            return {"error": "assistant is temporarily unavailable"}

    @http.route("/ai/warmup", type="json", auth="user", methods=["POST"],
                csrf=False)
    def warmup(self, **kwargs):
        """Fire-and-forget from the panel's first open: loads the model
        and primes Ollama's prompt cache so the first real question is
        not the slow one."""
        if not self._ensure_ai_access():
            return {"error": "you do not have access to the AI assistant"}
        try:
            return {"ok": bool(request.env["ai.chat.orchestrator"].warmup())}
        except Exception:  # noqa: BLE001
            return {"ok": False}

    @http.route("/ai/status", type="json", auth="user", methods=["POST"],
                csrf=False)
    def status(self, **kwargs):
        if not self._ensure_ai_access():
            return {"error": "you do not have access to the AI assistant"}
        return request.env["usl_chatbot.llm_client"].health()
