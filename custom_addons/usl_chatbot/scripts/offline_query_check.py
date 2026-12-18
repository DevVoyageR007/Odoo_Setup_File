"""Offline (no Odoo, no Ollama) verification of the dynamic query layer.

    python3 scripts/offline_query_check.py

Loads the REAL ai_query_spec / ai_tools / ai_query source with an odoo stub,
a zoneinfo-backed pytz shim and a ~100-line fake ORM, then checks:
  * spec validation (grounding, enum, type coercion, ignored filters)
  * number / date / selection coercion
  * the executor: list / count / sum / group, "all" cap, company scope,
    sensitive fields absent, hallucinated filters reported not applied
It proves the LOGIC; run tests/test_chatbot_v4.py inside Odoo for the real ORM.
"""
import importlib.util
import os
import sys
import types
from datetime import date, datetime, timedelta, tzinfo
from zoneinfo import ZoneInfo

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ── odoo + pytz stubs ──────────────────────────────────────────────────
class AccessError(Exception):
    pass


def _mod(name, **attrs):
    m = types.ModuleType(name)
    m.__dict__.update(attrs)
    sys.modules[name] = m
    return m


class _Base:
    pass


_F = lambda *a, **k: None  # noqa: E731
_mod("odoo.api", model=lambda f: f)
_mod("odoo.fields", Many2one=_F, Text=_F, Char=_F, Integer=_F, Boolean=_F,
     Selection=_F,
     Datetime=types.SimpleNamespace(now=lambda: datetime.utcnow()),
     Date=types.SimpleNamespace(
         today=lambda: date.today(),
         to_date=lambda d: d.date() if isinstance(d, datetime) else d))
_mod("odoo.models", Model=_Base, AbstractModel=_Base)
_mod("odoo.exceptions", AccessError=AccessError, ValidationError=Exception)
odoo = _mod("odoo", api=sys.modules["odoo.api"], fields=sys.modules["odoo.fields"],
            models=sys.modules["odoo.models"], exceptions=sys.modules["odoo.exceptions"])
odoo.__path__ = []


class _UTC(tzinfo):
    def utcoffset(self, dt):
        return timedelta(0)

    def tzname(self, dt):
        return "UTC"

    def dst(self, dt):
        return timedelta(0)

    def localize(self, dt):
        return dt.replace(tzinfo=self)


class _ZI(ZoneInfo):
    def localize(self, dt):
        return dt.replace(tzinfo=self)


_mod("pytz", utc=_UTC(), timezone=lambda n: _ZI(n),
     UnknownTimeZoneError=KeyError)
for n in ("odoo.addons", "odoo.addons.usl_chatbot", "odoo.addons.usl_chatbot.models"):
    m = types.ModuleType(n)
    m.__path__ = []
    sys.modules[n] = m


