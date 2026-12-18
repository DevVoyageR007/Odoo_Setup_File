# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""Dynamic-query SPEC layer — PURE PYTHON (no odoo imports).

The assistant used to have one hard-coded tool per question shape, so every
new phrasing ("all employee list", "employees in QA", "invoices above 50k")
needed new code.  This module defines the *vocabulary* of a safe,
declarative query that the LLM planner can write instead:

    {"dataset": "employee", "op": "list",
     "filters": [{"field": "department", "cmp": "contains", "value": "QA"}],
     "limit": "all"}

Safety model (why this is not "text-to-SQL"):
  * the LLM can only name a DATASET and FIELDS from the whitelist below —
    never a model, never a raw domain, never SQL;
  * operators / ops are closed enums; values are coerced per field type
    and char values must literally occur in the user's message;
  * execution (ai_query.py) is plain ORM `search`/`search_count` AS THE
    CALLER — access rights and record rules decide what is visible; there
    is no sudo and no write path;
  * sensitive fields (salary/wage, bank, ID numbers, birthday, private
    contact data …) are deliberately NOT in the catalogue, and
    tests/test_chatbot_v4.py asserts that.
"""
import re
from collections import namedtuple
from datetime import date, timedelta

F = namedtuple("F", "name type path")  # user-facing name, type, odoo path
OPS = ("list", "count", "sum", "group")
CMPS = ("is", "not", "contains", "gt", "ge", "lt", "le", "in")
LIMITS = ("5", "10", "20", "all")
TYPES = ("char", "m2o", "m2m", "sel", "int", "float", "date", "dt", "bool")
TEXT_TYPES = ("char", "m2o", "m2m")
NUM_TYPES = ("int", "float")
DATE_TYPES = ("date", "dt")

# dataset → declarative definition ────────────────────────────────────────
#   label/plural: (en, bn, bl)     company_path: domain path to company_id
#   base: always-applied domain    default: columns shown for `list`
#   money: numeric fields that are monetary (company currency, abs value)
DATASETS = {
    "employee": dict(
        model="hr.employee", label=("employee", "কর্মচারী", "employee"),
        plural=("employees", "কর্মচারী", "employee"),
        company_path="company_id", base=[("active", "=", True)],
        order="name asc", default=["name", "department", "job"],
        fields=[F("name", "char", "name"), F("department", "m2o", "department_id"),
                F("job", "m2o", "job_id"), F("manager", "m2o", "parent_id"),
                F("email", "char", "work_email"), F("phone", "char", "mobile_phone"),
                F("company", "m2o", "company_id")]),
    "attendance": dict(
        model="hr.attendance", label=("attendance record", "হাজিরা রেকর্ড", "attendance record"),
        plural=("attendance records", "হাজিরা রেকর্ড", "attendance record"),
        company_path="employee_id.company_id", base=[],
        order="check_in desc", default=["employee", "check_in", "check_out", "hours"],
        fields=[F("employee", "m2o", "employee_id"), F("check_in", "dt", "check_in"),
                F("check_out", "dt", "check_out"), F("hours", "float", "worked_hours")]),
    "leave": dict(
        model="hr.leave", label=("leave request", "ছুটির আবেদন", "chutir abedon"),
        plural=("leave requests", "ছুটির আবেদন", "chutir abedon"),
        company_path="employee_id.company_id", base=[],
        order="date_from desc", default=["employee", "type", "date_from", "days", "state"],
        fields=[F("employee", "m2o", "employee_id"), F("type", "m2o", "holiday_status_id"),
                F("date_from", "dt", "date_from"), F("date_to", "dt", "date_to"),
                F("days", "float", "number_of_days"), F("state", "sel", "state")]),
    "task": dict(
        model="project.task", label=("task", "টাস্ক", "task"),
        plural=("tasks", "টাস্ক", "task"),
        company_path="company_id", base=[],
        order="date_deadline asc, id desc",
        default=["name", "project", "assignee", "stage", "deadline"],
        fields=[F("name", "char", "name"), F("project", "m2o", "project_id"),
                F("assignee", "m2m", "user_ids"), F("stage", "m2o", "stage_id"),
                F("state", "sel", "state"), F("deadline", "dt", "date_deadline"),
                F("priority", "sel", "priority")]),
    "project": dict(
        model="project.project", label=("project", "প্রজেক্ট", "project"),
        plural=("projects", "প্রজেক্ট", "project"),
        company_path="company_id", base=[],
        order="id desc", default=["name", "manager", "customer", "end"],
        fields=[F("name", "char", "name"), F("manager", "m2o", "user_id"),
                F("customer", "m2o", "partner_id"), F("start", "date", "date_start"),
                F("end", "date", "date"), F("stage", "m2o", "stage_id")]),
    "invoice": dict(
        model="account.move", label=("customer invoice", "কাস্টমার ইনভয়েস", "customer invoice"),
        plural=("customer invoices", "কাস্টমার ইনভয়েস", "customer invoice"),
        company_path="company_id",
        base=[("move_type", "=", "out_invoice"), ("state", "=", "posted")],
        order="invoice_date_due asc, id desc",
        default=["number", "customer", "due", "open"], money=["total", "open"],
        fields=[F("number", "char", "name"), F("customer", "m2o", "partner_id"),
                F("date", "date", "invoice_date"), F("due", "date", "invoice_date_due"),
                F("total", "float", "amount_total_signed"),
                F("open", "float", "amount_residual_signed"),
                F("payment_state", "sel", "payment_state")]),
    "bill": dict(
        model="account.move", label=("vendor bill", "ভেন্ডর বিল", "vendor bill"),
        plural=("vendor bills", "ভেন্ডর বিল", "vendor bill"),
        company_path="company_id",
        base=[("move_type", "=", "in_invoice"), ("state", "=", "posted")],
        order="invoice_date_due asc, id desc",
        default=["number", "vendor", "due", "open"], money=["total", "open"],
        fields=[F("number", "char", "name"), F("vendor", "m2o", "partner_id"),
                F("date", "date", "invoice_date"), F("due", "date", "invoice_date_due"),
                F("total", "float", "amount_total_signed"),
                F("open", "float", "amount_residual_signed"),
                F("payment_state", "sel", "payment_state")]),
    "sale_order": dict(
        model="sale.order", label=("sales order", "সেলস অর্ডার", "sales order"),
        plural=("sales orders", "সেলস অর্ডার", "sales order"),
        company_path="company_id", base=[],
        order="date_order desc", default=["number", "customer", "date", "total", "state"],
        fields=[F("number", "char", "name"), F("customer", "m2o", "partner_id"),
                F("date", "dt", "date_order"), F("total", "float", "amount_total"),
                F("state", "sel", "state"), F("salesperson", "m2o", "user_id")]),
    "lead": dict(
        model="crm.lead", label=("opportunity", "অপরচুনিটি", "opportunity"),
        plural=("opportunities", "অপরচুনিটি", "opportunity"),
        company_path="company_id", base=[("type", "=", "opportunity")],
        order="id desc", default=["name", "customer", "stage", "salesperson", "expected"],
        fields=[F("name", "char", "name"), F("customer", "m2o", "partner_id"),
                F("stage", "m2o", "stage_id"), F("salesperson", "m2o", "user_id"),
                F("expected", "float", "expected_revenue"),
                F("probability", "float", "probability")]),
    "ticket": dict(
        model="helpdesk.ticket", label=("ticket", "টিকেট", "ticket"),
        plural=("tickets", "টিকেট", "ticket"),
        company_path="company_id", base=[],
        order="id desc", default=["name", "customer", "stage", "assignee"],
        fields=[F("name", "char", "name"), F("customer", "m2o", "partner_id"),
                F("stage", "m2o", "stage_id"), F("assignee", "m2o", "user_id"),
                F("priority", "sel", "priority")]),
    "customer": dict(
        model="res.partner", label=("customer", "কাস্টমার", "customer"),
        plural=("customers", "কাস্টমার", "customer"),
        company_path=None, base=[("customer_rank", ">", 0)],
        order="name asc", default=["name", "email", "phone", "city"],
        fields=[F("name", "char", "name"), F("email", "char", "email"),
                F("phone", "char", "phone"), F("city", "char", "city"),
                F("country", "m2o", "country_id")]),
}
DATASET_NAMES = list(DATASETS)

# user-facing words → selection key(s). (dataset, field) → {word: (op, keys)}
SEL_SYNONYMS = {
    ("task", "state"): {
        "open": ("not in", ["1_done", "1_canceled"]),
        "pending": ("not in", ["1_done", "1_canceled"]),
        "remaining": ("not in", ["1_done", "1_canceled"]),
        "baki": ("not in", ["1_done", "1_canceled"]),
        "done": ("in", ["1_done"]), "completed": ("in", ["1_done"]),
        "closed": ("in", ["1_done"]),
        "cancelled": ("in", ["1_canceled"]), "canceled": ("in", ["1_canceled"])},
    ("invoice", "payment_state"): {
        "unpaid": ("in", ["not_paid", "partial"]), "open": ("in", ["not_paid", "partial"]),
        "due": ("in", ["not_paid", "partial"]), "pending": ("in", ["not_paid", "partial"]),
        "paid": ("in", ["paid"]), "partial": ("in", ["partial"])},
    ("bill", "payment_state"): {
        "unpaid": ("in", ["not_paid", "partial"]), "open": ("in", ["not_paid", "partial"]),
        "due": ("in", ["not_paid", "partial"]), "pending": ("in", ["not_paid", "partial"]),
        "paid": ("in", ["paid"]), "partial": ("in", ["partial"])},
    ("leave", "state"): {
        "approved": ("in", ["validate"]), "pending": ("in", ["confirm", "validate1"]),
        "to_approve": ("in", ["confirm", "validate1"]), "rejected": ("in", ["refuse"]),
        "refused": ("in", ["refuse"]), "draft": ("in", ["draft"])},
    ("sale_order", "state"): {
        "confirmed": ("in", ["sale", "done"]), "quotation": ("in", ["draft", "sent"]),
        "draft": ("in", ["draft"]), "cancelled": ("in", ["cancel"]),
        "canceled": ("in", ["cancel"])},
}

_ALL_FIELDS = sorted({f.name for d in DATASETS.values() for f in d["fields"]})
ALL_FIELD_NAMES = _ALL_FIELDS


def field_spec(dataset, name):
    for f in DATASETS[dataset]["fields"]:
        if f.name == name:
            return f
    return None


# ── prompt block for the planner ───────────────────────────────────────
def dataset_prompt_block():
    lines = []
    for name, d in DATASETS.items():
        cols = ", ".join(f.name for f in d["fields"])
        lines.append(f"- {name}: {cols}")
    return "\n".join(lines)


# ── parsing helpers ────────────────────────────────────────────────────
_BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
_MONTHS = {m: i + 1 for i, m in enumerate(
    "january february march april may june july august "
    "september october november december".split())}
_MONTHS.update({m[:3]: i for m, i in list(_MONTHS.items())})
_MONTHS.update({"sept": 9})
_BN_MONTHS = {"জানুয়ারি": 1, "ফেব্রুয়ারি": 2, "মার্চ": 3, "এপ্রিল": 4, "মে": 5,
              "জুন": 6, "জুলাই": 7, "আগস্ট": 8, "সেপ্টেম্বর": 9, "অক্টোবর": 10,
              "নভেম্বর": 11, "ডিসেম্বর": 12}
_MONTHS.update(_BN_MONTHS)
_MULT = {"k": 1e3, "thousand": 1e3, "hazar": 1e3, "হাজার": 1e3,
         "lakh": 1e5, "lac": 1e5, "লাখ": 1e5, "lakhs": 1e5,
         "crore": 1e7, "কোটি": 1e7, "m": 1e6, "million": 1e6}


def parse_number(text):
    """'50k' → 50000, '1.5 lakh' → 150000, '1,234.5' → 1234.5, '৫০০' → 500."""
    t = (text or "").translate(_BN_DIGITS).lower().strip()
    m = re.fullmatch(r"([-+]?\d[\d,]*\.?\d*)\s*([a-zA-Z\u0980-\u09ff]*)", t)
    if not m:
        return None
    try:
        num = float(m.group(1).replace(",", ""))
    except ValueError:
        return None
    unit = m.group(2)
    if unit:
        if unit not in _MULT:
            return None
        num *= _MULT[unit]
    return num


def _month_range(year, month):
    start = date(year, month, 1)
    nxt = date(year + (month == 12), month % 12 + 1, 1)
    return start, nxt


def resolve_date_token(token, today):
    """Symbolic date → (start, end_exclusive) as dates, or None.

    today | yesterday | tomorrow | this_week | last_week | this_month |
    last_month | this_year | last_year | YYYY-MM-DD | YYYY-MM |
    <month name> [year]"""
    t = (token or "").translate(_BN_DIGITS).strip().lower().replace(" ", "_")
    d1 = timedelta(days=1)
    if t in ("today", "ajke", "আজ", "আজকে"):
        return today, today + d1
    if t == "yesterday":
        return today - d1, today
    if t == "tomorrow":
        return today + d1, today + 2 * d1
    if t == "this_week":
        mon = today - timedelta(days=today.weekday())
        return mon, mon + 7 * d1
    if t == "last_week":
        mon = today - timedelta(days=today.weekday())
        return mon - 7 * d1, mon
    if t == "this_month":
        return _month_range(today.year, today.month)
    if t == "last_month":
        first = today.replace(day=1) - d1
        return _month_range(first.year, first.month)
    if t == "this_year":
        return date(today.year, 1, 1), date(today.year + 1, 1, 1)
    if t == "last_year":
        return date(today.year - 1, 1, 1), date(today.year, 1, 1)
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        try:
            d = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
        return d, d + d1
    m = re.fullmatch(r"(\d{4})-(\d{2})", t)
    if m and 1 <= int(m.group(2)) <= 12:
        return _month_range(int(m.group(1)), int(m.group(2)))
    m = re.fullmatch(r"([^\d_]+)(?:_(\d{4}))?", t)
    if m and m.group(1) in _MONTHS:
        return _month_range(int(m.group(2) or today.year), _MONTHS[m.group(1)])
    return None


_BOOL_YES = {"yes", "true", "1", "y", "hae", "হ্যাঁ"}
_BOOL_NO = {"no", "false", "0", "n", "na", "না"}


def parse_bool(text):
    t = (text or "").strip().lower()
    if t in _BOOL_YES:
        return True
    if t in _BOOL_NO:
        return False
    return None


# ── sanitising the LLM's query object ──────────────────────────────────
Query = namedtuple("Query", "dataset op filters group_by sum_field order_by "
                            "direction limit ignored")
_WORD = re.compile(r"[a-zA-Z\u0980-\u09ff][\w\u0980-\u09ff'-]*")


def _grounded(value, message):
    """Same idea as ai_planner.grounded (kept local: this module must not
    import the planner, the planner imports this one)."""
    import difflib
    msg = (message or "").translate(_BN_DIGITS).lower()
    words = [w for w in _WORD.findall(value.translate(_BN_DIGITS).lower())
             if len(w) >= 2]
    if not words:
        return False
    mt = _WORD.findall(msg)
    hit = sum(1 for w in words if w in msg or any(
        difflib.SequenceMatcher(None, w, m).ratio() >= 0.8 for m in mt))
    return hit / len(words) >= 0.6


def sanitize_query(raw, message):
    """Validate/normalise the planner's `query` object → Query or None.

    A filter that cannot be honoured (unknown field, wrong type, a text
    value the user never wrote …) is NOT silently applied: it is dropped
    and reported in `ignored`, and the answer says so."""
    if not isinstance(raw, dict):
        return None
    ds = raw.get("dataset")
    op = raw.get("op")
    if ds not in DATASETS or op not in OPS:
        return None
    ignored, filters = [], []
    for f in (raw.get("filters") or [])[:4]:
        if not isinstance(f, dict):
            continue
        name, cmp_, val = f.get("field"), f.get("cmp"), f.get("value")
        label = f"{name} {cmp_} {val}"
        spec = field_spec(ds, name) if isinstance(name, str) else None
        if (not spec or cmp_ not in CMPS or not isinstance(val, str)
                or not val.strip()):
            ignored.append(label)
            continue
        val = val.strip()[:60]
        if spec.type in TEXT_TYPES and cmp_ in ("gt", "ge", "lt", "le"):
            ignored.append(label)
            continue
        if spec.type in NUM_TYPES and parse_number(val) is None:
            ignored.append(label)
            continue
        if spec.type in DATE_TYPES and cmp_ in ("contains",):
            ignored.append(label)
            continue
        if spec.type in TEXT_TYPES and not _grounded(val, message):
            ignored.append(label)
            continue
        if spec.type == "bool" and parse_bool(val) is None:
            ignored.append(label)
            continue
        filters.append({"field": name, "cmp": cmp_, "value": val})

    def _fname(key, types=None):
        v = raw.get(key)
        if not isinstance(v, str) or not v or v == "none":
            return None
        s = field_spec(ds, v)
        if not s or (types and s.type not in types):
            return None
        return v

    group_by = _fname("group_by")
    sum_field = _fname("sum_field", NUM_TYPES)
    order_by = _fname("order_by")
    if op == "sum" and not sum_field:
        return None
    if op == "group" and not group_by:
        return None
    direction = raw.get("direction") if raw.get("direction") in ("asc", "desc") else None
    limit = raw.get("limit") if raw.get("limit") in LIMITS else None
    return Query(ds, op, filters, group_by, sum_field, order_by,
                 direction, limit, ignored)


def describe_filter(spec_filter, dataset):
    """Human-readable filter for the answer header."""
    cmp_words = {"is": "=", "not": "≠", "contains": "~", "gt": ">", "ge": "≥",
                 "lt": "<", "le": "≤", "in": "in"}
    return (f"{spec_filter['field']} {cmp_words.get(spec_filter['cmp'], '=')} "
            f"{spec_filter['value']}")
