# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""usl_chatbot v3 tests — LLM planner path, with the LLM mocked.

The planner is exercised with a scripted `llm_client.chat`, so these tests
are deterministic and need no running Ollama. They cover the regressions
found in the v2 audit: free-text routing, project named without the word
"project", datetime-slicing crash in attendance tools, capped invoice
counts, and non-confirmed orders counted as sales.
"""
import json
from datetime import timedelta
from unittest.mock import patch

from odoo import fields, tests
from odoo.addons.usl_chatbot.models.llm_client import LlmError


def _plan(function="none", intent="function_call", args=None, fact=0,
          ask="none"):
    return json.dumps({"intent": intent, "function": function,
                       "args": args or {}, "fact": fact, "ask": ask})


@tests.tagged('post_install', '-at_install')
class TestPlannerPath(tests.TransactionCase):

    def setUp(self):
        super().setUp()
        group = self.env.ref("usl_chatbot.group_usl_chatbot_user")
        if group not in self.env.user.all_group_ids:
            self.env.user.group_ids = [(4, group.id)]
        ICP = self.env["ir.config_parameter"].sudo()
        ICP.set_param("usl_chatbot.use_llm_planner", "1")
        ICP.set_param("usl_chatbot.narrate_mode", "auto")
        self.Orch = self.env["ai.chat.orchestrator"]
        self.LlmCls = type(self.env["usl_chatbot.llm_client"])

    def _ask(self, message, planner_json=None, down=False):
        def fake_chat(this, messages, format_schema=None, options=None,
                      timeout=None, model=None):
            if down:
                raise LlmError("assistant is offline")
            if format_schema:
                return planner_json
            return "narration"
        with patch.object(self.LlmCls, "chat", fake_chat):
            return self.Orch.handle_message(message)

    # -- the user's reported bug: "koyta remaining" for a named project --
    def test_named_project_remaining_count(self):
        proj = self.env["project.project"].create(
            {"name": "ZzAudit Alpha Project"})
        Task = self.env["project.task"]
        Task.create({"name": "t1", "project_id": proj.id})
        Task.create({"name": "t2", "project_id": proj.id})
        done = Task.create({"name": "t3", "project_id": proj.id})
        done.state = "1_done"
        r = self._ask(
            "ZzAudit Alpha Project e koyta task baki ache?",
            _plan("project_tasks", args={
                "project": "ZzAudit Alpha Project",
                "task_filter": "remaining"}))
        self.assertEqual(r["tool_used"], "project_tasks")
        self.assertIn("2", r["answer"])       # remaining
        self.assertIn("3", r["answer"])       # total
        self.assertIn("ZzAudit Alpha Project", r["answer"])

    def test_followup_pronoun_uses_bound_project(self):
        proj = self.env["project.project"].create({"name": "ZzAudit Beta"})
        self.env["project.task"].create(
            {"name": "late", "project_id": proj.id,
             "date_deadline": fields.Datetime.now() - timedelta(days=2)})
        self._ask("ZzAudit Beta tasks", _plan(
            "project_tasks", args={"project": "ZzAudit Beta"}))
        r = self._ask("and its overdue ones?", _plan(
            "project_tasks", args={"task_filter": "overdue"}))
        self.assertIn("ZzAudit Beta", r["answer"])

    def test_hallucinated_project_is_not_searched(self):
        r = self._ask("koyta task baki ache?", _plan(
            "project_tasks", args={"project": "Totally Invented Name"}))
        self.assertIn("project", r["answer"].lower())  # asks which project

    # -- scope / safety ---------------------------------------------------
    def test_out_of_scope_refused_without_tool(self):
        r = self._ask("What is the capital of France?",
                      _plan(intent="out_of_scope"))
        self.assertEqual(r["tool_used"], "refused")

    def test_function_outside_whitelist_is_rejected(self):
        # a made-up function name fails schema validation → v2 fallback
        r = self._ask("drop all tables", json.dumps({
            "intent": "function_call", "function": "unlink_everything",
            "args": {}, "fact": 0, "ask": "none"}))
        self.assertNotEqual(r.get("tool_used"), "unlink_everything")

    def test_llm_down_falls_back_to_v2_router(self):
        r = self._ask("Show my pending tasks", down=True)
        self.assertEqual(r["tool_used"], "my_tasks")

    def test_kill_switch(self):
        self.env["ir.config_parameter"].sudo().set_param(
            "usl_chatbot.use_llm_planner", "0")
        called = []
        orig = self.LlmCls.chat

        def spy(this, messages, format_schema=None, **kw):
            called.append(bool(format_schema))
            return orig(this, messages, format_schema=format_schema, **kw)
        with patch.object(self.LlmCls, "chat", spy):
            try:
                self.Orch.handle_message("Show my pending tasks")
            except Exception:  # noqa: BLE001 — no Ollama in CI is fine
                pass
        self.assertNotIn(True, called)  # planner (schema) call never made


@tests.tagged('post_install', '-at_install')
class TestToolRegressions(tests.TransactionCase):
    """Bugs confirmed in the v2 source audit."""

    def setUp(self):
        super().setUp()
        self.Tools = self.env["usl_chatbot.ai_tools"]

    def test_attendance_tools_do_not_crash_on_real_rows(self):
        """v2 sliced datetime objects (a.check_in[11:16]) → TypeError as
        soon as ONE attendance row existed."""
        emp = self.env["hr.employee"].search(
            [("user_id", "=", self.env.uid)], limit=1) or \
            self.env["hr.employee"].create(
                {"name": "ZzAudit Me", "user_id": self.env.uid})
        now = fields.Datetime.now()
        self.env["hr.attendance"].create({
            "employee_id": emp.id,
            "check_in": now - timedelta(hours=2),
            "check_out": now - timedelta(hours=1)})
        today = self.Tools.tool_attendance_today()
        mine = self.Tools.tool_attendance_me()
        self.assertGreaterEqual(today["counts"]["present"], 1)
        self.assertTrue(mine["rows"])
        self.assertRegex(mine["rows"][0]["in"], r"^\d\d:\d\d$")

    def test_unpaid_invoice_count_is_not_capped_at_15(self):
        partner = self.env["res.partner"].create({"name": "ZzAudit Cust"})
        base = self.Tools.tool_unpaid_invoices()["counts"]["count"]
        for _i in range(17):
            m = self.env["account.move"].create({
                "move_type": "out_invoice", "partner_id": partner.id,
                "invoice_line_ids": [(0, 0, {
                    "name": "x", "quantity": 1, "price_unit": 10.0})]})
            m.action_post()
        r = self.Tools.tool_unpaid_invoices()
        self.assertEqual(r["counts"]["count"], base + 17)
        self.assertLessEqual(len(r["rows"]), 15)
        self.assertGreaterEqual(r["counts"]["total_due"], 170.0)

    def test_overdue_subset_of_unpaid(self):
        u = self.Tools.tool_unpaid_invoices()["counts"]["count"]
        o = self.Tools.tool_overdue_invoices()["counts"]["count"]
        self.assertLessEqual(o, u)

    def test_sales_summary_counts_only_confirmed_orders(self):
        partner = self.env["res.partner"].create({"name": "ZzAudit SO"})
        base = self.Tools.tool_sales_summary("today")["counts"]["orders"]
        self.env["sale.order"].create({"partner_id": partner.id})  # draft
        self.assertEqual(
            self.Tools.tool_sales_summary("today")["counts"]["orders"], base)

    def test_registry_has_v3_tools(self):
        reg = self.Tools.registry()
        for name in ("attendance_absent", "overdue_invoices", "unpaid_bills",
                     "invoice_lookup", "employee_tasks"):
            self.assertIn(name, reg)

    def test_planner_catalog_matches_registry(self):
        """Every tool the planner can name must exist in the registry or be
        dispatched explicitly by the orchestrator."""
        from odoo.addons.usl_chatbot.models import ai_planner
        reg = set(self.Tools.registry())
        explicit = {"gl_summary", "attendance_me", "project_tasks",
                    "inspect_project", "employee_tasks", "employee_details",
                    "employee_search", "company_details", "find_screen",
                    "knowledge_search", "sales_summary", "revenue_summary",
                    "receivable_summary", "payable_summary", "unpaid_invoices",
                    "overdue_invoices", "unpaid_bills", "invoice_lookup",
                    "employee_count"}
        for name in ai_planner.TOOL_NAMES:
            self.assertTrue(name in reg or name in explicit,
                            f"planner tool {name} has no executor")