def load(name):
    spec = importlib.util.spec_from_file_location(
        f"odoo.addons.usl_chatbot.models.{name}",
        os.path.join(BASE, "models", name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


QS = load("ai_query_spec")
tools_mod = load("ai_tools")
Q = load("ai_query")


# ── tiny fake ORM ──────────────────────────────────────────────────────
class Rec:
    def __init__(self, model, **vals):
        self._model, self._vals = model, vals
        self._name = model
        self.id = vals.get("id", id(self) % 10 ** 6)
        self.display_name = vals.get("name") or vals.get("display_name") or ""

    def __getitem__(self, k):
        v = self._vals.get(k, False)
        return v

    def __bool__(self):
        return True

    def mapped(self, k):
        return [self._vals.get(k)]


class RS(list):
    def mapped(self, k):
        return [r.display_name if k == "display_name" else r[k] for r in self]

    def __bool__(self):
        return len(self) > 0


class Sel:
    def __init__(self, options):
        self.options, self.store, self.selection = options, True, options

    def _description_selection(self, env):
        return self.options


class Plain:
    store = True
    selection = None


def _get(rec, path):
    v = rec
    for part in path.split("."):
        if v is False or v is None:
            return False
        v = v[part] if isinstance(v, Rec) else False
    return v


def _match(rec, term):
    path, op, val = term
    v = _get(rec, path)
    disp = v.display_name if isinstance(v, Rec) else v
    if isinstance(v, RS):
        disp = " ".join(r.display_name for r in v)
    if op == "ilike":
        return str(val).lower() in str(disp or "").lower()
    if op == "not ilike":
        return str(val).lower() not in str(disp or "").lower()
    ident = v.id if isinstance(v, Rec) else v
    if op == "=":
        return ident == val if not isinstance(v, bool) else v == val
    if op == "!=":
        return ident != val
    if op == "in":
        return ident in val
    if op == "not in":
        return ident not in val
    if v in (False, None):
        return False
    if isinstance(val, str) and isinstance(v, date) and not isinstance(v, datetime):
        val = date.fromisoformat(val)   # Odoo accepts ISO strings for date fields
    return {"<": v < val, "<=": v <= val, ">": v > val, ">=": v >= val}[op]


class FakeModel:
    def __init__(self, name, records, fields):
        self._name, self.records, self._fields = name, records, fields

    def _filter(self, domain):
        terms, out, i = [], [], 0
        flat = [t for t in domain if t != "|"]
        has_or = "|" in domain
        for r in self.records:
            if has_or:  # only the pattern "|", a, b, rest...
                idx = domain.index("|")
                a, b = domain[idx + 1], domain[idx + 2]
                rest = domain[:idx] + domain[idx + 3:]
                ok = (_match(r, a) or _match(r, b)) and all(_match(r, t) for t in rest)
            else:
                ok = all(_match(r, t) for t in flat)
            if ok:
                out.append(r)
        return out

    def search(self, domain, order=None, limit=None):
        rs = self._filter(domain)
        return RS(rs[:limit] if limit else rs)

    def search_count(self, domain):
        return len(self._filter(domain))


class Company:
    id, name = 1, "UNISOFT SYSTEMS LIMITED"
    currency_id = types.SimpleNamespace(name="BDT")


class FakeEnv(dict):
    def __init__(self):
        super().__init__()
        self.company = Company()
        self.user = types.SimpleNamespace(tz="Asia/Dhaka")
        self.context = {}

    def __contains__(self, k):
        return dict.__contains__(self, k)


def build_env():
    env = FakeEnv()
    dep = lambda n: Rec("hr.department", name=n)  # noqa: E731
    qa, hr, dev = dep("QA"), dep("Human Resources HR"), dep("Development")
    comp = lambda: Rec("res.company", id=1, name="UNISOFT")  # noqa: E731
    other = Rec("res.company", id=2, name="OTHER CO")
    emps = [
        Rec("hr.employee", name="Rahim Uddin", department_id=qa, job_id=Rec("j", name="QA Engineer"),
            parent_id=False, work_email="rahim@x.com", mobile_phone="017", company_id=comp(), active=True),
        Rec("hr.employee", name="Karim Ali", department_id=qa, job_id=Rec("j", name="QA Lead"),
            parent_id=Rec("hr.employee", name="Boss"), work_email="", mobile_phone="", company_id=comp(), active=True),
        Rec("hr.employee", name="Sumaiya Akter", department_id=hr, job_id=Rec("j", name="HR Exec"),
            parent_id=False, work_email="", mobile_phone="", company_id=comp(), active=True),
        Rec("hr.employee", name="Dev One", department_id=dev, job_id=False, parent_id=False,
            work_email="", mobile_phone="", company_id=comp(), active=True),
        Rec("hr.employee", name="Ex Employee", department_id=dev, job_id=False, parent_id=False,
            work_email="", mobile_phone="", company_id=comp(), active=False),
        Rec("hr.employee", name="Foreign Staff", department_id=dev, job_id=False, parent_id=False,
            work_email="", mobile_phone="", company_id=other, active=True),
    ]
    env["hr.employee"] = FakeModel("hr.employee", emps, {
        k: Plain() for k in ("name", "department_id", "job_id", "parent_id", "work_email",
                             "mobile_phone", "company_id", "active")})
    utc = lambda y, m, d, h, mi: datetime(y, m, d, h, mi)  # noqa: E731
    inv = []
    for num, cust, due, openamt, pstate in [
            ("INV/1", "Acme", date(2026, 10, 1), 60000.0, "not_paid"),
            ("INV/2", "Acme", date(2026, 11, 5), 20000.0, "partial"),
            ("INV/3", "Beta", date(2026, 10, 20), 0.0, "paid")]:
        inv.append(Rec("account.move", name=num, partner_id=Rec("res.partner", name=cust),
                       invoice_date=date(2026, 10, 1), invoice_date_due=due,
                       amount_total_signed=openamt or 5000.0, amount_residual_signed=openamt,
                       payment_state=pstate, move_type="out_invoice", state="posted",
                       company_id=comp()))
    inv.append(Rec("account.move", name="BILL/1", partner_id=Rec("res.partner", name="Vendor X"),
                   invoice_date=date(2026, 10, 2), invoice_date_due=date(2026, 10, 30),
                   amount_total_signed=-80000.0, amount_residual_signed=-80000.0,
                   payment_state="not_paid", move_type="in_invoice", state="posted", company_id=comp()))
    env["account.move"] = FakeModel("account.move", inv, {
        **{k: Plain() for k in ("name", "partner_id", "invoice_date", "invoice_date_due",
                                "amount_total_signed", "amount_residual_signed", "move_type",
                                "state", "company_id")},
        "payment_state": Sel([("not_paid", "Not Paid"), ("partial", "Partially Paid"), ("paid", "Paid")])})
    tasks = [
        Rec("project.task", name="T1", project_id=Rec("p", name="ERP Dev"), user_ids=RS([Rec("u", name="Rahim Uddin")]),
            stage_id=Rec("s", name="Todo"), state="01_in_progress", date_deadline=utc(2026, 10, 20, 0, 0),
            priority="0", company_id=comp()),
        Rec("project.task", name="T2", project_id=Rec("p", name="ERP Dev"), user_ids=RS([Rec("u", name="Rahim Uddin")]),
            stage_id=Rec("s", name="Done"), state="1_done", date_deadline=utc(2026, 10, 10, 0, 0),
            priority="0", company_id=comp()),
        Rec("project.task", name="T3", project_id=Rec("p", name="Web"), user_ids=RS([Rec("u", name="Karim Ali")]),
            stage_id=Rec("s", name="Todo"), state="01_in_progress", date_deadline=False,
            priority="0", company_id=comp()),
    ]
    env["project.task"] = FakeModel("project.task", tasks, {
        **{k: Plain() for k in ("name", "project_id", "user_ids", "stage_id", "date_deadline", "company_id")},
        "state": Sel([("01_in_progress", "In Progress"), ("1_done", "Done"), ("1_canceled", "Cancelled")]),
        "priority": Sel([("0", "Normal"), ("1", "High")])})
    return env


class Orch:  # minimal holder so AiQuery methods run with .env
    pass


def run(spec, message, env=None):
    env = env or build_env()
    q = Q.AiQuery()
    q.env = env
    query = QS.sanitize_query(spec, message)
    assert query is not None, spec
    return q.run(query, message), query


results = []


def check(name, cond, detail=""):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail and not cond else ""))


