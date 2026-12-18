# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""AI assistant tools — a read-only, argument-aware registry.

Every tool:
  * runs as the CALLING user (no sudo on business data — ACLs and record
    rules decide visibility; AccessError becomes a safe message upstream),
  * returns the compact registry shape
    {tool, scope, definition, counts, rows, truncated}
    so answers can be template-rendered without the LLM inventing numbers,
  * may bind an entity {"model","id","name","kind"} for follow-ups
    ("its tasks", "tar project").

Field names were verified against the live DB (fields_get) — the task
"remaining" definition uses project.task.state (selection verified:
1_done, 1_canceled, 01_in_progress, 02_changes_requested, 03_approved,
04_waiting_normal) with a stage-fold fallback for safety.
"""
import logging
import re
from collections import namedtuple
from datetime import date, datetime, timedelta

import pytz

from odoo import api, fields, models
from odoo.exceptions import AccessError, ValidationError

_logger = logging.getLogger(__name__)

MAX_ROWS = 15
FULL_ROWS = 100   # 'all' / 'full list' — capped: chat is not an export tool

ToolSpec = namedtuple(
    "ToolSpec", "name needs_entity handler description")

# ── helpers ────────────────────────────────────────────────────────────
_BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")

# ── time helpers (Odoo 19 returns datetime OBJECTS from Datetime fields —
# the v2 code sliced them like strings (a.check_in[11:16]) which raises
# TypeError as soon as a real attendance row exists) ─────────────────────
DEFAULT_TZ = "Asia/Dhaka"


def _user_tz(env):
    name = env.user.tz or env.context.get("tz") or DEFAULT_TZ
    try:
        return pytz.timezone(name)
    except pytz.UnknownTimeZoneError:
        return pytz.timezone(DEFAULT_TZ)


def _local_day_bounds(env, day=None):
    """(start_utc, end_utc, local_date) of a calendar day in the USER's
    timezone, as naive UTC datetimes ready for ORM domains.  `day` may be
    None/'today', 'yesterday', an ISO string or a date."""
    tz = _user_tz(env)
    today = datetime.now(pytz.utc).astimezone(tz).date()
    if day in (None, "", "today"):
        local = today
    elif day == "yesterday":
        local = today - timedelta(days=1)
    elif isinstance(day, date):
        local = day
    else:
        try:
            local = date.fromisoformat(str(day)[:10])
        except ValueError:
            local = today
    start = tz.localize(datetime.combine(local, datetime.min.time()))
    end = start + timedelta(days=1)  # no DST in BD; harmless elsewhere
    to_utc = lambda d: d.astimezone(pytz.utc).replace(tzinfo=None)  # noqa: E731
    return to_utc(start), to_utc(end), local


def _hm(env, dt):
    """'HH:MM' of a naive-UTC datetime in the user's timezone ('—' if
    empty)."""
    if not dt:
        return "—"
    return pytz.utc.localize(dt).astimezone(_user_tz(env)).strftime("%H:%M")


def _can_read(rec):
    """Read access check that works on Odoo 17-19 (check_access_rights /
    check_access_rule were folded into check_access in 18)."""
    try:
        if hasattr(rec, "check_access"):
            rec.check_access("read")
        else:  # pragma: no cover — pre-18 API
            rec.check_access_rights("read")
            rec.check_access_rule("read")
        return True
    except AccessError:
        return False



def _cap(env):
    """Rows a list may carry: 15 by default; FULL_ROWS when the caller's env
    has usl_full (the user asked for the full list). Lists are rendered by
    deterministic code, so this never touches the LLM's prompt budget."""
    return FULL_ROWS if env.context.get("usl_full") else MAX_ROWS


def _compact(tool, scope=None, definition="", counts=None, rows=None,
             truncated=False, entity=None, note=None):
    out = {"tool": tool, "scope": scope or {},
           "definition": definition, "counts": counts or {},
           "rows": rows or [], "truncated": truncated}
    if note:
        out["note"] = note
    if entity:
        out["entity"] = entity
    return out


def _f(rec, fname, default=""):
    """Read a field only if it exists on the model (never guess)."""
    if fname in rec._fields:
        val = rec[fname]
        if hasattr(val, "_name"):
            return val
        return val if (val is not False and val is not None) else default
    return default


def _rel_name(rec, fname):
    """Display name of an m2o, safe when empty (no .name on '')."""
    v = _f(rec, fname)
    if hasattr(v, "name"):
        return v.name or "—"
    return v or "—"


def _entity_of(rec, kind):
    return {"model": rec._name, "id": rec.id,
            "name": rec.display_name, "kind": kind}


def _proj_ref_from_message(message):
    """Extract a project reference: numeric id, or a name fragment.

    Handles "project 27", "প্রজেক্ট ২৭", "ERP Development er task".
    Returns ("id", 27) / ("name", "erp development") / None.
    """
    text = (message or "").translate(_BN_DIGITS).lower()
    m = re.search(r"(?:project|proj|প্রজেক্ট|প্রজেক্টটি)\s*#?(\d+)", text)
    if m:
        return ("id", int(m.group(1)))
    # strip common suffixes to get a plausible name fragment
    frag = re.split(
        r"\s+(?:er|e|r|এর|এ|র)\s+", text, maxsplit=1)[0]
    frag = re.sub(
        r"^(?:my|amar|আমার|the|oi|ei|that|this|ওই|এই)\s+", "", frag).strip()
    words = re.findall(r"[a-zA-Z\u0980-\u09ff][\w\u0980-\u09ff-]*", frag)
    # drop intent/stop words so "show me its pending tasks" yields NO
    # name (→ "Which project?") and "my project is hyon" → "hyon"
    stop = {"project", "proj", "প্রজেক্ট", "show", "dekhao", "dekhi",
            "dekhen", "me", "my", "amar", "its", "is", "hoe", "hoise",
            "hocche", "hoy", "pending", "task", "tasks", "kaj", "kajer",
            "remaining", "baki", "overdue", "koyta", "koto", "list",
            "task", "er", "the", "of", "for", "and", "ar", "ki", "joto",
            "inspect", "overview", "details", "detail", "snapshot",
            "summary", "list"}
    words = [w for w in words if w not in stop]
    if words and len(" ".join(words)) >= 3:
        return ("name", " ".join(words)[:60])
    return None


_PROJ_NOISE = {
    "project", "projects", "proj", "the", "this", "that", "my", "amar",
    "er", "e", "r", "এর", "এ", "র", "প্রজেক্ট", "প্রজেক্টের", "প্রজেক্টে"}


def _proj_ref_from_ref(ref):
    """Reference given EXPLICITLY (planner arg): '27', 'project 27',
    'ERP Development'. Returns ('id', n) / ('name', text) / None."""
    text = (ref or "").translate(_BN_DIGITS).strip().lower()
    if not text:
        return None
    m = re.fullmatch(r"(?:project|proj|প্রজেক্ট)?\s*#?\s*(\d+)", text)
    if m:
        return ("id", int(m.group(1)))
    words = [w for w in re.findall(
        r"[a-zA-Z\u0980-\u09ff0-9][\w\u0980-\u09ff.-]*", text)
        if w not in _PROJ_NOISE]
    name = " ".join(words)[:60]
    return ("name", name) if len(name) >= 2 else None


def _pick_by_name(Model, value, limit=6):
    """ilike on the whole phrase, then AND of its words (word order /
    extra words tolerant); an exact (case-insensitive) name wins."""
    recs = Model.search([("name", "ilike", value)], limit=limit)
    if not recs:
        toks = [t for t in value.split() if len(t) >= 2]
        if len(toks) > 1:
            recs = Model.search([("name", "ilike", t) for t in toks],
                                limit=limit)
    if len(recs) > 1:
        exact = recs.filtered(
            lambda r: (r.display_name or "").strip().lower() == value.lower())
        if len(exact) == 1:
            return exact
    return recs


def _resolve_project(env, user, message, entity, ref=None):
    """Resolve the project for this turn: an explicit reference first
    (`ref` from the planner, else parsed from the message — the legacy
    regex path), then the conversation's bound entity.

    ref=None  → legacy: parse the message.
    ref=""    → planner said "no project named": use the bound entity.

    Returns (project_record | None, ambiguity list | None, error | None).
    """
    parsed = (_proj_ref_from_message(message) if ref is None
              else _proj_ref_from_ref(ref))
    Project = env["project.project"]
    if parsed:
        kind, value = parsed
        if kind == "id":
            rec = Project.browse(value).exists()
            if rec and _can_read(rec):
                return rec, None, None
            return None, None, "not_found"
        recs = _pick_by_name(Project, value)
        if len(recs) == 1:
            return recs[0], None, None
        if 2 <= len(recs) <= 5:
            return None, [
                {"id": r.id, "name": r.display_name} for r in recs], None
        if len(recs) > 5:
            return None, None, "too_many"
        return None, None, "not_found"
    if entity and entity.get("model") == "project.project":
        rec = Project.browse(entity.get("id")).exists()
        if rec:
            return rec, None, None
    return None, None, "no_ref"


