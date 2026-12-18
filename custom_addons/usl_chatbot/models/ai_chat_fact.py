# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""Curated UniERP knowledge — facts-in-prompt, no vectors.

Admin-editable rows (bilingual, keyword-scored by the orchestrator's
_fact_hits) ground "how do I / where is" questions in real UniERP
knowledge instead of the 1.7B model's pretrained generalities. Menu
paths are real ir.ui.menu paths captured at seed time; navigation
lookups at runtime go through ai_tools.tool_find_screen against the
LIVE menu tree, never this static text.
"""
from odoo import api, fields, models


class AiChatFact(models.Model):
    _name = "usl_chatbot.fact"
    _description = "UniERP AI Assistant curated knowledge fact"
    _order = "module, sequence, title"

    sequence = fields.Integer(default=10)
    title = fields.Char(required=True, index=True)
    keywords_en = fields.Char(
        help="Space-separated English/Banglish keywords for scoring")
    keywords_bn = fields.Char(
        help="Space-separated Bangla keywords (Banglish included)")
    answer_en = fields.Text(required=True)
    answer_bn = fields.Text()
    module = fields.Char(index=True)
    menu_path = fields.Char(
        help="Real Odoo menu path (informational)")
    active = fields.Boolean(default=True)

    @api.model
    def refresh_menu_facts(self):
        """Create/refresh navigation facts from the LIVE ir.ui.menu tree —
        menu knowledge must come from the database, never be invented."""
        menus = self.env["ir.ui.menu"].search([])

        def _path(menu):
            parts, cur, depth = [], menu, 0
            while cur and depth < 4:
                parts.append(cur.name)
                cur = cur.parent_id
                depth += 1
            return " › ".join(reversed(parts))

        existing = {f.title for f in self.search([])}
        created = 0
        for menu in menus:
            name = (menu.name or "").strip()
            if len(name) < 4 or menu.parent_id.id is False:
                continue
            title = f"Menu: {name}"
            if title in existing:
                continue
            self.create({
                "title": title,
                "keywords_en": name.lower(),
                "keywords_bn": name,
                "answer_en": f"'{name}' is at: {_path(menu)}",
                "answer_bn": f"'{name}' মেনু পাথ: {_path(menu)}",
                "module": "navigation",
                "menu_path": _path(menu),
                "sequence": 500,
            })
            created += 1
        return created
