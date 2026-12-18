# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""usl_chatbot v2 tests: router corpus, entity memory, templates, scope
guard, number validation, and ACL behaviour of the tool registry."""
import json

from odoo import tests
from odoo.exceptions import AccessError


@tests.tagged('post_install', '-at_install')
class TestRouterCorpus(tests.TransactionCase):
    """25 labelled questions (subset of the eval corpus) — target ≥90%."""

    CORPUS = [
        ("Show my attendance today.", ("attendance_me", "attendance_summary")),
        ("Ajke koyjon present?", "attendance_today"),
        ("আজকে কয়জন কর্মচারী উপস্থিত?", "attendance_today"),
        ("How many employees are active?", "employee_count"),
        ("কয়জন কর্মচারী আছে?", "employee_count"),
        ("How many leaves do I have?", "leave_balance"),
        ("chuti koto baki?", "leave_balance"),
        ("ছুটি কত বাকি?", "leave_balance"),
        ("Show my pending tasks.", "my_tasks"),
        ("amar pending task dekhao", "my_tasks"),
        ("আমার বাকি কাজ কত?", "my_tasks"),
        ("Show overdue tasks.", "my_tasks"),
        ("Show project 27 pending tasks.", "project_tasks"),
        ("S00117 er task koyta?", "project_tasks"),
        ("inspect project S00117", "inspect_project"),
        ("Which project is currently active?", "list_projects"),
        ("Who is the project manager?", "inspect_project"),
        ("What invoices are unpaid?", "unpaid_invoices"),
        ("unpaid invoice koto?", "unpaid_invoices"),
        ("Show today's sales.", "sales_summary"),
        ("ajke sales koto?", "sales_summary"),
        ("General Ledger kothay?", "find_screen"),
        ("জেনারেল লেজার কোথায়?", "find_screen"),
        ("where is the trial balance?", "find_screen"),
        ("Show the CRM pipeline.", "crm_pipeline"),
    ]

    def test_router_accuracy(self):
        orch = self.env["ai.chat.orchestrator"]
        correct = 0
        misses = []
        for message, expected in self.CORPUS:
            got = orch._route(message, None, None)
            intent = got[0] if got else None
            ok_set = expected if isinstance(expected, tuple) else (expected,)
            if intent in ok_set:
                expected = intent  # for the miss message
            if intent == (expected if isinstance(expected, str) else expected):
                correct += 1
            else:
                misses.append(f"{message!r} → {intent} (want {expected})")
        self.assertGreaterEqual(
            correct / len(self.CORPUS), 0.9,
            f"router accuracy {correct}/{len(self.CORPUS)}; misses: {misses}")

    def test_scope_guard_refuses_off_topic(self):
        orch = self.env["ai.chat.orchestrator"]
        for message in ("What is the capital of France?",
                        "Write me a Python script",
                        "Who won the world cup?"):
            routed = orch._route(message, None, None)
            facts = orch._fact_hits(message)
            from odoo.addons.usl_chatbot.models.ai_chat_orchestrator import (
                _GREETING, _ERP_VOCAB)
            allowed = bool(routed or facts
                           or _GREETING.match(message.strip())
                           or _ERP_VOCAB.search(message))
            self.assertFalse(
                allowed, f"{message!r} must be refused (got {routed}/{facts})")

    def test_number_validation(self):
        orch = self.env["ai.chat.orchestrator"]
        data = {"tool": "my_tasks", "counts": {"remaining": 13}}
        self.assertTrue(orch._numbers_valid("You have 13 tasks.", data))
        self.assertFalse(orch._numbers_valid("You have 99 tasks.", data))

    def test_remaining_definition_consistent(self):
        from odoo.addons.usl_chatbot.models.ai_tools import (
            REMAINING_DEFINITION)
        self.assertIn("not done", REMAINING_DEFINITION)


@tests.tagged('post_install', '-at_install')
class TestToolsAndACL(tests.TransactionCase):
    def test_registry_entries(self):
        reg = self.env["usl_chatbot.ai_tools"].registry()
        for name in ("inspect_project", "project_tasks", "leave_balance",
                     "employee_count", "unpaid_invoices", "sales_summary",
                     "find_screen", "my_tasks"):
            self.assertIn(name, reg, f"tool {name} missing from registry")

    def test_tools_read_only_surface(self):
        """No tool handler may create/write/unlink (static contract)."""
        import inspect as pyinspect
        from odoo.addons.usl_chatbot.models import ai_tools
        src = pyinspect.getsource(ai_tools)
        for forbidden in (".create(", ".write(", ".unlink("):
            self.assertNotIn(
                forbidden, src,
                f"ai_tools must stay read-only — found {forbidden}")

    def test_group_gate_denies_non_members(self):
        """TransactionCase rolls back, so temporarily stripping the group
        from an existing user is a safe way to build a non-member (fresh
        user creation trips an unrelated calendar res.users bug)."""
        group = self.env.ref("usl_chatbot.group_usl_chatbot_user")
        user = self.env["res.users"].search(
            [("active", "=", True), ("share", "=", False)],
            limit=1)
        if group in user.all_group_ids:
            user.group_ids = [(3, group.id)]
        orch = self.env["ai.chat.orchestrator"].with_user(user)
        with self.assertRaises(AccessError):
            orch.handle_message("hello", None)

    def test_conversation_entity_roundtrip(self):
        conv = self.env["usl_chatbot.conversation"].create({
            "user_id": self.env.user.id,
            "last_entity": json.dumps({
                "model": "project.project", "id": 1,
                "name": "X", "kind": "project"}),
        })
        self.assertEqual(conv.entity_get()["id"], 1)
        conv.write({"last_entity": ""})
        self.assertIsNone(conv.entity_get())


@tests.tagged('post_install', '-at_install')
class TestEmployeeCompanyData(tests.TransactionCase):
    """Live-DB retrieval tests (real ORM, no mocks; rolled back)."""

    def setUp(self):
        super().setUp()
        # handle_message is group-gated — grant it to the test user
        # (TransactionCase rolls this back)
        group = self.env.ref("usl_chatbot.group_usl_chatbot_user")
        if group not in self.env.user.all_group_ids:
            self.env.user.group_ids = [(4, group.id)]
        self.dept = self.env["hr.department"].create({"name": "AuditDept X"})
        self.emp1 = self.env["hr.employee"].create(
            {"name": "AuditEmp One", "department_id": self.dept.id})
        self.emp2 = self.env["hr.employee"].create(
            {"name": "AuditEmp Two", "department_id": self.dept.id})
        self.Tools = self.env["usl_chatbot.ai_tools"]

    def _row_keys(self, result):
        return set(result["rows"][0].keys()) if result.get("rows") else set()

    def test_search_exact_name(self):
        r = self.Tools.tool_employee_search("AuditEmp One")
        self.assertEqual(r["counts"]["matches"], 1)
        self.assertEqual(r["rows"][0]["name"], "AuditEmp One")

    def test_search_no_match(self):
        r = self.Tools.tool_employee_search("ZzzNobody")
        self.assertEqual(r["counts"]["matches"], 0)
        self.assertEqual(r["rows"], [])

    def test_search_ambiguous(self):
        r = self.Tools.tool_employee_search("AuditEmp")
        self.assertEqual(r["counts"]["matches"], 2)
        self.assertIsNone(r.get("entity"))  # no blind binding on ambiguity

    def test_details_allowlist_only(self):
        r = self.Tools.tool_employee_details("employee AuditEmp One", None)
        self.assertEqual(r["rows"][0]["name"], "AuditEmp One")
        from odoo.addons.usl_chatbot.models.ai_tools import (
            EMPLOYEE_ROW_FIELDS)
        self.assertEqual(self._row_keys(r), set(EMPLOYEE_ROW_FIELDS))
        joined = str(r)
        for sensitive in ("bank", "private_address", "salary",
                          "net_wage", "birthday", "ssn", "passport"):
            self.assertNotIn(sensitive, joined.lower())

    def test_count_active(self):
        r = self.Tools.tool_employee_count(True)
        self.assertGreaterEqual(r["counts"]["employees"], 2)

    def test_department_filter(self):
        r = self.Tools.tool_employee_search(None, department="AuditDept")
        self.assertEqual(r["counts"]["matches"], 2)
        r2 = self.Tools.tool_employee_search(None, department="NoSuchDept")
        self.assertEqual(r2["counts"]["matches"], 0)
        self.assertIn("no department", r2.get("note", ""))

    def test_company_details_current(self):
        r = self.Tools.tool_company_details("current")
        self.assertEqual(r["scope"]["id"], self.env.company.id)
        from odoo.addons.usl_chatbot.models.ai_tools import (
            COMPANY_ROW_FIELDS)
        self.assertEqual(self._row_keys(r), set(COMPANY_ROW_FIELDS))

    def test_company_isolation_unauthorized(self):
        """A company NOT in the user's allowed set is unreachable.

        Run as a NON-admin user: the Odoo admin's company_ids grows with
        every new company, which is correct admin behaviour — isolation
        is about ordinary callers. Uses the live 'Shafi' user (these are
        live-DB tests; TransactionCase rolls everything back)."""
        shafi = self.env["res.users"].search(
            [("login", "=", "Shafi")], limit=1) \
            or self.env["res.users"].search(
                [("share", "=", False), ("id", "!=", 2)], limit=1)
        self.assertTrue(shafi, "need a non-admin user for isolation test")
        other = self.env["res.company"].create(
            {"name": "AuditUnauthorizedCo"})
        tools_as_user = self.Tools.with_user(shafi)
        r = tools_as_user.tool_company_details("AuditUnauthorizedCo")
        self.assertEqual(r.get("resolve"), "not_found_in_allowed")
        listing = tools_as_user.tool_list_companies()
        listed = {row["name"] for row in listing["rows"]}
        self.assertNotIn("AuditUnauthorizedCo", listed)
        self.assertIn(shafi.company_id.name, listed)  # only granted companies

    def test_router_picks_employee_company_tools(self):
        orch = self.env["ai.chat.orchestrator"]
        cases = [
            ("How many active employees are there?", "employee_count"),
            ("Show me the details of employee AuditEmp One.",
             "employee_details"),
            ("Show the companies I can access.", "list_companies"),
            ("What is the name and website of the current company?",
             "company_details"),
            ("Find employees in the AuditDept department.",
             "employee_search"),
            ("কয়জন কর্মচারী আছে?", "employee_count"),
        ]
        for message, expected in cases:
            got = orch._route(message, None, None)
            self.assertEqual(
                got[0] if got else None, expected,
                f"{message!r} routed to {got}")

    def test_answer_contains_real_record(self):
        orch = self.env["ai.chat.orchestrator"]
        r = orch.handle_message(
            "Show me the details of employee AuditEmp One.", None)
        self.assertIn("AuditEmp One", r["answer"])
        self.assertIn("AuditDept X", r["answer"])

    def test_bangla_variant_routes(self):
        orch = self.env["ai.chat.orchestrator"]
        got = orch._route("কোম্পানির নাম কী?", None, None)
        self.assertEqual(got[0] if got else None, "company_details")


@tests.tagged('post_install', '-at_install')
class TestAccountingLive(tests.TransactionCase):
    """Live accounting retrieval + PROOF results are DB-backed: values
    move when real posted records are added inside the rolled-back
    transaction (Phase 7 change-data evidence)."""

    def setUp(self):
        super().setUp()
        group = self.env.ref("usl_chatbot.group_usl_chatbot_user")
        if group not in self.env.user.all_group_ids:
            self.env.user.group_ids = [(4, group.id)]
        ICP = self.env["ir.config_parameter"].sudo()
        ICP.set_param("usl_chatbot.use_llm_planner", "0")
        ICP.set_param("usl_chatbot.answer_style", "template")
        self.Tools = self.env["usl_chatbot.ai_tools"]
        self.partner = self.env["res.partner"].create(
            {"name": "AuditTest Customer"})

    def _post_invoice(self, amount, move_type="out_invoice"):
        move = self.env["account.move"].create({
            "move_type": move_type,
            "partner_id": self.partner.id,
            "invoice_line_ids": [(0, 0, {
                "name": "AuditTest line",
                "quantity": 1,
                "price_unit": amount,
            })],
        })
        move.action_post()
        return move

    def _revenue(self, period="this_month"):
        return self.Tools.tool_revenue_summary(period)["counts"]["revenue"]

    def test_revenue_changes_with_posted_records(self):
        base = self._revenue()
        self._post_invoice(1000.0)
        after_invoice = self._revenue()
        self.assertAlmostEqual(after_invoice - base, 1000.0, places=2)
        self._post_invoice(400.0, move_type="out_refund")
        after_refund = self._revenue()
        self.assertAlmostEqual(after_refund - after_invoice, -400.0, places=2)

    def test_draft_not_counted(self):
        base = self._revenue()
        draft = self.env["account.move"].create({
            "move_type": "out_invoice",
            "partner_id": self.partner.id,
            "invoice_line_ids": [(0, 0, {
                "name": "draft only", "quantity": 1, "price_unit": 7777.0,
            })],
        })
        self.assertEqual(draft.state, "draft")
        self.assertAlmostEqual(self._revenue(), base, places=2)

    def test_last_month_period(self):
        r = self.Tools.tool_revenue_summary("last_month")
        self.assertIn("last month", r["scope"]["period"])

    def test_receivable_payable_from_posted_items(self):
        r0 = self.Tools.tool_receivable_summary()["counts"]["receivable"]
        self._post_invoice(500.0)
        r1 = self.Tools.tool_receivable_summary()["counts"]["receivable"]
        self.assertAlmostEqual(r1 - r0, 500.0, places=2)
        p = self.Tools.tool_payable_summary()
        self.assertIn("payable", p["counts"])

    def test_company_scope_unauthorized(self):
        """As a NON-admin caller (admin's company_ids auto-includes new
        companies in Odoo 19 — that is admin behaviour, not the tool's
        isolation), an unauthorized company never resolves."""
        shafi = self.env["res.users"].search(
            [("login", "=", "Shafi")], limit=1) \
            or self.env["res.users"].search(
                [("share", "=", False), ("id", "!=", 2)], limit=1)
        self.env["res.company"].create({"name": "AuditGhostCo"})
        r = self.Tools.with_user(shafi).tool_revenue_summary(
            "this_month", company_ref="AuditGhostCo")
        self.assertEqual(r.get("resolve"), "company_not_allowed")

    def test_gl_summary_shape_and_period(self):
        r = self.Tools.tool_gl_summary_v2("this_month")
        for key in ("debit", "credit", "balance"):
            self.assertIn(key, r["counts"])
        self.assertLessEqual(len(r["rows"]), 15)
        invalid = self.Tools.tool_gl_summary_v2("nonsense_period")
        self.assertIn("period", invalid["scope"])

    def test_router_accounting_selection(self):
        orch = self.env["ai.chat.orchestrator"]
        cases = [
            ("What is our revenue this month?", "revenue_summary"),
            ("Show total revenue for last month.", "revenue_summary"),
            ("How much money is receivable?", "receivable_summary"),
            ("How much money is payable?", "payable_summary"),
            ("Show unpaid customer invoices.", "unpaid_invoices"),
            ("এই মাসে আয় কত?", "revenue_summary"),
            ("got mas er revenue?", "revenue_summary"),
        ]
        for message, expected in cases:
            got = orch._route(message, None, None)
            self.assertEqual(
                got[0] if got else None, expected,
                f"{message!r} routed to {got}")

    def test_answer_template_carries_real_amount(self):
        """The template must show base+1234 — proving the figure tracks
        the database, not a canned number."""
        orch = self.env["ai.chat.orchestrator"]
        base = self._revenue()
        self._post_invoice(1234.0)
        r = orch.handle_message("What is our revenue this month?", None)
        self.assertIn(f"{base + 1234.0:,.2f}", r["answer"])
        self.assertIn(self.env.company.name, r["answer"])