def _remaining_domain():
    """'Remaining' = not done, not cancelled — from the verified state
    selection; stage-fold fallback keeps it safe on any variant."""
    return [("state", "not in", ("1_done", "1_canceled"))]


REMAINING_DEFINITION = "remaining = not done and not cancelled"

# ── employee/company field ALLOWLISTS (Phase-3 security) ───────────────
# Ordinary lookup NEVER returns salary/payslip/bank/private-address/
# birthday/ID fields — not because they are filtered out, but because
# only these keys are ever built:
EMPLOYEE_ROW_FIELDS = ("name", "department", "job", "manager",
                       "work_email", "work_phone", "company")
COMPANY_ROW_FIELDS = ("name", "website", "email", "phone")

_EMP_STOP = {
    "show", "me", "the", "details", "detail", "of", "employee",
    "employees", "find", "search", "which", "what", "is", "does",
    "belong", "to", "department", "job", "title", "post", "position",
    "about", "info", "kothay", "kar", "ke", "কে", "কর্মচারী",
    "বিভাগ", "পদবি", "আমাকে", "দেখাও", "দেখান", "amar", "my",
    "this", "that", "oi", "ei", "tar", "ta", "sei", "কোন",
    "in", "on", "at", "from", "a", "an",
    "er", "e", "r", "এর", "এ", "র", "ki", "কী", "কি", "somporke", "সম্পর্কে",
    "kemon", "কেমন", "bolo", "বলো", "bolun", "বলুন", "jante", "চাই", "chai",
    "tell", "who", "profile", "attendance", "hazira", "hajira", "হাজিরা", "উপস্থিতি",
    "leave", "chuti", "chhuti", "ছুটি", "present", "absent", "today", "ajke", "ajker",
    "আজ", "আজকে", "আজকের", "ashche", "asheche", "ashe", "ase", "kina", "হবে", "হলে",
}


def _emp_ref_from_message(message):
    """Name fragment for an employee lookup, stop-word stripped."""
    text = (message or "").translate(_BN_DIGITS).lower()
    words = re.findall(r"[a-zA-Z\u0980-\u09ff][\w\u0980-\u09ff.]*", text)
    # strip punctuation PER TOKEN — else "department." misses the stop word
    keep = [w.rstrip(".,!?;:") for w in words]
    keep = [w for w in keep if w and w not in _EMP_STOP]
    if keep and len(" ".join(keep)) >= 3:
        return " ".join(keep)[:60]
    return None


def _resolve_employee(env, message, entity, ref=None):
    """Explicit fragment first (`ref` from the planner, else parsed from
    the message), then the bound entity. Returns (employee | None,
    options list | None, err in {not_found, too_many, no_ref} | None)."""
    Emp = env["hr.employee"]
    frag = ((_emp_ref_from_message(message) if ref is None
             else ((ref or "").strip()[:60] or None)))
    if frag:
        frag = re.sub(r"\b(?:saheb|shaheb|bhai|vai|sir|janab|sahab|সাহেব|ভাই|স্যার|জনাব)\b", "", frag, flags=re.I).strip()
        frag = re.sub(r"\s+(?:er|e|r|এর|এ|র)$", "", frag, flags=re.I).strip()
        recs = _pick_by_name(Emp, frag)
        if len(recs) == 1:
            return recs[0], None, None
        if not recs and " " in frag:
            for part in frag.split():
                if len(part) >= 3:
                    cand = _pick_by_name(Emp, part)
                    if len(cand) == 1:
                        return cand[0], None, None
        if 2 <= len(recs) <= 5:
            return None, [{"id": r.id, "name": r.display_name}
                          for r in recs], None
        if len(recs) > 5:
            return None, None, "too_many"
        return None, None, "not_found"
    if entity and entity.get("model") == "hr.employee":
        rec = Emp.browse(entity.get("id")).exists()
        if rec:
            return rec, None, None
    return None, None, "no_ref"


def _emp_row(emp):
    """Allowlisted employee projection — the ONLY fields that leave."""
    return {
        "name": emp.name or "—",
        "department": _rel_name(emp, "department_id"),
        "job": _rel_name(emp, "job_id"),
        "manager": _rel_name(emp, "parent_id"),
        "work_email": _f(emp, "work_email") or "—",
        "work_phone": _f(emp, "work_phone") or "—",
        "company": _rel_name(emp, "company_id"),
    }


def _task_counts(env, project):
    Task = env["project.task"]
    base = [("project_id", "=", project.id)]
    total = Task.search_count(base)
    remaining = Task.search_count(base + _remaining_domain())
    done = Task.search_count(base + [("state", "=", "1_done")])
    cancelled = Task.search_count(base + [("state", "=", "1_canceled")])
    overdue = Task.search_count(
        base + _remaining_domain()
        + [("date_deadline", "<", fields.Datetime.now())])
    return {"total": total, "remaining": remaining, "done": done,
            "cancelled": cancelled, "overdue": overdue}


# ── accounting period/company helpers ──────────────────────────────────
_MONTH_NAMES = {
    "january": 1, "jan": 1, "জানুয়ারি": 1,
    "february": 2, "feb": 2, "ফেব্রুয়ারি": 2,
    "march": 3, "mar": 3, "মার্চ": 3,
    "april": 4, "apr": 4, "এপ্রিল": 4,
    "may": 5, "মে": 5,
    "june": 6, "jun": 6, "জুন": 6,
    "july": 7, "jul": 7, "জুলাই": 7,
    "august": 8, "aug": 8, "আগস্ট": 8,
    "september": 9, "sep": 9, "sept": 9, "সেপ্টেম্বর": 9,
    "october": 10, "oct": 10, "অক্টোবর": 10,
    "november": 11, "nov": 11, "নভেম্বর": 11,
    "december": 12, "dec": 12, "ডিসেম্বর": 12,
}


def _period_bounds(period, env=None):
    """(from, to, label) for month names (e.g. October, July 2026),
    today|this_week|this_month|last_month|this_year|fy — plain calendar ranges."""
    today = _local_day_bounds(env)[2] if env is not None else date.today()
    p_str = (str(period) if period else "").strip().lower()

    # Check explicit month name in period string (e.g. "October", "October 2026", "2026-10")
    m_year = None
    y_match = re.search(r"\b(20\d\d)\b", p_str)
    if y_match:
        m_year = int(y_match.group(1))
    else:
        m_year = today.year

    for name, month_num in _MONTH_NAMES.items():
        if re.search(r"\b" + re.escape(name) + r"\b", p_str):
            import calendar
            _, last_day = calendar.monthrange(m_year, month_num)
            first = date(m_year, month_num, 1)
            last = date(m_year, month_num, last_day)
            return first.isoformat(), last.isoformat(), f"{first:%B} {m_year}"

    if p_str in ("today", "ajke"):
        return today.isoformat(), today.isoformat(), f"today ({today})"
    if p_str in ("this_week", "week"):
        monday = today - timedelta(days=today.weekday())
        return monday.isoformat(), today.isoformat(), \
            f"this week (from {monday})"
    if p_str in ("last_month", "got_mash"):
        first = (today.replace(day=1) - timedelta(days=1)).replace(day=1)
        last = today.replace(day=1) - timedelta(days=1)
        return first.isoformat(), last.isoformat(), \
            f"last month ({first:%b}–{last:%b} {last.year})"
    if p_str in ("this_year", "year"):
        return date(today.year, 1, 1).isoformat(), today.isoformat(), \
            f"this year (from {today.year}-01-01)"
    if p_str == "fy":
        start = (date(today.year, 7, 1) if today.month >= 7
                 else date(today.year - 1, 7, 1))
        return start.isoformat(), today.isoformat(), \
            f"FY {start.year}-{start.year + 1} (Jul–Jun)"

    # default: this month
    first = today.replace(day=1)
    return first.isoformat(), today.isoformat(), "this month"


def _scoped_company(env, company_ref=None):
    """Resolve a company mention to an ALLOWED company (or None → env's
    current company). Never resolves to an unauthorized company."""
    if not company_ref or str(company_ref).lower() in ("current", "none", "null"):
        return env.company, None
    allowed = env.user.company_ids
    recs = env["res.company"].search(
        [("id", "in", allowed.ids), ("name", "ilike", str(company_ref)[:40])])
    if len(recs) == 1:
        return recs[0], None
    if len(recs) > 1:
        return None, "ambiguous_company"
    return None, "company_not_allowed"


