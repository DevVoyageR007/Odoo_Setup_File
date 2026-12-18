# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""Conversation context — small on purpose.

Qwen3 0.6B has a limited usable window, so we keep at most
MAX_HISTORY exchanges per user (a system follow-up like "which ones
are overdue?" then works: the previous tool data is replayed as
context). Rows auto-expire after 24 h via the write_date check —
no cron needed.
"""
import json
import logging
from datetime import timedelta

from odoo import api, fields, models

_logger = logging.getLogger(__name__)

MAX_HISTORY = 4  # (user, assistant) pairs kept per user


class AiConversation(models.Model):
    _name = "usl_chatbot.conversation"
    _description = "AI assistant conversation (short-lived context)"
    _order = "write_date desc"

    user_id = fields.Many2one(
        "res.users", required=True, index=True, ondelete="cascade")
    messages_json = fields.Text(default="[]")
    last_tool = fields.Char()
    last_tool_json = fields.Text()
    # Entity memory (additive, step 2): the record the conversation is
    # "about" — {"model": "project.project", "id": 27, "name": "ERP
    # Development", "kind": "project"} — set by any tool that resolved a
    # record, survives tool turns, and backs pronoun/reference resolution
    # ("its tasks", "tar project", "ওটার task"). pending_choice holds a
    # numbered disambiguation list awaiting "1"/"2"/"first"/"prothom".
    last_entity = fields.Text(default="")
    pending_choice = fields.Text(default="")

    def _push(self, user_msg, assistant_msg, tool=None, tool_json=None,
              entity=None):
        """Append one exchange, trimming to MAX_HISTORY pairs."""
        self.ensure_one()
        try:
            hist = json.loads(self.messages_json or "[]")
        except ValueError:
            hist = []
        hist.append({"role": "user", "content": user_msg})
        hist.append({"role": "assistant", "content": assistant_msg})
        hist = hist[-(MAX_HISTORY * 2):]
        self.write({
            "messages_json": json.dumps(hist, ensure_ascii=False),
            "last_tool": tool or "",
            "last_tool_json": tool_json or "",
            # a new binding replaces the old; passing False clears it
            **({"last_entity": json.dumps(entity, ensure_ascii=False)}
               if entity else {}),
        })

    def entity_get(self):
        """Parsed last_entity dict or None."""
        try:
            e = json.loads(self.last_entity or "")
            return (e if isinstance(e, dict) and e.get("model")
                    and e.get("id") else None)
        except ValueError:
            return None

    def choice_get(self):
        try:
            c = json.loads(self.pending_choice or "")
            return c if isinstance(c, dict) and c.get("options") else None
        except ValueError:
            return None

    def choice_clear(self):
        if self.pending_choice:
            self.pending_choice = ""

    @api.model
    def _get_context(self, user, conversation_id=None):
        """Return (conversation_record or empty, history list, last tool
        dict or None) for the caller. Stale (>24h) rows are reused by
        rewrite rather than deleted."""
        conv = self.browse()
        if conversation_id:
            cand = self.browse(int(conversation_id)).exists()
            if cand and cand.user_id.id == user.id:
                conv = cand
        if not conv:
            conv = self.search(
                [("user_id", "=", user.id)], limit=1)
        if not conv:
            return self.create({"user_id": user.id}), [], None
        stale = conv.write_date < fields.Datetime.now() - timedelta(days=1)
        try:
            hist = json.loads(conv.messages_json or "[]")
        except ValueError:
            hist = []
        last_tool = None
        if conv.last_tool_json and not stale:
            try:
                last_tool = json.loads(conv.last_tool_json)
            except ValueError:
                last_tool = None
        if stale:
            conv.write({"messages_json": "[]", "last_tool": "",
                        "last_tool_json": "", "last_entity": "",
                        "pending_choice": ""})
            hist, last_tool = [], None
        return conv, hist, last_tool