# ── pure spec checks ────────────────────────────────────────────────────
check("parse_number 50k / 1.5 lakh / commas / Bangla digits",
      QS.parse_number("50k") == 50000 and QS.parse_number("1.5 lakh") == 150000
      and QS.parse_number("1,234.5") == 1234.5 and QS.parse_number("৫০০") == 500
      and QS.parse_number("abc") is None)
t = date(2026, 10, 27)
check("date tokens", QS.resolve_date_token("this_month", t) == (date(2026, 10, 1), date(2026, 11, 1))
      and QS.resolve_date_token("last_month", t) == (date(2026, 9, 1), date(2026, 10, 1))
      and QS.resolve_date_token("October", t) == (date(2026, 10, 1), date(2026, 11, 1))
      and QS.resolve_date_token("2026-10-27", t) == (t, t + timedelta(days=1))
      and QS.resolve_date_token("december 2025", t) == (date(2025, 12, 1), date(2026, 1, 1))
      and QS.resolve_date_token("nonsense", t) is None)
sens = ("wage", "salary", "bank", "ident", "passport", "birth", "private", "ssn", "pin", "barcode",
        "gender", "marital", "children", "km_home", "visa", "permit", "emergency", "spouse")
bad = [f.path for d in QS.DATASETS.values() for f in d["fields"]
       if any(w in f.path.lower() for w in sens)]
check("no sensitive field is whitelisted", not bad, bad)
check("no write-ish / unknown models", all(d["model"] in (
    "hr.employee", "hr.attendance", "hr.leave", "project.task", "project.project", "account.move",
    "sale.order", "crm.lead", "helpdesk.ticket", "res.partner") for d in QS.DATASETS.values()))
q = QS.sanitize_query({"dataset": "employee", "op": "list", "filters": [
    {"field": "department", "cmp": "contains", "value": "Moon Base"},
    {"field": "salary", "cmp": "gt", "value": "1"},
    {"field": "name", "cmp": "gt", "value": "x"}]}, "employees in QA")
check("hallucinated/unknown/ill-typed filters dropped and reported",
      q and not q.filters and len(q.ignored) == 3, q)
check("bad dataset / op rejected", QS.sanitize_query({"dataset": "users", "op": "list"}, "x") is None
      and QS.sanitize_query({"dataset": "employee", "op": "drop"}, "x") is None
      and QS.sanitize_query({"dataset": "employee", "op": "sum"}, "x") is None)

