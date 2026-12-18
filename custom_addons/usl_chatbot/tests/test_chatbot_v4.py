# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""usl_chatbot v4 tests — dynamic query layer, full lists, attendance truth.

Run:  odoo-bin -d <testdb> --test-tags /usl_chatbot --stop-after-init
The LLM is mocked (scripted planner JSON); no Ollama needed.
"""
import json
from datetime import timedelta
from unittest.mock import patch

from odoo import fields, tests
from odoo.addons.usl_chatbot.models import ai_query_spec as QS


@tests.tagged('post_install', '-at_install')
class TestDynamicQuery(tests.TransactionCase):

    def setUp(self):
        super().setUp()
        group = self.env.ref("usl_chatbot.group_usl_chatbot_user")
        if group not in self.env.user.all_group_ids:
            self.env.user.group_ids = [(4, group.id)]
        ICP = self.env["ir.config_parameter"].sudo()
        ICP.set_param("usl_chatbot.use_llm_planner", "1")
        ICP.set_param("usl_chatbot.answer_style", "template")
        self.Orch = self.env["ai.chat.orchestrator"]
        self.Query = self.env["usl_chatbot.ai_query"]
        self.LlmCls = type(self.env["usl_chatbot.llm_client"])
        self.dept = self.env["hr.department"].create({"name": "ZzQA Audit"})
        Emp = self.env["hr.employee"]
        self.e1 = Emp.create({"name": "ZzAudit Rahim", "department_id": self.dept.id})
        self.e2 = Emp.create({"name": "ZzAudit Karim", "department_id": self.dept.id})

    def _plan_chat(self, planner_json):
        def fake(this, messages, format_schema=None, options=None,
                 timeout=None, model=None):
            return planner_json if format_schema else "narration"
        return patch.object(self.LlmCls, "chat", fake)

    # -- the user's failing message ---------------------------------------
    def test_all_employee_list_via_planner(self):
        plan = json.dumps({"intent": "query", "function": "none", "args": {},
                           "fact": 0, "ask": "none",
                           "query": {"dataset": "employee", "op": "list",
                                     "limit": "all"}})
        with self._plan_chat(plan):
            r = self.Orch.handle_message("all employee list")
        self.assertEqual(r["tool_used"], "query_data")
        self.assertIn("ZzAudit Rahim", r["answer"])
        self.assertIn("ZzAudit Karim", r["answer"])

    def test_employee_search_without_args_lists_everyone(self):
        res = self.env["usl_chatbot.ai_tools"].tool_employee_search()
        self.assertGreaterEqual(res["counts"]["matches"], 2)
        self.assertTrue(res["rows"])

    def test_department_filter_and_count(self):
        q = QS.sanitize_query({
            "dataset": "employee", "op": "list", "limit": "all",
            "filters": [{"field": "department", "cmp": "contains",
                         "value": "ZzQA"}]}, "employees in ZzQA")
        res = self.Query.run(q)
        self.assertEqual(res["counts"]["total"], 2)
        q = QS.sanitize_query({
            "dataset": "employee", "op": "count",
            "filters": [{"field": "department", "cmp": "contains",
                         "value": "ZzQA"}]}, "how many employees in ZzQA")
        self.assertEqual(self.Query.run(q)["counts"]["total"], 2)

    def test_group_by_department(self):
        q = QS.sanitize_query({"dataset": "employee", "op": "group",
                               "group_by": "department"}, "count by department")
        rows = {r["group"]: r["count"] for r in self.Query.run(q)["rows"]}
        self.assertEqual(rows.get("ZzQA Audit"), 2)

    def test_hallucinated_filter_is_reported_not_applied(self):
        q = QS.sanitize_query({
            "dataset": "employee", "op": "list",
            "filters": [{"field": "department", "cmp": "contains",
                         "value": "Mars Colony"}]}, "employees in ZzQA")
        res = self.Query.run(q)
        self.assertTrue(res["scope"].get("ignored"))

    def test_catalog_never_exposes_sensitive_fields(self):
        banned = ("wage", "salary", "bank", "identification", "passport",
                  "birthday", "private", "ssnid", "pin", "barcode", "gender",
                  "marital", "children", "km_home", "visa", "permit",
                  "emergency")
        for name, d in QS.DATASETS.items():
            for f in d["fields"]:
                self.assertFalse(any(b in f.path.lower() for b in banned),
                                 f"{name}.{f.name} -> {f.path}")

    def test_every_dataset_resolves_or_is_cleanly_unavailable(self):
        for name in QS.DATASET_NAMES:
            Model, d, usable = self.Query._dataset(name)
            if Model is None:
                continue              # module/field absent in this DB: fine
            q = QS.sanitize_query({"dataset": name, "op": "count"}, "x")
            self.assertIn("total", self.Query.run(q)["counts"])

    def test_read_only_source(self):
        import inspect
        from odoo.addons.usl_chatbot.models import ai_query
        src = inspect.getsource(ai_query)
        for bad in (".create(", ".write(", ".unlink(", "sudo(", "execute("):
            self.assertNotIn(bad, src)


@tests.tagged('post_install', '-at_install')
class TestAttendanceTruth(tests.TransactionCase):
    """v3 counted attendance rows left OPEN since earlier days as 'present
    today' (so '33 vs 38', and 23:xx check-ins shown for today)."""

    def setUp(self):
        super().setUp()
        self.Tools = self.env["usl_chatbot.ai_tools"]
        self.emp_today = self.env["hr.employee"].create({"name": "ZzAtt Today"})
        self.emp_stale = self.env["hr.employee"].create({"name": "ZzAtt Stale"})
        now = fields.Datetime.now()
        Att = self.env["hr.attendance"]
        Att.create({"employee_id": self.emp_today.id,
                    "check_in": now - timedelta(minutes=5)})
        Att.create({"employee_id": self.emp_stale.id,
                    "check_in": now - timedelta(days=2),
                    "check_out": False})

    def test_old_open_attendance_is_not_present_today(self):
        res = self.Tools.with_context(usl_full=True).tool_attendance_today()
        names = {r["name"] for r in res["rows"]}
        self.assertIn("ZzAtt Today", names)
        self.assertNotIn("ZzAtt Stale", names)
        self.assertGreaterEqual(res["counts"]["open_earlier"], 1)
        self.assertIn("ZzAtt Stale",
                      {r["name"] for r in res["open_earlier_rows"]})

    def test_stale_employee_counts_as_absent_today(self):
        names = {r["name"] for r in
                 self.env["usl_chatbot.ai_tools"].with_context(usl_full=True)
                 .tool_attendance_absent()["rows"]}
        self.assertIn("ZzAtt Stale", names)

    def test_today_period_equals_today_tool(self):
        a = self.Tools.tool_attendance_today()["counts"]["present"]
        b = self.Tools.tool_attendance_period("today")["counts"]["present"]
        self.assertEqual(a, b)

    def test_full_context_lifts_row_cap(self):
        full = self.Tools.with_context(usl_full=True).tool_attendance_today()
        self.assertLessEqual(len(self.Tools.tool_attendance_today()["rows"]), 15)
        self.assertGreaterEqual(len(full["rows"]),
                                len(self.Tools.tool_attendance_today()["rows"]))