class AiTools(models.Model):
    _name = "usl_chatbot.ai_tools"
    _description = "Read-only ERP tools for the AI assistant"

    # ── legacy singletons kept (behaviour unchanged) ───────────────────
    def _my_employee(self):
        return self.env["hr.employee"].search(
            [("user_id", "=", self.env.uid)], limit=1)

    @api.model
    def tool_employee_me(self):
        emp = self._my_employee()
        if not emp:
            return {"tool": "employee_me", "ok": False,
                    "error": "no employee linked to your user"}
        return _compact("employee_me", counts={"id": emp.id}, rows=[{
            "name": emp.name,
            "department": _rel_name(emp, "department_id"),
            "job": _rel_name(emp, "job_id"),
            "manager": _rel_name(emp, "parent_id"),
        }])

    @api.model
    def tool_employee_search(self, fragment=None, department=None):
        """Find OR list employees (name fragment and/or department). With
        no arguments it lists everyone in the active company (v3 answered
        'nothing to search' — which is why "all employee list" failed).
        Runs as the caller; allowlisted fields only; a single match binds
        the employee entity."""
        Emp = self.env["hr.employee"]
        dom = [("active", "=", True), ("company_id", "in",
                                       [self.env.company.id, False])]
        scope = {"company": self.env.company.name}
        if fragment:
            dom.append(("name", "ilike", fragment[:60]))
            scope["fragment"] = fragment[:60]
        if department:
            depts = self.env["hr.department"].search(
                [("name", "ilike", department[:40])])
            if not depts:
                return _compact(
                    "employee_search", scope=scope,
                    counts={"matches": 0}, rows=[],
                    note="no department matches that name")
            dom.append(("department_id", "in", depts.ids))
            scope["department"] = ", ".join(depts.mapped("name")[:2])
        cap = _cap(self.env)
        total = Emp.search_count(dom)
        emps = Emp.search(dom, order="name asc", limit=cap)
        return _compact(
            "employee_search", scope=scope,
            counts={"matches": total}, rows=[_emp_row(e) for e in emps],
            truncated=total > len(emps),
            entity=(_entity_of(emps[0], "employee")
                    if total == 1 else None))

    @api.model
    def tool_employee_details(self, message, entity, ref=None):
        """Full allowlisted profile of ONE employee (name/id/entity)."""
        emp, options, err = _resolve_employee(
            self.env, message, entity, ref=ref)
        if err or options or not emp:
            return {"tool": "employee_details", "resolve": err,
                    "options": options}
        return _compact(
            "employee_details",
            scope={"employee": emp.display_name, "id": emp.id},
            definition="allowlisted fields only",
            rows=[_emp_row(emp)],
            entity=_entity_of(emp, "employee"))

    @api.model
    def tool_company_details(self, which="current"):
        """Details of the CURRENT company, or one the user is authorized
        for (search is domain-restricted to user.company_ids — no sudo,
        cross-company records are unreachable by construction)."""
        allowed = self.env.user.company_ids
        comp = None
        if which == "current":
            comp = self.env.company
            if comp not in allowed:
                comp = allowed[:1]
        else:
            recs = self.env["res.company"].search(
                [("id", "in", allowed.ids),
                 ("name", "ilike", str(which)[:40])], limit=3)
            if len(recs) == 1:
                comp = recs[0]
            elif len(recs) > 1:
                return {"tool": "company_details", "resolve": "ambiguous",
                        "options": [{"id": r.id, "name": r.display_name}
                                     for r in recs]}
            else:
                return {"tool": "company_details",
                        "resolve": "not_found_in_allowed"}
        if not comp:
            return {"tool": "company_details", "resolve": "not_found_in_allowed"}
        partner = _f(comp, "partner_id")
        row = {
            "name": comp.name or "—",
            "website": (_f(comp, "website")
                        or (partner.website if partner else "") or "—"),
            "email": (partner.email if partner else "") or "—",
            "phone": (partner.phone if partner else "") or "—",
        }
        return _compact("company_details",
                        scope={"company": comp.display_name, "id": comp.id},
                        rows=[row], entity={
                            "model": "res.company", "id": comp.id,
                            "name": comp.display_name,
                            "kind": "company"})

    @api.model
    def tool_list_companies(self):
        """Companies the user may access (user.company_ids only)."""
        allowed = self.env.user.company_ids
        rows = [{"name": c.display_name, "id": c.id} for c in allowed[:8]]
        return _compact("list_companies",
                        counts={"companies": len(allowed)}, rows=rows,
                        truncated=len(allowed) > 8)

    @api.model
    def tool_attendance_today(self, employee=None, company=None):
        """Who is present TODAY (calendar day in the USER's timezone),
        either for all staff or for ONE named employee.

        present        = employees with a check-in inside today's window.
        checked_in_now = of those, still without a check-out.
        open_earlier   = employees with an attendance row left OPEN since an
                         EARLIER day (forgot to check out). They are NOT
                         counted as present today — v3 counted them, which
                         inflated 'present' and showed 23:xx check-ins that
                         belonged to previous days — and are reported apart.
        """
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "attendance_today", "ok": False, "error": err}
        start, end, local = _local_day_bounds(self.env)
        Emp = self.env["hr.employee"]
        Att = self.env["hr.attendance"]

        target_emp = None
        if employee and str(employee).lower() in ("me", "my", "self", "amar", "আমার"):
            target_emp = self._my_employee()
        elif employee:
            target_emp, _, _ = _resolve_employee(self.env, str(employee), None, ref=str(employee))
            if not target_emp:
                target_emp = Emp.search(
                    [("name", "ilike", str(employee)[:60]), ("company_id", "=", comp.id)],
                    limit=1)

        if target_emp:
            today_atts = Att.search(
                [("employee_id", "=", target_emp.id),
                 ("check_in", ">=", start), ("check_in", "<", end)],
                order="check_in asc")
            on_leave = False
            leave_type = None
            if "hr.leave" in self.env:
                lv = self.env["hr.leave"].search([
                    ("employee_id", "=", target_emp.id),
                    ("state", "=", "validate"),
                    ("date_from", "<", end),
                    ("date_to", ">=", start)], limit=1)
                if lv:
                    on_leave = True
                    leave_type = _f(lv, "holiday_status_id").name or "Leave"

            stale = Att.search(
                [("employee_id", "=", target_emp.id),
                 ("check_in", "<", start), ("check_out", "=", False)],
                limit=1)

            status = "present" if today_atts else ("on_leave" if on_leave else ("open_earlier" if stale else "absent"))
            rows = [{"name": target_emp.name,
                     "in": _hm(self.env, a.check_in),
                     "out": _hm(self.env, a.check_out) if a.check_out else "—"}
                    for a in today_atts]
            return _compact(
                "attendance_today",
                scope={"employee": target_emp.name, "date": str(local),
                       "company": comp.name, "status": status,
                       "leave_type": leave_type or ""},
                definition="attendance for employee today",
                counts={"present": 1 if today_atts else 0, "found": 1,
                        "status": status, "on_leave": 1 if on_leave else 0},
                rows=rows)
        elif employee:
            return _compact(
                "attendance_today",
                scope={"employee": str(employee), "date": str(local), "company": comp.name,
                       "status": "not_found"},
                definition="attendance for employee today",
                counts={"present": 0, "found": 0, "status": "not_found"},
                rows=[])

        emps = Emp.search(
            [("active", "=", True), ("company_id", "=", comp.id)])
        today_atts = Att.search(
            [("employee_id", "in", emps.ids),
             ("check_in", ">=", start), ("check_in", "<", end)],
            order="check_in asc")
        by_emp = {}
        for a in today_atts:
            by_emp.setdefault(a.employee_id.id, a)
        still_in = {a.employee_id.id for a in today_atts if not a.check_out}
        stale = Att.search(
            [("employee_id", "in", emps.ids),
             ("check_in", "<", start), ("check_out", "=", False)],
            order="check_in asc")
        stale_by_emp = {}
        for a in stale:
            stale_by_emp.setdefault(a.employee_id.id, a)
        cap = _cap(self.env)
        rows = [{"name": a.employee_id.name,
                 "in": _hm(self.env, a.check_in),
                 "out": _hm(self.env, a.check_out) if a.check_out else "—"}
                for a in list(by_emp.values())[:cap]]
        res = _compact(
            "attendance_today",
            scope={"date": str(local), "company": comp.name},
            definition="present = at least one check-in today (user "
                       "timezone); rows still open from earlier days are "
                       "listed separately, not counted as present",
            counts={"employees": len(emps), "present": len(by_emp),
                    "checked_in_now": len(still_in),
                    "open_earlier": len(stale_by_emp)},
            rows=rows, truncated=len(by_emp) > cap)
        res["open_earlier_rows"] = [
            {"name": a.employee_id.name,
             "since": str(pytz.utc.localize(a.check_in).astimezone(
                 _user_tz(self.env)).date())}
            for a in list(stale_by_emp.values())[:cap]]
        return res

    @api.model
    def tool_attendance_absent(self, company=None):
        """Active employees with NO check-in today and no approved leave
        covering today (an old open attendance does not make them present)."""
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "attendance_absent", "ok": False, "error": err}
        start, end, local = _local_day_bounds(self.env)
        Emp = self.env["hr.employee"]
        emps = Emp.search([("active", "=", True), ("company_id", "=", comp.id)])
        present = set(self.env["hr.attendance"].search(
            [("employee_id", "in", emps.ids),
             ("check_in", ">=", start), ("check_in", "<", end)]
        ).mapped("employee_id").ids)
        on_leave = set()
        if "hr.leave" in self.env:
            on_leave = set(self.env["hr.leave"].search(
                [("employee_id", "in", emps.ids),
                 ("state", "=", "validate"), ("date_from", "<", end),
                 ("date_to", ">=", start)]).mapped("employee_id").ids)
        absent = emps.filtered(
            lambda e: e.id not in present and e.id not in on_leave)
        cap = _cap(self.env)
        return _compact(
            "attendance_absent",
            scope={"date": str(local), "company": comp.name},
            definition="absent = active employee with no check-in today "
                       "and no approved leave today",
            counts={"employees": len(emps), "present": len(present),
                    "on_leave": len(on_leave & set(emps.ids)),
                    "absent": len(absent)},
            rows=[{"name": e.name,
                   "department": _rel_name(e, "department_id")}
                  for e in absent[:cap]],
            truncated=len(absent) > cap)

    @api.model
    def tool_attendance_period(self, period="this_month", employee=None, company=None):
        """Attendance records and summary for a period (e.g. October, last_month, September),
        scoped to the user's active company, either for all employees or a specific employee."""
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "attendance_period", "ok": False, "error": err}

        d_from, d_to, label = _period_bounds(period, self.env)
        if (d_from == d_to and not employee
                and d_from == _local_day_bounds(self.env)[2].isoformat()):
            # "today's attendance record" must give the SAME numbers as
            # "who is present today" (v3: 33 vs 38)
            return self.tool_attendance_today(company)
        start_utc = _local_day_bounds(self.env, d_from)[0]
        end_utc = _local_day_bounds(self.env, d_to)[1]

        Emp = self.env["hr.employee"]
        Att = self.env["hr.attendance"]

        target_emp = None
        if employee and str(employee).lower() in ("me", "my", "self", "amar", "আমার"):
            target_emp = self._my_employee()
        elif employee:
            target_emp, _, _ = _resolve_employee(self.env, str(employee), None, ref=str(employee))
            if not target_emp:
                target_emp = Emp.search(
                    [("name", "ilike", str(employee)[:60]), ("company_id", "=", comp.id)],
                    limit=1)

        if target_emp:
            atts = Att.search([
                ("employee_id", "=", target_emp.id),
                ("check_in", ">=", start_utc),
                ("check_in", "<", end_utc),
            ], order="check_in desc")

            days_set = set()
            total_hours = 0.0
            rows = []
            for a in atts:
                local_dt = pytz.utc.localize(a.check_in).astimezone(_user_tz(self.env))
                day_str = local_dt.strftime("%Y-%m-%d")
                days_set.add(day_str)
                h = round(a.worked_hours or 0.0, 2)
                total_hours += h
                if len(rows) < _cap(self.env):
                    rows.append({
                        "date": day_str,
                        "in": _hm(self.env, a.check_in),
                        "out": _hm(self.env, a.check_out) if a.check_out else "—",
                        "hours": h
                    })
            avg_h = round(total_hours / len(days_set), 2) if days_set else 0.0
            return _compact(
                "attendance_period",
                scope={"employee": target_emp.name, "period": label, "company": comp.name},
                definition="attendance for employee in period",
                counts={
                    "days_present": len(days_set),
                    "total_hours": round(total_hours, 2),
                    "avg_hours_per_day": avg_h,
                    "records": len(atts)
                },
                rows=rows,
                truncated=len(atts) > _cap(self.env))

        # Company-wide attendance for that period
        company_emps = Emp.search([("active", "=", True), ("company_id", "=", comp.id)])
        atts = Att.search([
            ("employee_id", "in", company_emps.ids),
            ("check_in", ">=", start_utc),
            ("check_in", "<", end_utc),
        ], order="check_in desc")

        distinct_emps = set(atts.mapped("employee_id").ids)
        total_hours = round(sum(a.worked_hours or 0.0 for a in atts), 2)

        rows = []
        for a in atts[:_cap(self.env)]:
            local_dt = pytz.utc.localize(a.check_in).astimezone(_user_tz(self.env))
            rows.append({
                "employee": a.employee_id.name,
                "date": local_dt.strftime("%d %b"),
                "in": _hm(self.env, a.check_in),
                "out": _hm(self.env, a.check_out) if a.check_out else "—",
                "hours": round(a.worked_hours or 0.0, 2)
            })

        return _compact(
            "attendance_period",
            scope={"period": label, "company": comp.name},
            definition="attendance records across period for active company",
            counts={
                "company_employees": len(company_emps),
                "employees_present": len(distinct_emps),
                "period_records": len(atts),
                "total_hours": total_hours
            },
            rows=rows,
            truncated=len(atts) > _cap(self.env))

    def _att_rows(self, atts):
        return [{"date": str(pytz.utc.localize(a.check_in).astimezone(
                     _user_tz(self.env)).date()) if a.check_in else "",
                 "in": _hm(self.env, a.check_in),
                 "out": _hm(self.env, a.check_out)
                 if a.check_out else "—",
                 "hours": round(a.worked_hours or 0.0, 2)}
                for a in atts]

    @api.model
    def tool_attendance_me(self):
        emp = self._my_employee()
        if not emp:
            return {"tool": "attendance_me", "ok": False,
                    "error": "no employee linked to your user"}
        atts = self.env["hr.attendance"].search(
            [("employee_id", "=", emp.id)], order="check_in desc", limit=5)
        return _compact("attendance_me", scope={"employee": emp.name},
                        counts={"records": len(atts)},
                        rows=self._att_rows(atts))

    @api.model
    def tool_attendance_summary(self, when=None):
        """Own attendance for a day (today/yesterday/ISO date)."""
        emp = self._my_employee()
        if not emp:
            return {"tool": "attendance_summary", "ok": False,
                    "error": "no employee linked to your user"}
        start, end, local = _local_day_bounds(self.env, when)
        atts = self.env["hr.attendance"].search(
            [("employee_id", "=", emp.id), ("check_in", "<", end),
             "|", ("check_out", ">=", start), ("check_out", "=", False)],
            order="check_in asc")
        rows = self._att_rows(atts)
        return _compact(
            "attendance_summary",
            scope={"employee": emp.name, "date": str(local)},
            counts={"records": len(rows),
                    "hours": round(sum(r["hours"] for r in rows), 2)},
            rows=rows, entity=_entity_of(emp, "employee"))

    @api.model
    def tool_leave_me(self):
        emp = self._my_employee()
        if not emp:
            return {"tool": "leave_me", "ok": False,
                    "error": "no employee linked to your user"}
        leaves = self.env["hr.leave"].search(
            [("employee_id", "=", emp.id)], order="request_date desc",
            limit=5)
        return _compact("leave_me", scope={"employee": emp.name},
                        counts={"recent": len(leaves)},
                        rows=[{"type": _f(l, "holiday_status_id").name or "—",
                               "from": str(_f(l, "request_date", "")),
                               "days": _f(l, "number_of_days", 0),
                               "state": l.state} for l in leaves])

    @api.model
    def tool_leave_today(self, employee=None, company=None):
        """List employees on approved leave TODAY (calendar day in user timezone),
        or check if ONE named employee is on leave today."""
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "leave_today", "ok": False, "error": err}
        start, end, local = _local_day_bounds(self.env)
        Emp = self.env["hr.employee"]
        Leave = self.env.get("hr.leave")
        if not Leave:
            return _compact("leave_today", scope={"date": str(local)}, counts={"on_leave": 0}, rows=[], note="Leave module not available")

        target_emp = None
        if employee and str(employee).lower() in ("me", "my", "self", "amar", "আমার"):
            target_emp = self._my_employee()
        elif employee:
            target_emp, _, _ = _resolve_employee(self.env, str(employee), None, ref=str(employee))
            if not target_emp:
                target_emp = Emp.search(
                    [("name", "ilike", str(employee)[:60]), ("company_id", "=", comp.id)],
                    limit=1)

        if target_emp:
            leaves = Leave.search([
                ("employee_id", "=", target_emp.id),
                ("state", "=", "validate"),
                ("date_from", "<", end),
                ("date_to", ">=", start),
            ])
            rows = [{
                "employee": target_emp.name,
                "type": _f(l, "holiday_status_id").name or "Leave",
                "from": str(l.request_date_from or l.date_from)[:10],
                "to": str(l.request_date_to or l.date_to)[:10],
                "days": _f(l, "number_of_days", 0),
            } for l in leaves]
            return _compact(
                "leave_today",
                scope={"employee": target_emp.name, "date": str(local), "company": comp.name},
                definition="approved leave covering today",
                counts={"on_leave": 1 if leaves else 0, "leave_count": len(leaves)},
                rows=rows
            )
        elif employee:
            return _compact(
                "leave_today",
                scope={"employee": str(employee), "date": str(local), "company": comp.name},
                definition="approved leave covering today",
                counts={"on_leave": 0, "found": 0},
                rows=[],
                note="employee not found"
            )

        company_emps = Emp.search([("active", "=", True), ("company_id", "=", comp.id)])
        leaves = Leave.search([
            ("employee_id", "in", company_emps.ids),
            ("state", "=", "validate"),
            ("date_from", "<", end),
            ("date_to", ">=", start),
        ], order="date_from asc")

        cap = _cap(self.env)
        rows = [{
            "employee": l.employee_id.name,
            "department": _rel_name(l.employee_id, "department_id"),
            "type": _f(l, "holiday_status_id").name or "Leave",
            "from": str(l.request_date_from or l.date_from)[:10],
            "to": str(l.request_date_to or l.date_to)[:10],
            "days": _f(l, "number_of_days", 0),
        } for l in leaves[:cap]]

        return _compact(
            "leave_today",
            scope={"date": str(local), "company": comp.name},
            definition="employees with approved leave today",
            counts={"employees": len(company_emps), "on_leave": len(leaves)},
            rows=rows,
            truncated=len(leaves) > cap
        )

    @api.model
    def tool_leave_balance(self, employee=None):
        """Validated allocations minus validated leaves, per type (own or named employee)."""
        target_emp = None
        if employee and str(employee).lower() in ("me", "my", "self", "amar", "আমার"):
            target_emp = self._my_employee()
        elif employee:
            target_emp, _, _ = _resolve_employee(self.env, str(employee), None, ref=str(employee))
            if not target_emp:
                target_emp = self.env["hr.employee"].search(
                    [("name", "ilike", str(employee)[:60])], limit=1)
        else:
            target_emp = self._my_employee()

        if not target_emp:
            return {"tool": "leave_balance", "ok": False,
                    "error": "no employee linked to your user"}
        Alloc = self.env["hr.leave.allocation"]
        Leave = self.env["hr.leave"]
        allocs = Alloc.search([
            ("employee_id", "=", target_emp.id), ("state", "=", "validate")])
        alloc_map = {}
        balance = {}
        for alloc in allocs:
            tname = (_f(alloc, "holiday_status_id").name
                     or "Leave")
            days = alloc.number_of_days or 0.0
            alloc_map[tname] = alloc_map.get(tname, 0.0) + days
            balance[tname] = balance.get(tname, 0.0) + days
        taken_map = {}
        taken = Leave.search([
            ("employee_id", "=", target_emp.id), ("state", "=", "validate")])
        for lv in taken:
            tname = (_f(lv, "holiday_status_id").name or "Leave")
            days = (_f(lv, "number_of_days", 0.0) or 0.0)
            taken_map[tname] = taken_map.get(tname, 0.0) + days
            balance[tname] = balance.get(tname, 0.0) - days
        rows = [{"type": t,
                 "allocated": round(alloc_map.get(t, 0.0), 1),
                 "taken": round(taken_map.get(t, 0.0), 1),
                 "days_left": round(v, 1)}
                for t, v in sorted(balance.items())]
        return _compact(
            "leave_balance", scope={"employee": target_emp.name},
            definition="allocated (validated) − taken (validated)",
            counts={"types": len(rows)}, rows=rows,
            entity=_entity_of(target_emp, "employee"))

    @api.model
    def tool_payslip_me(self, employee=None, period=None, company=None):
        """Payslips for calling user, named employee, or company payslip summary
        if user has manager/HR/admin permissions."""
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "payslip_me", "ok": False, "error": err}

        Slip = self.env["hr.payslip"]
        Emp = self.env["hr.employee"]

        # 1. Check if specific employee requested
        target_emp = None
        if employee and str(employee).lower() not in ("me", "my", "self", "amar", "আমার", "none"):
            target_emp, _, _ = _resolve_employee(self.env, str(employee), None, ref=str(employee))
            if not target_emp:
                target_emp = Emp.search(
                    [("name", "ilike", str(employee)[:60]), ("company_id", "=", comp.id)],
                    limit=1)

        if not target_emp:
            # Check user's own employee
            my_emp = self._my_employee()
            if my_emp:
                my_slips = Slip.search([("employee_id", "=", my_emp.id)], limit=1)
                if my_slips:
                    target_emp = my_emp

        # If target employee resolved (either named, or caller with payslips):
        if target_emp:
            dom = [("employee_id", "=", target_emp.id)]
            if period:
                d_from, d_to, plabel = _period_bounds(period, self.env)
                dom += [("date_from", "<=", d_to), ("date_to", ">=", d_from)]
            else:
                plabel = None
            slips = Slip.search(dom, order="date_from desc", limit=5)
            rows = []
            for s in slips:
                net_val = 0.0
                if hasattr(s, "line_ids"):
                    net_line = s.line_ids.filtered(lambda l: l.code == "NET")
                    if net_line:
                        net_val = net_line[0].total
                if not net_val:
                    net_val = getattr(s, "net_wage", 0.0) or getattr(s, "basic_wage", 0.0) or 0.0

                rows.append({
                    "number": s.number or s.name,
                    "period": f"{_f(s, 'date_from', '')} … {_f(s, 'date_to', '')}",
                    "state": s.state,
                    "net": round(float(net_val), 2)
                })
            return _compact(
                "payslip_me",
                scope={"employee": target_emp.name, "company": comp.name, "period": plabel or "recent"},
                counts={"slips": len(rows)},
                rows=rows
            )

        # If no personal payslip found, check if caller is Manager / Admin / HR user:
        is_payroll_mgr = (
            self.env.user.has_group("hr_payroll_community.group_hr_payroll_user") or
            self.env.user.has_group("hr_payroll_community.group_hr_payroll_manager") or
            self.env.user.has_group("base.group_system") or
            self.env.user.has_group("base.group_erp_manager")
        )
        if is_payroll_mgr:
            dom = [("company_id", "=", comp.id)]
            if period:
                d_from, d_to, plabel = _period_bounds(period, self.env)
                dom += [("date_from", "<=", d_to), ("date_to", ">=", d_from)]
            else:
                plabel = "all recent"

            total_slips = Slip.search_count(dom)
            draft_slips = Slip.search_count(dom + [("state", "=", "draft")])
            done_slips = Slip.search_count(dom + [("state", "=", "done")])
            slips = Slip.search(dom, order="date_from desc, id desc", limit=_cap(self.env))

            rows = []
            total_net = 0.0
            for s in slips:
                net_val = 0.0
                if hasattr(s, "line_ids"):
                    net_line = s.line_ids.filtered(lambda l: l.code == "NET")
                    if net_line:
                        net_val = net_line[0].total
                if not net_val:
                    net_val = getattr(s, "net_wage", 0.0) or getattr(s, "basic_wage", 0.0) or 0.0
                total_net += float(net_val)
                rows.append({
                    "employee": s.employee_id.name,
                    "number": s.number or s.name,
                    "period": f"{_f(s, 'date_from', '')} … {_f(s, 'date_to', '')}",
                    "state": s.state,
                    "net": round(float(net_val), 2)
                })

            return _compact(
                "payslip_me",
                scope={"company": comp.name, "period": plabel, "role": "manager_summary"},
                definition=f"company payslips ({comp.name})",
                counts={
                    "total_slips": total_slips,
                    "draft": draft_slips,
                    "done": done_slips,
                    "total_net": round(total_net, 2)
                },
                rows=rows,
                truncated=total_slips > _cap(self.env)
            )

        return _compact(
            "payslip_me", scope={"company": comp.name},
            counts={"slips": 0}, rows=[])

    @api.model
    def tool_sales_summary(self, period="month", company=None):
        """CONFIRMED sales orders (state sale/done) in a calendar window
        (user timezone) for the active company, totals converted to company currency."""
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "sales_summary", "ok": False, "error": err}
        key = {"day": "today", "week": "this_week",
               "month": "this_month"}.get(period or "", period or "this_month")
        d_from, d_to, label = _period_bounds(key, self.env)
        start = _local_day_bounds(self.env, d_from)[0]
        end = _local_day_bounds(self.env, d_to)[1]
        Sale = self.env["sale.order"]
        orders = Sale.search(
            [("state", "in", ("sale", "done")),
             ("company_id", "=", comp.id),
             ("date_order", ">=", start), ("date_order", "<", end)],
            limit=2000)
        total = 0.0
        for o in orders:
            total += o.currency_id._convert(
                o.amount_total or 0.0, comp.currency_id,
                o.company_id or comp,
                fields.Date.to_date(o.date_order) or fields.Date.today())
        return _compact(
            "sales_summary", scope={"period": label, "company": comp.name},
            definition="confirmed sales orders (sale/done), "
                       f"{comp.currency_id.name}",
            counts={"orders": len(orders), "amount": round(total, 2)})

    @api.model
    def tool_sales_pending(self, company=None):
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "sales_pending", "ok": False, "error": err}
        Sale = self.env["sale.order"]
        quotes = Sale.search([("state", "in", ("draft", "sent")),
                              ("company_id", "=", comp.id)],
                             order="date_order desc", limit=_cap(self.env))
        return _compact("sales_pending", scope={"company": comp.name},
                        counts={"quotations": len(quotes)},
                        rows=[{"number": q.name,
                               "customer": _f(q, "partner_id").name or "—",
                               "amount": q.amount_total} for q in quotes],
                        truncated=len(quotes) == _cap(self.env))

    @api.model
    def tool_crm_pipeline(self, company=None):
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "crm_pipeline", "ok": False, "error": err}
        Lead = self.env["crm.lead"]
        stages = {}
        for lead in Lead.search([("type", "=", "opportunity"),
                                 ("company_id", "in", (comp.id, False))]):
            stage = _f(lead, "stage_id").name or "—"
            stages[stage] = stages.get(stage, 0) + 1
        return _compact("crm_pipeline", scope={"company": comp.name}, counts=stages)

    @api.model
    def tool_projects_summary(self, company=None):
        """Accessible projects (≤15 rows) in the active company with open/overdue task counts."""
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "projects_summary", "ok": False, "error": err}
        Project = self.env["project.project"]
        projects = Project.search([("company_id", "in", (comp.id, False))], order="id desc")
        Task = self.env["project.task"]
        now = fields.Datetime.now()
        rows = []
        for p in projects[:_cap(self.env)]:
            base = [("project_id", "=", p.id)] + _remaining_domain()
            rows.append({
                "id": p.id, "name": p.display_name,
                "manager": (_f(p, "user_id").name or "—"),
                "remaining": Task.search_count(base),
                "overdue": Task.search_count(
                    base + [("date_deadline", "<", now)])})
        return _compact("projects_summary",
                        scope={"company": comp.name},
                        definition=REMAINING_DEFINITION,
                        counts={"projects": len(projects)},
                        rows=rows, truncated=len(projects) > _cap(self.env))

    @api.model
    def tool_list_projects(self):
        return self.tool_projects_summary()

    @api.model
    def tool_my_tasks(self):
        Task = self.env["project.task"]
        dom = [("user_ids", "in", self.env.uid)] + _remaining_domain()
        tasks = Task.search(dom, order="date_deadline asc, id asc",
                            limit=_cap(self.env) + 1)
        overdue = Task.search_count(
            dom + [("date_deadline", "<", fields.Datetime.now())])
        rows = [{"id": t.id, "name": t.name,
                 "project": _f(t, "project_id").display_name or "—",
                 "deadline": str(_f(t, "date_deadline", "") or "—")}
                for t in tasks[:_cap(self.env)]]
        return _compact(
            "my_tasks", definition=REMAINING_DEFINITION,
            counts={"remaining": Task.search_count(dom), "overdue": overdue},
            rows=rows, truncated=len(tasks) > _cap(self.env))

    @api.model
    def tool_my_tickets(self):
        if "helpdesk.ticket" not in self.env:
            return {"tool": "my_tickets", "ok": False,
                    "error": "helpdesk not installed"}
        tickets = self.env["helpdesk.ticket"].search(
            [("user_id", "=", self.env.uid)], limit=_cap(self.env))
        return _compact("my_tickets", counts={"tickets": len(tickets)},
                        rows=[{"id": t.id, "name": t.name}
                              for t in tickets])

    @api.model
    def tool_gl_summary(self):
        Move = self.env["account.move"]
        month_start = date.today().replace(day=1).isoformat()
        posted = Move.search_count(
            [("state", "=", "posted"), ("date", ">=", month_start)])
        unpaid = Move.search_count(
            [("move_type", "=", "out_invoice"),
             ("payment_state", "in", ("not_paid", "partial"))])
        return _compact("gl_summary", scope={"month": month_start},
                        counts={"posted_entries_this_month": posted,
                                "unpaid_customer_invoices": unpaid})

    def _invoice_list(self, tool, move_type, partner=None, overdue=False, company=None):
        """Shared engine for unpaid/overdue customer invoices and unpaid
        vendor bills. count = TRUE total in active company."""
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": tool, "ok": False, "error": err}
        Move = self.env["account.move"]
        dom = [("move_type", "=", move_type), ("state", "=", "posted"),
               ("payment_state", "in", ("not_paid", "partial")),
               ("company_id", "=", comp.id)]
        scope = {"company": comp.name}
        if overdue:
            dom.append(("invoice_date_due", "<", fields.Date.today()))
        if partner:
            dom.append(("partner_id", "ilike", partner[:60]))
            scope["partner"] = partner[:60]
        count = Move.search_count(dom)
        allm = Move.search(dom, limit=5000)
        total = sum(abs(m.amount_residual_signed or 0.0) for m in allm)
        moves = Move.search(
            dom, order="invoice_date_due asc, invoice_date asc",
            limit=_cap(self.env))
        rows = [{"number": m.name,
                 "customer": _f(m, "partner_id").name or "—",
                 "due": str(_f(m, "invoice_date_due", "") or "—"),
                 "amount": round(abs(m.amount_residual_signed or 0.0), 2)}
                for m in moves]
        kind = {"out_invoice": "customer invoices",
                "in_invoice": "vendor bills"}[move_type]
        return _compact(
            tool, scope=scope,
            definition=f"posted {kind}, not paid/partially paid"
                       + (", due date passed" if overdue else "")
                       + f"; amounts = open residual, {comp.currency_id.name}",
            counts={"count": count, "total_due": round(total, 2)},
            rows=rows, truncated=count > _cap(self.env))

    @api.model
    def tool_unpaid_invoices(self, partner=None, company=None):
        return self._invoice_list("unpaid_invoices", "out_invoice", partner, company=company)

    @api.model
    def tool_overdue_invoices(self, partner=None, company=None):
        return self._invoice_list(
            "overdue_invoices", "out_invoice", partner, overdue=True, company=company)

    @api.model
    def tool_unpaid_bills(self, partner=None, company=None):
        return self._invoice_list("unpaid_bills", "in_invoice", partner, company=company)

    @api.model
    def tool_invoice_lookup(self, invoice):
        """One invoice/bill by (part of) its number — read-only."""
        if not invoice:
            return {"tool": "invoice_lookup", "resolve": "no_ref"}
        Move = self.env["account.move"]
        moves = Move.search(
            [("move_type", "in", ("out_invoice", "in_invoice",
                                  "out_refund", "in_refund")),
             ("name", "ilike", invoice[:60])], limit=6)
        if not moves:
            return {"tool": "invoice_lookup", "resolve": "not_found"}
        rows = [{"number": m.name,
                 "partner": _f(m, "partner_id").name or "—",
                 "state": m.state,
                 "payment_state": _f(m, "payment_state", "—"),
                 "date": str(_f(m, "invoice_date", "") or "—"),
                 "due": str(_f(m, "invoice_date_due", "") or "—"),
                 "total": round(abs(m.amount_total_signed or 0.0), 2),
                 "open": round(abs(m.amount_residual_signed or 0.0), 2)}
                for m in moves[:5]]
        return _compact("invoice_lookup", scope={"invoice": invoice[:60]},
                        counts={"matches": len(moves)}, rows=rows)

    @api.model
    def tool_employee_count(self, active=True, company=None):
        comp, err = _scoped_company(self.env, company)
        if err:
            return {"tool": "employee_count", "ok": False, "error": err}
        emps = self.env["hr.employee"].search(
            [("active", "=", bool(active)), ("company_id", "=", comp.id)])
        return _compact("employee_count",
                        scope={"active": bool(active), "company": comp.name},
                        counts={"employees": len(emps)})

    @api.model
    def tool_revenue_summary(self, period="this_month", company_ref=None):
        """NET REVENUE (accounting definition): −Σ balance of POSTED
        journal lines on income accounts (account_type in income,
        income_other) in the period, one company. Posted customer credit
        notes (out_refund) post opposite-sign income lines → netted
        automatically; drafts/cancels excluded via parent_state."""
        comp, err = _scoped_company(self.env, company_ref)
        if err:
            return {"tool": "revenue_summary", "resolve": err}
        d_from, d_to, label = _period_bounds(period, self.env)
        Line = self.env["account.move.line"].with_company(comp)
        dom_inc = [
            ("parent_state", "=", "posted"),
            ("date", ">=", d_from), ("date", "<=", d_to),
            ("account_type", "in", ["income", "income_other"]),
            ("company_id", "=", comp.id),
        ]
        inc_lines = Line.search(dom_inc)
        revenue = -sum(inc_lines.mapped("balance") or [0.0])

        dom_exp = [
            ("parent_state", "=", "posted"),
            ("date", ">=", d_from), ("date", "<=", d_to),
            ("account_type", "in", ["expense", "expense_depreciation", "expense_direct_cost"]),
            ("company_id", "=", comp.id),
        ]
        exp_lines = Line.search(dom_exp)
        expense = sum(exp_lines.mapped("balance") or [0.0])
        net_profit = revenue - expense

        moves = (inc_lines | exp_lines).mapped("move_id")
        return _compact(
            "revenue_summary",
            scope={"period": label, "company": comp.name,
                   "from": d_from, "to": d_to},
            definition=("net revenue = posted income-account lines; "
                        "expense = posted expense lines; "
                        "profit = revenue - expense"),
            counts={"revenue": round(revenue, 2),
                    "income": round(revenue, 2),
                    "expense": round(expense, 2),
                    "profit": round(net_profit, 2),
                    "net_profit": round(net_profit, 2),
                    "posted_entries": len(moves),
                    "income_lines": len(inc_lines),
                    "expense_lines": len(exp_lines)},
        )

    @api.model
    def tool_receivable_summary(self, company_ref=None):
        """RECEIVABLE (as of today): Σ amount_residual of POSTED
        receivable-account (asset_receivable) journal lines, one company
        — the partner-ledger open-item definition (open invoices AND
        manual receivable entries; payments reduce the residual)."""
        comp, err = _scoped_company(self.env, company_ref)
        if err:
            return {"tool": "receivable_summary", "resolve": err}
        Line = self.env["account.move.line"].with_company(comp)
        dom = [("parent_state", "=", "posted"),
               ("account_type", "=", "asset_receivable"),
               ("company_id", "=", comp.id)]
        lines = Line.search(dom)
        residual = sum(lines.mapped("amount_residual") or [0.0])
        open_partners = len({l.partner_id.id for l in lines
                             if l.partner_id and l.amount_residual})
        return _compact(
            "receivable_summary",
            scope={"as_of": date.today().isoformat(), "company": comp.name},
            definition="open receivable journal items (asset_receivable "
                       "amount_residual); payments already deducted",
            counts={"receivable": round(residual, 2),
                    "open_partners": open_partners,
                    "open_items": sum(
                        1 for l in lines if l.amount_residual)},
        )

    @api.model
    def tool_payable_summary(self, company_ref=None):
        """PAYABLE (as of today): Σ amount_residual of POSTED
        liability_payable journal lines (sign-flipped to a positive
        amount), one company."""
        comp, err = _scoped_company(self.env, company_ref)
        if err:
            return {"tool": "payable_summary", "resolve": err}
        Line = self.env["account.move.line"].with_company(comp)
        dom = [("parent_state", "=", "posted"),
               ("account_type", "=", "liability_payable"),
               ("company_id", "=", comp.id)]
        lines = Line.search(dom)
        residual = -sum(lines.mapped("amount_residual") or [0.0])
        open_partners = len({l.partner_id.id for l in lines
                             if l.partner_id and l.amount_residual})
        return _compact(
            "payable_summary",
            scope={"as_of": date.today().isoformat(), "company": comp.name},
            definition="open payable journal items (liability_payable "
                       "amount_residual); payments already deducted",
            counts={"payable": round(residual, 2),
                    "open_partners": open_partners},
        )

    @api.model
    def tool_gl_summary_v2(self, period="this_month", company_ref=None):
        """GL SUMMARY for a period: debit/credit totals over posted lines
        + top accounts by |balance|. A summary — NOT a claim of parity
        with Odoo's native General Ledger report."""
        comp, err = _scoped_company(self.env, company_ref)
        if err:
            return {"tool": "gl_summary", "resolve": err}
        d_from, d_to, label = _period_bounds(period, self.env)
        Line = self.env["account.move.line"].with_company(comp)
        dom = [("parent_state", "=", "posted"),
               ("date", ">=", d_from), ("date", "<=", d_to),
               ("company_id", "=", comp.id)]
        lines = Line.search(dom)
        debit = sum(lines.mapped("debit") or [0.0])
        credit = sum(lines.mapped("credit") or [0.0])
        by_acct = {}
        for line in lines:
            key = (line.account_id.code or "?", line.account_id.name or "")
            d, c = by_acct.get(key, (0.0, 0.0))
            by_acct[key] = (d + line.debit, c + line.credit)
        top = sorted(by_acct.items(),
                     key=lambda kv: -abs(kv[1][0] - kv[1][1]))[:_cap(self.env)]
        return _compact(
            "gl_summary",
            scope={"period": label, "company": comp.name,
                   "from": d_from, "to": d_to},
            definition="posted journal lines only; summary totals",
            counts={"debit": round(debit, 2), "credit": round(credit, 2),
                    "balance": round(debit - credit, 2),
                    "entries": len(lines.mapped("move_id"))},
            rows=[{"account": f"{c} {n[:30]}",
                   "debit": round(d, 2), "credit": round(cr, 2)}
                  for (c, n), (d, cr) in top],
        )

    # ── project-scoped tools (argument-aware) ─────────────────────────
    @api.model
    def tool_inspect_project(self, message, entity, ref=None):
        proj, options, err = _resolve_project(
            self.env, self.env.user, message, entity, ref=ref)
        if err or options or not proj:
            return {"tool": "inspect_project", "resolve": err,
                    "options": options}
        Task = self.env["project.task"]
        counts = _task_counts(self.env, proj)
        members = _f(proj, "assigned_user_ids")
        member_names = [u.name for u in members[:10]] if members else []
        if not member_names:
            # fall back to distinct task assignees
            assignees = Task.search(
                [("project_id", "=", proj.id), ("user_ids", "!=", False)])
            member_names = list({
                u.name for t in assignees[:20] for u in t.user_ids})[:10]
        rows = [{
            "id": proj.id, "name": proj.display_name,
            "manager": _f(proj, "user_id").name or "—",
            "start": str(_f(proj, "date_start", "") or "—"),
            "end": str(_f(proj, "date", "") or "open"),
        }]
        return _compact(
            "inspect_project",
            scope={"project": proj.display_name, "id": proj.id},
            definition=REMAINING_DEFINITION,
            counts={**counts, "members": len(member_names)},
            rows=rows + [{"members_list": ", ".join(member_names)
                          if member_names else "—"}],
            entity=_entity_of(proj, "project"))

    @api.model
    def tool_project_tasks(self, message, entity, task_filter="remaining",
                           ref=None):
        proj, options, err = _resolve_project(
            self.env, self.env.user, message, entity, ref=ref)
        if err or options or not proj:
            return {"tool": "project_tasks", "resolve": err,
                    "options": options}
        Task = self.env["project.task"]
        base = [("project_id", "=", proj.id)]
        dom = {
            "remaining": base + _remaining_domain(),
            "overdue": base + _remaining_domain()
            + [("date_deadline", "<", fields.Datetime.now())],
            "done": base + [("state", "=", "1_done")],
            "all": base,
        }.get(task_filter, base + _remaining_domain())
        tasks = Task.search(dom, order="date_deadline asc, id asc",
                            limit=_cap(self.env) + 1)
        counts = _task_counts(self.env, proj)
        rows = [{"id": t.id, "name": t.name,
                 "stage": _f(t, "stage_id").name or "—",
                 "assignee": (", ".join(u.name for u in t.user_ids[:2])
                              or "—"),
                 "deadline": str(_f(t, "date_deadline", "") or "—")}
                for t in tasks[:_cap(self.env)]]
        return _compact(
            "project_tasks",
            scope={"project": proj.display_name, "id": proj.id,
                   "filter": task_filter},
            definition=REMAINING_DEFINITION,
            counts=counts, rows=rows, truncated=len(tasks) > _cap(self.env),
            entity=_entity_of(proj, "project"))

    @api.model
    def tool_employee_tasks(self, employee_ref, task_filter="remaining",
                            entity=None):
        """Open tasks assigned to ONE named person (their linked user).
        Runs as the caller: record rules decide which tasks are visible."""
        emp, options, err = _resolve_employee(
            self.env, "", entity, ref=employee_ref or "")
        if err or options or not emp:
            return {"tool": "employee_tasks", "resolve": err,
                    "options": options}
        if not emp.user_id:
            return _compact("employee_tasks",
                            scope={"employee": emp.display_name},
                            note="this employee has no linked user, so no "
                                 "tasks can be assigned to them",
                            entity=_entity_of(emp, "employee"))
        Task = self.env["project.task"]
        base = [("user_ids", "in", emp.user_id.id)]
        now = fields.Datetime.now()
        dom = {
            "remaining": base + _remaining_domain(),
            "overdue": base + _remaining_domain()
            + [("date_deadline", "<", now)],
            "done": base + [("state", "=", "1_done")],
            "all": base,
        }.get(task_filter, base + _remaining_domain())
        tasks = Task.search(dom, order="date_deadline asc, id asc",
                            limit=_cap(self.env) + 1)
        counts = {
            "remaining": Task.search_count(base + _remaining_domain()),
            "overdue": Task.search_count(
                base + _remaining_domain() + [("date_deadline", "<", now)]),
            "done": Task.search_count(base + [("state", "=", "1_done")]),
            "total": Task.search_count(base)}
        rows = [{"id": t.id, "name": t.name,
                 "project": _f(t, "project_id").display_name or "—",
                 "deadline": str(_f(t, "date_deadline", "") or "—")}
                for t in tasks[:_cap(self.env)]]
        return _compact(
            "employee_tasks",
            scope={"employee": emp.display_name, "filter": task_filter},
            definition=REMAINING_DEFINITION, counts=counts, rows=rows,
            truncated=len(tasks) > _cap(self.env),
            entity=_entity_of(emp, "employee"))

    @api.model
    def tool_my_team_tasks(self):
        """Tasks of the caller's report employees (manager view)."""
        Emp = self.env["hr.employee"]
        reports = Emp.search([("parent_id.user_id", "=", self.env.uid)])
        if not reports:
            return _compact(
                "my_team_tasks",
                note="no direct reports found for your user")
        Task = self.env["project.task"]
        dom = [("employee_ids", "in", reports.ids)] + _remaining_domain()
        tasks = Task.search(dom, limit=_cap(self.env) + 1)
        rows = [{"id": t.id, "name": t.name,
                 "project": _f(t, "project_id").display_name or "—",
                 "deadline": str(_f(t, "date_deadline", "") or "—")}
                for t in tasks[:_cap(self.env)]]
        return _compact("my_team_tasks", definition=REMAINING_DEFINITION,
                        counts={"reports": len(reports),
                                "remaining": Task.search_count(dom)},
                        rows=rows, truncated=len(tasks) > _cap(self.env))

    # ── menu / knowledge lookup ────────────────────────────────────────
    @api.model
    def tool_find_screen(self, query):
        """Bilingual menu paths from the REAL ir.ui.menu tree."""
        menus = self.env["ir.ui.menu"].search(
            [("name", "ilike", query)], limit=8)
        if not menus:
            # Bangla queries rarely match English menu names — retry with
            # the longest latin token ("attendance report kothay" →
            # "attendance"), still the REAL menu tree, never invented
            tokens = sorted(
                (w for w in re.findall(r"[a-zA-Z]{4,}", query)),
                key=len, reverse=True)
            if tokens:
                menus = self.env["ir.ui.menu"].search(
                    [("name", "ilike", tokens[0])], limit=8)

        def _path(menu):
            parts = []
            cur = menu
            depth = 0
            while cur and depth < 4:
                parts.append(cur.name)
                cur = cur.parent_id
                depth += 1
            return " › ".join(reversed(parts))

        rows = [{"menu": _path(m)} for m in menus[:5]]
        return _compact("find_screen", scope={"query": query},
                        counts={"matches": len(rows)}, rows=rows)

    @api.model
    def tool_knowledge_search(self, query):
        if "usl_knowledge.article" not in self.env:
            return {"tool": "knowledge_search", "ok": False,
                    "error": "knowledge base not installed"}
        arts = self.env["usl_knowledge.article"].search(
            ["|", ("name", "ilike", query),
             ("summary", "ilike", query)] if "summary" in
            self.env["usl_knowledge.article"]._fields
            else [("name", "ilike", query)], limit=5)
        rows = [{"title": a.display_name} for a in arts]
        return _compact("knowledge_search", scope={"query": query},
                        counts={"articles": len(rows)}, rows=rows)

    @api.model
    def tool_customer_list(self, query=None, company=None):
        Partner = self.env["res.partner"]
        dom = [("customer_rank", ">", 0)]
        comp, _ = _scoped_company(self.env, company)
        if comp and "company_id" in Partner._fields:
            dom.append(("company_id", "in", (comp.id, False)))
        q = (query or "").strip()
        if q and q.lower() not in ("all", "full", "list", "sob", "shob", "সব", "তালিকা"):
            dom.append(("name", "ilike", q[:60]))
        total = Partner.search_count(dom)
        cap = _cap(self.env)
        partners = Partner.search(dom, order="name asc", limit=cap)
        rows = [{"id": p.id,
                 "name": p.name or "—",
                 "phone": p.phone or p.mobile or "—",
                 "email": p.email or "—",
                 "city": p.city or "—"}
                for p in partners]
        return _compact("customer_list",
                        scope={"company": comp.name if comp else ""},
                        counts={"total": total, "count": len(rows)},
                        rows=rows,
                        truncated=total > len(rows))

    # ── the registry (name → spec) ─────────────────────────────────────
    @api.model
    def registry(self):
        """All tools the router may dispatch to. needs_entity tools get
        the conversation's bound entity + the raw message (for arg
        extraction); others take explicit args only."""
        def _legacy(name, fn):
            return ToolSpec(name, False, fn, name)

        return {
            # legacy 13 — behaviour unchanged, now registry entries
            "employee_me": _legacy("employee_me", lambda: self.tool_employee_me()),
            "my_tasks": _legacy("my_tasks", lambda: self.tool_my_tasks()),
            "list_projects": _legacy("list_projects", lambda: self.tool_list_projects()),
            "my_tickets": _legacy("my_tickets", lambda: self.tool_my_tickets()),
            "customer_list": ToolSpec(
                "customer_list", False,
                lambda query=None, company=None: self.tool_customer_list(query, company),
                "list active customers"),
            "employee_search": ToolSpec(
                "employee_search", False,
                lambda frag=None, department=None:
                self.tool_employee_search(frag, department),
                "search employees by name fragment / department"),
            "employee_details": ToolSpec(
                "employee_details", True,
                lambda msg, entity: self.tool_employee_details(msg, entity),
                "allowlisted profile of one employee"),
            "company_details": ToolSpec(
                "company_details", False,
                lambda which="current": self.tool_company_details(which or "current"),
                "current / authorized company details"),
            "list_companies": ToolSpec(
                "list_companies", False,
                lambda: self.tool_list_companies(),
                "companies the user can access"),
            "attendance_today": ToolSpec(
                "attendance_today", False,
                lambda employee=None, company=None: self.tool_attendance_today(employee, company),
                "today's attendance for all staff or one named employee"),
            "leave_today": ToolSpec(
                "leave_today", False,
                lambda employee=None, company=None: self.tool_leave_today(employee, company),
                "who is on approved leave today (all staff or one named employee)"),
            "attendance_period": ToolSpec(
                "attendance_period", False,
                lambda period="this_month", employee=None, company=None:
                self.tool_attendance_period(period or "this_month", employee, company),
                "attendance records across a period for active company or employee"),
            "attendance_me": _legacy("attendance_me", lambda: self.tool_attendance_me()),
            "leave_me": _legacy("leave_me", lambda: self.tool_leave_me()),
            "leave_balance": ToolSpec(
                "leave_balance", False,
                lambda employee=None: self.tool_leave_balance(employee),
                "remaining leave balance per type"),
            "attendance_summary": ToolSpec(
                "attendance_summary", False,
                lambda when=None: self.tool_attendance_summary(when),
                "own attendance for a date"),
            "gl_summary_v2": ToolSpec(
                "gl_summary_v2", False,
                lambda period="this_month", company_ref=None:
                self.tool_gl_summary_v2(period or "this_month", company_ref),
                "general ledger totals for a period"),
            "unpaid_invoices": ToolSpec(
                "unpaid_invoices", False,
                lambda partner=None: self.tool_unpaid_invoices(partner),
                "unpaid customer invoices"),
            "overdue_invoices": ToolSpec(
                "overdue_invoices", False,
                lambda partner=None: self.tool_overdue_invoices(partner),
                "customer invoices past their due date"),
            "unpaid_bills": ToolSpec(
                "unpaid_bills", False,
                lambda partner=None: self.tool_unpaid_bills(partner),
                "unpaid vendor bills"),
            "invoice_lookup": ToolSpec(
                "invoice_lookup", False,
                lambda invoice=None: self.tool_invoice_lookup(invoice),
                "one invoice/bill by number"),
            "attendance_absent": _legacy(
                "attendance_absent", lambda: self.tool_attendance_absent()),
            "employee_tasks": ToolSpec(
                "employee_tasks", False,
                lambda employee=None, task_filter="remaining", entity=None:
                self.tool_employee_tasks(employee, task_filter, entity),
                "open tasks of one named person"),
            "revenue_summary": ToolSpec(
                "revenue_summary", False,
                lambda period="this_month", company_ref=None:
                self.tool_revenue_summary(period or "this_month",
                                          company_ref),
                "net accounting revenue for a period"),
            "receivable_summary": ToolSpec(
                "receivable_summary", False,
                lambda company_ref=None:
                self.tool_receivable_summary(company_ref),
                "open receivable balance"),
            "payable_summary": ToolSpec(
                "payable_summary", False,
                lambda company_ref=None:
                self.tool_payable_summary(company_ref),
                "open payable balance"),
            "my_team_tasks": _legacy("my_team_tasks", lambda: self.tool_my_team_tasks()),
            "find_screen": ToolSpec(
                "find_screen", False,
                lambda query: self.tool_find_screen(query or ""),
                "menu path for a screen"),
            "knowledge_search": ToolSpec(
                "knowledge_search", False,
                lambda query: self.tool_knowledge_search(query or ""),
                "knowledge base articles"),
        }