# ── executor ────────────────────────────────────────────────────────────
r, _ = run({"dataset": "employee", "op": "list", "limit": "all"}, "all employee list")
check("'all employee list' → 4 active employees of THIS company (not inactive, not other company)",
      r["counts"]["total"] == 4 and len(r["rows"]) == 4
      and {x["name"] for x in r["rows"]} == {"Rahim Uddin", "Karim Ali", "Sumaiya Akter", "Dev One"}, r["counts"])
r, _ = run({"dataset": "employee", "op": "list", "filters": [
    {"field": "department", "cmp": "contains", "value": "QA"}]}, "employees in QA department")
check("filter by department", r["counts"]["total"] == 2 and r["scope"]["filters"] == ["department ~ QA"], r["scope"])
r, _ = run({"dataset": "employee", "op": "count", "filters": [
    {"field": "department", "cmp": "contains", "value": "HR"}]}, "how many employees in HR")
check("count op", r["op"] == "count" and r["counts"]["total"] == 1, r)
r, _ = run({"dataset": "employee", "op": "group", "group_by": "department"}, "employee count by department")
check("group op sorted desc", r["rows"][0] == {"group": "QA", "count": 2}, r["rows"])
r, _ = run({"dataset": "employee", "op": "list", "filters": [
    {"field": "department", "cmp": "contains", "value": "Mars"}]}, "employees in QA")
check("ungrounded value is NOT applied and is reported (no silent broad list)",
      r["scope"].get("ignored") and r["counts"]["total"] == 4, r["scope"])

r, _ = run({"dataset": "invoice", "op": "list", "filters": [
    {"field": "payment_state", "cmp": "is", "value": "unpaid"}]}, "unpaid invoices")
check("selection synonym 'unpaid' → not_paid+partial", r["counts"]["total"] == 2, r["counts"])
r, _ = run({"dataset": "invoice", "op": "list", "filters": [
    {"field": "open", "cmp": "gt", "value": "50k"}]}, "invoices above 50k")
check("amount filter 50k", r["counts"]["total"] == 1 and r["rows"][0]["number"] == "INV/1", r["rows"])
r, _ = run({"dataset": "invoice", "op": "list", "filters": [
    {"field": "due", "cmp": "is", "value": "October"}]}, "invoices due in October")
check("date filter by month name (INV/1 and INV/3)", r["counts"]["total"] == 2, r["counts"])
r, _ = run({"dataset": "invoice", "op": "sum", "sum_field": "open"}, "total open invoice amount")
check("sum op (abs, company currency)", r["counts"]["sum"] == 80000.0, r["counts"])
r, _ = run({"dataset": "bill", "op": "list", "filters": [
    {"field": "open", "cmp": "gt", "value": "50k"}]}, "bills above 50k")
check("bill amounts are negative internally: 'gt 50k' still finds the 80k bill",
      r["counts"]["total"] == 1 and r["rows"][0]["open"] == 80000.0, r)
r, _ = run({"dataset": "task", "op": "list", "filters": [
    {"field": "assignee", "cmp": "contains", "value": "Rahim"},
    {"field": "state", "cmp": "is", "value": "open"}]}, "Rahim er open task")
check("task assignee + state 'open' (not done/cancelled)",
      r["counts"]["total"] == 1 and r["rows"][0]["name"] == "T1", r["rows"])
r, _ = run({"dataset": "task", "op": "list", "filters": [
    {"field": "deadline", "cmp": "lt", "value": "2026-10-15"}]}, "tasks with deadline before 15 October 2026")
check("date 'lt' ignores tasks with no deadline", r["counts"]["total"] == 1 and r["rows"][0]["name"] == "T2", r["rows"])
r, _ = run({"dataset": "task", "op": "list", "filters": [
    {"field": "state", "cmp": "is", "value": "banana"}]}, "banana tasks")
check("unknown selection value is reported, not applied",
      any("no such value" in x for x in r["scope"].get("ignored", [])), r["scope"])
env = build_env()
env.pop("hr.leave", None)
q = Q.AiQuery()
q.env = env
res = q.run(QS.sanitize_query({"dataset": "leave", "op": "list"}, "leaves"), "leaves")
check("missing model → clean 'dataset_unavailable'", res.get("error") == "dataset_unavailable", res)
many = build_env()
many["hr.employee"].records = many["hr.employee"].records * 40  # 160 active rows
r, _ = run({"dataset": "employee", "op": "list", "limit": "all"}, "all employees", many)
check("'all' capped at 100 rows with truncated flag", len(r["rows"]) == 100 and r["truncated"], len(r["rows"]))
r, _ = run({"dataset": "employee", "op": "list"}, "employees", many)
check("default list capped at 15", len(r["rows"]) == 15 and r["truncated"], len(r["rows"]))

failed = [n for n, ok in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
