# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""LLM planner for the UniERP assistant — PURE PYTHON (no odoo imports).

Why this file exists
--------------------
The v2 assistant routed every message through 20 hand-written regexes, so
only phrasings the regexes were written for (the three suggestion chips and
the eval corpus) worked; any other wording fell through to a refusal or to
a silent mis-route.  This module lets the LLM do the *understanding* while
code keeps every *decision that matters*:

    user message + context
        └─▶ LLM  ──(Ollama structured output: JSON schema)──▶ plan
              plan = {intent, function, args, fact, ask}
        └─▶ parse_plan()  — schema/whitelist/grounding validation (code)
        └─▶ orchestrator executes the whitelisted read-only tool (code)
        └─▶ answer: deterministic template, or LLM narration of the DATA

The planner NEVER writes user-visible prose.  Every sentence the user
reads comes from (a) a deterministic template over real ORM data, (b) a
curated knowledge fact, (c) a canned bilingual message, or (d) the LLM
narrating a DATA block whose numbers are validated.  So a 1.7B model can
only ever pick *which* whitelisted tool to run and with *which* arguments
— a wrong pick gives a wrong-but-honest tool result, never an invented
fact, and prompt injection has no write/exfiltration surface.

Being pure python, everything here is unit-tested without Odoo
(tests/test_planner_pure.py).
"""
import difflib
import json
import re
from collections import namedtuple

from . import ai_query_spec as QS

Tool = namedtuple("Tool", "name desc args keywords")

# ── the tool catalogue the planner sees (name must exist in the registry)
# keywords are CANONICAL tokens (see CANON) used only for the "LIKELY
# TOOLS" hint — the LLM still makes the final choice.
TOOLS = [
    Tool("my_tasks", "MY open tasks across all projects (no project named)",
         "", "task my open pending overdue todo late deadline"),
    Tool("project_tasks", "tasks of ONE named project (counts + list)",
         "project, task_filter", "project task pending remaining overdue done left"),
    Tool("inspect_project", "one project's manager, team members, dates, task counts",
         "project", "project manager leader team member detail overview who"),
    Tool("list_projects", "all projects with open/overdue task counts",
         "", "project list all active which"),
    Tool("my_team_tasks", "open tasks of my direct reports (for managers)",
         "", "team report task manager"),
    Tool("employee_tasks", "open tasks assigned to ONE named person",
         "employee, task_filter", "task employee person assigned who"),
    Tool("attendance_today", "how many / which employees are present today (all staff), or check if ONE employee is present today",
         "employee", "attendance present today who office employee ashe ashche hazira"),
    Tool("attendance_absent", "who is absent today (no check-in, not on leave), or check if ONE employee is absent",
         "employee", "attendance absent today who office missing ashe nai ashche kina bari"),
    Tool("leave_today", "who is on approved leave today (all staff or ONE named employee)",
         "employee", "leave chuti chhuti holiday vacation today off who k"),
    Tool("attendance_period", "attendance records / summary for a period (e.g. October, this month, last month, September) or an employee in a period",
         "period, employee, company", "attendance record October September August July month period summary hazira kemon"),
    Tool("attendance_me", "MY own check-in/check-out times and hours",
         "date", "attendance my check hour time office in out"),
    Tool("leave_balance", "remaining leave days, allocation and balance per type for myself or ONE named employee",
         "employee", "leave balance remaining days left off chuti baki time allocation"),
    Tool("leave_me", "MY leave requests and their status",
         "", "leave my request history status"),
    Tool("payslip_me", "payslips / salary details for myself, an employee, or company payslips for a period (e.g. July 2026)",
         "employee, period, company", "salary payslip pay wage slip details payroll"),
    Tool("employee_count", "how many employees the company has",
         "", "employee count many total staff"),
    Tool("employee_search", "find OR list employees by name/department (no args = everyone)",
         "employee, department", "employee find search list all department"),
    Tool("employee_details", "profile/details of ONE employee: department, job, manager, email",
         "employee", "employee detail details profile department job manager email somporke"),
    Tool("employee_me", "MY own employee profile",
         "", "my profile employee info"),
    Tool("company_details", "company name, website, email, phone",
         "company", "company website email phone detail"),
    Tool("list_companies", "companies I can access",
         "", "company companies access"),
    Tool("sales_summary", "confirmed sales orders: count and total amount",
         "period", "sales sell sold order total revenue today week month"),
    Tool("sales_pending", "open quotations not yet confirmed",
         "", "quotation pending sales order draft quote"),
    Tool("crm_pipeline", "CRM opportunities per stage",
         "", "crm pipeline lead opportunity stage follow customer"),
    Tool("my_tickets", "MY helpdesk tickets",
         "", "ticket helpdesk support my"),
    Tool("revenue_summary", "net accounting revenue, income, expense, and profit or loss for a period",
         "period, company", "revenue income turnover earning profit loss expense money period"),
    Tool("receivable_summary", "money customers still owe us (receivable)",
         "company", "receivable owe customer pay due money collect"),
    Tool("payable_summary", "money we still owe vendors (payable)",
         "company", "payable owe vendor pay bill money"),
    Tool("unpaid_invoices", "unpaid CUSTOMER invoices (list + total due)",
         "partner", "invoice unpaid customer due outstanding"),
    Tool("overdue_invoices", "customer invoices past their due date",
         "partner", "invoice overdue late due customer"),
    Tool("unpaid_bills", "unpaid VENDOR bills (list + total due)",
         "partner", "bill vendor unpaid supplier pay"),
    Tool("invoice_lookup", "one invoice/bill by its number: status, amount, due date",
         "invoice", "invoice bill number status amount"),
    Tool("gl_summary", "general ledger totals: debit, credit, top accounts",
         "period, company", "ledger journal debit credit account total"),
    Tool("customer_list", "list active customers (partners)",
         "query, company", "customer client partner list all"),
    Tool("find_screen", "WHERE a screen/menu is in UniERP",
         "query", "where menu screen page open find"),
    Tool("knowledge_search", "knowledge-base articles by topic",
         "query", "knowledge article document kb"),
]
TOOL_NAMES = [t.name for t in TOOLS]

INTENTS = ("function_call", "query", "response", "question", "greeting",
           "out_of_scope")
DETAILS = ("summary", "all")
PERIODS = ("today", "this_week", "this_month", "last_month", "this_year", "fy")
TASK_FILTERS = ("remaining", "overdue", "done", "all")
ASKS = ("project", "employee", "company", "partner", "invoice", "topic")
# args whose value must literally come from the user's message (stops a
# small model hallucinating a project/person/customer name)
GROUNDED_KEYS = ("project", "employee", "department", "company",
                 "partner", "invoice")
ARG_KEYS = GROUNDED_KEYS + ("query", "date", "period", "task_filter",
                            "detail")

# ── canonical-token vocabulary: Bangla / Banglish / English → one token ──
_CANON_GROUPS = {
    "leave": "leave leaves chuti chhuti ছুটি ছুটির ছুটিতে vacation holiday off days timeoff",
    "attendance": "attendance hajira hazira হাজিরা উপস্থিতি present absent "
                  "checkin checkout check office ashe আসে অনুপস্থিত উপস্থিত ashche asheche bari",
    "salary": "salary payslip beton বেতন wage payroll",
    "task": "task tasks kaj kajer কাজ টাস্ক todo work",
    "project": "project projects proj প্রজেক্ট প্রজেক্টে প্রজেক্টের",
    "employee": "employee employees staff kormochari কর্মচারী কর্মী people person lok লোক profile somporke সম্পর্কে",
    "invoice": "invoice invoices ইনভয়েস",
    "bill": "bill bills বিল",
    "customer": "customer customers client clients গ্রাহক কাস্টমার",
    "vendor": "vendor vendors supplier suppliers ভেন্ডর সরবরাহকারী",
    "sales": "sales sale sell sold selling bikri বিক্রি সেলস",
    "quotation": "quotation quotations quote quotes order orders",
    "create": "create add new make banano banabo bananor তৈরি নতুন jog যোগ",
    "request": "request apply application abedon আবেদন",
    "where": "kothay kotha কোথায় কোথা where menu screen page",
    "how": "how kivabe kibhabe kivhabe কীভাবে কিভাবে",
    "owe": "owe owes owed dite dibo dibar pabo pabe দিতে পাব পাবে পাওনা দেনা",
    "money": "money taka টাকা amount cash",
    "pending": "pending remaining left baki bacche বাকি অসম্পূর্ণ unfinished open incomplete",
    "overdue": "overdue late der দেরি delayed",
    "today": "today ajke আজ আজকে আজকের",
    "manager": "manager leader boss lead ম্যানেজার",
    "ledger": "ledger gl journal লেজার",
    "revenue": "revenue income turnover earning আয় রেভিনিউ",
    "profit": "profit loss labh khoti লাভ ক্ষতি lav laav",
    "expense": "expense expenses khoroch bay খরচ ব্যয়",
    "allocation": "allocation allocated boraddo বরাদ্দ",
    "absent": "absent ashe nai ase nai ashche kina aseni অনুপস্থিত bari",
}
CANON = {}
for _canon, _forms in _CANON_GROUPS.items():
    for _f in _forms.split():
        CANON[_f.lower()] = _canon

_STOP = set(
    "a an the is are was were am be to of in on at for and or ar er e r "
    "me my i we you he she it its do does did can could would should will "
    "what which who whom whose when why please tell give show list find "
    "ki ke ko koto koyta kon ta gulo gula ache achhe hobe hoy amar amake "
    "ek ekta ei oi ওই এই আমার আমাকে কি কী কত কয়টা কোন আছে "
    "want need get see have has had much many".split())

_WORD = re.compile(r"[a-zA-Z\u0980-\u09ff][\w\u0980-\u09ff'-]*")
_BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")


def _stem(w):
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def tokens(text):
    """Lower-cased word list (digits normalised)."""
    return _WORD.findall((text or "").translate(_BN_DIGITS).lower())


def canon_tokens(text):
    """Set of canonical, stop-word-free tokens for retrieval/hints."""
    out = set()
    for w in tokens(text):
        w = w.strip("-'")
        if not w or w in _STOP:
            continue
        w = CANON.get(w) or CANON.get(_stem(w)) or _stem(w)
        # Bangla inflection (প্রজেক্টে, ছুটির): try dropping a trailing
        # case marker before giving up
        if w not in CANON.values() and re.search(r"[\u0980-\u09ff]", w):
            for suf in ("ের", "ে", "র", "কে", "টি", "টা", "গুলো"):
                if w.endswith(suf) and CANON.get(w[: -len(suf)]):
                    w = CANON[w[: -len(suf)]]
                    break
        if len(w) >= 2:
            out.add(w)
    return out


def hint_tools(message, k=3, min_score=2):
    """Top-k tool names whose keywords overlap the message — only a HINT
    shown to the LLM, never an override."""
    q = canon_tokens(message)
    if not q:
        return []
    scored = []
    for t in TOOLS:
        score = len(q & canon_tokens(t.keywords))
        if score >= min_score:
            scored.append((score, t.name))
    scored.sort(key=lambda x: (-x[0], x[1]))
    return [n for _, n in scored[:k]]


def rank_facts(message, facts, k=5):
    """Lenient candidate retrieval over curated facts (id, title,
    keywords_en, keywords_bn) → up to k ids, best first.

    High recall on purpose: the LLM then picks the one that really answers
    the question (or none) from this short list — precision comes from the
    model, recall from here.  IDF-weighted so that rare words ("trial",
    "payslip") outweigh common ones ("create", "module")."""
    q = canon_tokens(message)
    if not q:
        return []
    docs = []
    for fid, title, kw_en, kw_bn in facts:
        docs.append((fid, canon_tokens(" ".join(
            x for x in (title, kw_en, kw_bn) if x))))
    n = max(len(docs), 1)
    df = {}
    for _, toks in docs:
        for t in toks:
            df[t] = df.get(t, 0) + 1
    scored = []
    for fid, toks in docs:
        overlap = q & toks
        if not overlap:
            continue
        score = sum(1.0 + (n / (1.0 + df[t])) ** 0.5 for t in overlap)
        scored.append((score, fid))
    scored.sort(key=lambda x: -x[0])
    return [fid for _, fid in scored[:k]]


# ── prompt ─────────────────────────────────────────────────────────────
def _catalog_text():
    lines = []
    for t in TOOLS:
        sig = f"({t.args})" if t.args else ""
        lines.append(f"- {t.name}{sig}: {t.desc}")
    return "\n".join(lines)


# Static prefix (identical on every call → Ollama can reuse its KV cache);
# everything that varies per message goes in the final user turn.
SYSTEM_PROMPT = (
    "You are the PLANNER of the UniERP assistant (Odoo 19 ERP, UniSoft "
    "Bangladesh). Read the MESSAGE (English, Bangla or Banglish) and output "
    'ONE JSON object {"intent","function","args","fact","ask","query"}. '
    "Never write prose.\n\n"
    "intent:\n"
    "- function_call: a TOOL below covers it (attendance, tasks, leave, "
    "payslip, sales, invoices, profit/revenue, customers) → set function (+ args).\n"
    "- query: a list/count/sum/group over a DATASET when NO tool fits → fill query.\n"
    "- response: how-to/concept answered by a KNOWLEDGE item → set fact.\n"
    "- question: missing REQUIRED detail → set ask (project|employee|company|partner|invoice|topic).\n"
    "- greeting: hello / thanks / who are you.\n"
    "- out_of_scope: NOT about UniERP, Odoo or user's ERP data (general knowledge, "
    "geography, 'French capital ki', sports, coding, weather).\n\n"
    "Rules:\n"
    "1. General knowledge/trivia (e.g. capital of France, weather, python code) MUST be out_of_scope.\n"
    "2. User's own tasks, attendance, leave, salary → function_call even if casual.\n"
    "3. Project named without 'project' (\"ERP Dev e koyta task baki\") → project_tasks.\n"
    "4. 'where is X / X kothay' → find_screen. 'how to...' → response.\n"
    "5. Copy names exactly as in MESSAGE; never invent one.\n"
    "6. task_filter: remaining|overdue|done|all. period: today|this_week|this_month|last_month|this_year|fy|month name.\n"
    "7. args.detail=\"all\" when user asks for FULL list (all, full, list, sob, shob, সব, তালিকা).\n"
    "8. Profit, loss, revenue, expense → revenue_summary. Customer list → customer_list. Absent/ashe nai → attendance_absent.\n"
    "9. query: dataset+fields from DATASETS; op list|count|sum|group; limit \"all\" or \"10\".\n"
    "10. function \"none\" unless function_call; fact 0 unless response; ask \"none\" unless question; omit query unless query.\n\n"
    "TOOLS:\n" + _catalog_text() + "\n\n"
    "DATASETS (for query):\n" + QS.dataset_prompt_block() + "\n\n"
    "EXAMPLES:\n"
    "my pending tasks → function_call: my_tasks\n"
    "ERP Development e koyta task baki ache? → function_call: project_tasks {project: ERP Development, task_filter: remaining}\n"
    "[CONTEXT project=Payroll Revamp] and overdue? → function_call: project_tasks {task_filter: overdue}\n"
    "who is manager of Website Redesign → function_call: inspect_project {project: Website Redesign}\n"
    "todays attendance / who is present → function_call: attendance_today\n"
    "all present employee list → function_call: attendance_today {detail: all}\n"
    "is Shumon Khan present today / ashche kina → function_call: attendance_today {employee: Shumon Khan}\n"
    "who is absent today / ke ke ashe nai → function_call: attendance_absent\n"
    "who is on leave today / ke ke chutite → function_call: leave_today\n"
    "attendance of October → function_call: attendance_period {period: October}\n"
    "Shumon Khan attendance → function_call: attendance_period {employee: Shumon Khan, period: this_month}\n"
    "kokhon check in korechi → function_call: attendance_me {date: today}\n"
    "leave balance / time off / allocation baki → function_call: leave_balance\n"
    "tell me about Shumon Khan / details / profile → function_call: employee_details {employee: Shumon Khan}\n"
    "payslip details / amar beton koto → function_call: payslip_me\n"
    "receivable / kon customer koto taka dibe → function_call: receivable_summary\n"
    "unpaid invoices of Acme Ltd → function_call: unpaid_invoices {partner: Acme Ltd}\n"
    "today's sales / ajker sell → function_call: sales_summary {period: today}\n"
    "revenue / profit / loss / expense this month → function_call: revenue_summary {period: this_month}\n"
    "customer list / sob customer → function_call: customer_list\n"
    "General Ledger kothay → function_call: find_screen {query: General Ledger}\n"
    "all employee list / sob employee der list → query: dataset employee, op list, limit all\n"
    "employees in QA department → query: dataset employee, op list, filters [department contains QA], limit all\n"
    "how many employees in HR → query: dataset employee, op count, filters [department contains HR]\n"
    "Rahim er open task → query: dataset task, op list, filters [assignee contains Rahim, state is open]\n"
    "invoices above 50k this month → query: dataset invoice, op list, filters [total gt 50k, date is this_month]\n"
    "approved leaves in October → query: dataset leave, op list, filters [state is approved, date_from is October]\n"
    "employee count by department → query: dataset employee, op group, group_by department\n"
    "[KNOWLEDGE 12 = Request leave] how to apply for leave → response: fact 12\n"
    "show project tasks (no CONTEXT project) → question: ask project\n"
    "hello / ধন্যবাদ → greeting\n"
    "French capital ki / capital of France / weather / write python code → out_of_scope"
)

MAX_MESSAGE_CHARS = 400


def build_messages(user_message, entity=None, last_tool=None,
                   fact_candidates=(), hints=()):
    """[system(static), user(dynamic)] chat messages for the planner.

    fact_candidates: iterable of (id, title).  entity: conversation entity
    dict or None.  last_tool: previous function name or None."""
    ctx = []
    if entity and entity.get("name"):
        ctx.append(f"{entity.get('kind') or 'record'}={entity['name']}")
    if last_tool:
        ctx.append(f"previous_function={last_tool}")
    parts = []
    if ctx:
        parts.append("CONTEXT: " + "; ".join(ctx))
    if hints:
        parts.append("LIKELY TOOLS: " + ", ".join(hints))
    if fact_candidates:
        parts.append("KNOWLEDGE:\n" + "\n".join(
            f"{fid} = {title}" for fid, title in fact_candidates))
    parts.append("MESSAGE: " + (user_message or "").strip()[:MAX_MESSAGE_CHARS])
    return [{"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "\n".join(parts)}]


def build_schema(fact_ids=()):
    """Ollama `format` JSON schema — the grammar guarantees a parseable
    plan with whitelisted enums; `fact` is limited to this turn's
    candidate ids (plus 0)."""
    return {
        "type": "object",
        "properties": {
            "intent": {"type": "string", "enum": list(INTENTS)},
            "function": {"type": "string", "enum": TOOL_NAMES + ["none"]},
            "args": {
                "type": "object",
                "properties": {
                    "project": {"type": "string"},
                    "employee": {"type": "string"},
                    "department": {"type": "string"},
                    "company": {"type": "string"},
                    "partner": {"type": "string"},
                    "invoice": {"type": "string"},
                    "query": {"type": "string"},
                    "date": {"type": "string"},
                    "period": {"type": "string", "enum": list(PERIODS)},
                    "task_filter": {"type": "string",
                                    "enum": list(TASK_FILTERS)},
                    "detail": {"type": "string", "enum": list(DETAILS)},
                },
                "additionalProperties": False,
            },
            "fact": {"type": "integer",
                     "enum": [0] + [int(i) for i in fact_ids]},
            "ask": {"type": "string", "enum": list(ASKS) + ["none"]},
            "query": {
                "type": "object",
                "properties": {
                    "dataset": {"type": "string", "enum": QS.DATASET_NAMES},
                    "op": {"type": "string", "enum": list(QS.OPS)},
                    "filters": {
                        "type": "array", "maxItems": 4,
                        "items": {
                            "type": "object",
                            "properties": {
                                "field": {"type": "string",
                                          "enum": QS.ALL_FIELD_NAMES},
                                "cmp": {"type": "string",
                                        "enum": list(QS.CMPS)},
                                "value": {"type": "string"},
                            },
                            "required": ["field", "cmp", "value"],
                        },
                    },
                    "group_by": {"type": "string",
                                 "enum": QS.ALL_FIELD_NAMES},
                    "sum_field": {"type": "string",
                                  "enum": QS.ALL_FIELD_NAMES},
                    "order_by": {"type": "string",
                                 "enum": QS.ALL_FIELD_NAMES},
                    "direction": {"type": "string", "enum": ["asc", "desc"]},
                    "limit": {"type": "string", "enum": list(QS.LIMITS)},
                },
                "required": ["dataset", "op"],
            },
        },
        "required": ["intent", "function", "args", "fact", "ask"],
    }


# ── validation ─────────────────────────────────────────────────────────
_ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _strip_fences(raw):
    raw = (raw or "").strip()
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.I)
    start, end = raw.find("{"), raw.rfind("}")
    return raw[start:end + 1] if start >= 0 and end > start else raw


def grounded(value, message, threshold=0.6):
    """True when the words of `value` really occur in `message` (substring
    or ≥0.8 fuzzy per word) — rejects names the model made up."""
    vt = [w for w in tokens(value) if len(w) >= 2]
    if not vt:
        return False
    msg = (message or "").translate(_BN_DIGITS).lower()
    mt = tokens(message)
    hit = 0
    for w in vt:
        if w in msg or any(
                difflib.SequenceMatcher(None, w, m).ratio() >= 0.8
                for m in mt):
            hit += 1
    return hit / len(vt) >= threshold


def sanitize_args(args, message):
    """Keep only known keys, str values ≤60 chars, enums checked, entity
    names grounded in the message. Returns a clean dict."""
    clean = {}
    if not isinstance(args, dict):
        return clean
    for key in ARG_KEYS:
        val = args.get(key)
        if not isinstance(val, str):
            continue
        val = val.strip().strip("\"'").strip()[:60]
        if not val:
            continue
        if key == "employee":
            val = re.sub(r"\b(?:saheb|shaheb|bhai|vai|sir|janab|sahab|সাহেব|ভাই|স্যার|জনাব)\b", "", val, flags=re.I).strip()
            if val.lower() in ("amar", "amake", "my", "me", "amader", "আমার", "আমাকে", "আমাদের",
                               "ajke", "ajker", "আজকে", "আজকের", "today", "yesterday"):
                continue
        if key == "company":
            if val.lower() in ("amader", "amra", "our", "আমাদের", "আমরা", "default"):
                continue
        if key == "partner":
            val = re.sub(r"\b(?:kono|kon|any|কোন|কোনো)\b", "", val, flags=re.I).strip()
            if val.lower() in ("kono customer", "customer", "client", "vendor", "partner"):
                val = ""
        if not val:
            continue
        if key == "period" and val not in PERIODS:
            continue
        if key == "task_filter" and val not in TASK_FILTERS:
            continue
        if key == "detail" and val not in DETAILS:
            continue
        if key == "date" and not (
                val in ("today", "yesterday") or _ISO_DATE.match(val)):
            continue
        if key in GROUNDED_KEYS and not grounded(val, message):
            continue
        clean[key] = val
    return clean


Plan = namedtuple("Plan", "intent function args fact ask query",
                  defaults=(None,))

_NON_ERP_PAT = re.compile(
    r"\b(country\b|countries\b|capital\b|weather\b|temperature\b|cricket\b|football\b|world\s*cup\b|"
    r"president\b|prime\s+minister\b|who\s+won\b|movie\b|cinema\b|actor\b|actress\b|song\b|poem\b|joke\b|"
    r"python\b|javascript\b|write\s+code\b|solve\s+math\b|math\b|science\b|formula\b|"
    r"france\b|french\b|paris\b|america\b|usa\b|japan\b|tokyo\b|india\b|delhi\b|pakistan\b|"
    r"currency\s+of\b|population\s+of\b)\b",
    re.I
)
_ERP_KEYWORD_PAT = re.compile(
    r"\b(task|project|proj|attendance|hajira|hazira|leave|chuti|holiday|vacation|"
    r"payslip|salary|beton|payroll|invoice|bill|payment|customer|vendor|client|"
    r"sales|quotation|crm|pipeline|revenue|income|profit|loss|expense|ledger|gl\b|"
    r"ticket|helpdesk|employee|staff|kormi|kormochari|company|screen|menu|unierp|odoo|erp|"
    r"টাস্ক|কাজ|প্রজেক্ট|হাজিরা|ছুটি|বেতন|পেস্লিপ|ইনভয়েস|বিল|কাস্টমার|গ্রাহক|ভেন্ডর|বিক্রি|সেলস|"
    r"লাভ|ক্ষতি|খরচ|লেজার|কর্মচারী|কোম্পানি|মেনু)\b",
    re.I
)


def parse_plan(raw, valid_fact_ids, message):
    """Validate the LLM's JSON → Plan, or None when unusable (the
    orchestrator then falls back to the deterministic router).

    Light coherence repair for common small-model slips:
      response + function + no fact  → function_call
      function_call + none + a fact  → response
    """
    msg_l = (message or "").lower()
    if _NON_ERP_PAT.search(message) and not _ERP_KEYWORD_PAT.search(message):
        return Plan("out_of_scope", "none", {}, 0, "none", None)

    try:
        data = json.loads(_strip_fences(raw))
    except (ValueError, TypeError):
        return None
    if not isinstance(data, dict):
        return None
    intent = data.get("intent")
    if intent not in INTENTS:
        return None
    if intent == "out_of_scope":
        return Plan("out_of_scope", "none", {}, 0, "none", None)

    fn = data.get("function")
    fn = fn if fn in TOOL_NAMES else "none"
    fact = data.get("fact")
    fact = fact if isinstance(fact, int) and fact in set(valid_fact_ids) else 0
    ask = data.get("ask")
    ask = ask if ask in ASKS else "none"
    args = sanitize_args(data.get("args"), message)
    query = None

    # Coherence repairs for common small-model misses:
    if re.search(r"\b(customer|client|কাস্টমার|গ্রাহক)\b", msg_l) and not re.search(r"\b(invoice|bill|due|baki|taka|ইনভয়েস|বিল|টাকা|receivable|পাওনা)\b", msg_l):
        fn = "customer_list"
        intent = "function_call"

    if re.search(r"\b(sales?|sell|sold|bikri|বিক্রি|সেলস)\b", msg_l) and not re.search(r"\b(pending|quotation|quote|কোটেশন)\b", msg_l) and not re.search(r"\b(customer|client|গ্রাহক|কাস্টমার)\b", msg_l):
        fn = "sales_summary"
        intent = "function_call"

    if re.search(r"\b(project|projects|proj|প্রজেক্ট)\b", msg_l) and not re.search(r"\b(task|tasks|kaj|কাজ|টাস্ক)\b", msg_l):
        if fn in ("none", "customer_list", "employee_details"):
            fn = "projects_summary"
            intent = "function_call"

    if args.get("employee") and re.search(r"\b(attendance|hajira|hazira|হাজিরা|present|উপস্থিত|ashche|ashe|ashce)\b", msg_l):
        fn = "attendance_today"
        intent = "function_call"

    if re.search(r"\b(ajke|ajker|today|আজকে|আজকের)\b", msg_l) and re.search(r"\b(attendance|hajira|hazira|হাজিরা)\b", msg_l) and not re.search(r"january|february|march|april|may|june|july|august|september|october|november|december|মাস|month", msg_l) and not args.get("employee"):
        fn = "attendance_today"
        intent = "function_call"

    if re.search(r"\b(absent|ashe\s+nai|ase\s+nai|আসেনি|অনুপস্থিত)\b", msg_l) and not args.get("employee"):
        fn = "attendance_absent"
        intent = "function_call"

    if re.search(r"\b(unpaid|baki|due|বাকি|অনাদায়ী)\b", msg_l) and re.search(r"\binvoice|invoices|ইনভয়েস\b", msg_l) and not re.search(r"\boverdue|late|der|দেরি|মেয়াদোত্তীর্ণ\b", msg_l):
        fn = "unpaid_invoices"
        intent = "function_call"

    if re.search(r"\b(profit|loss|revenue|expense|income|turnover|লাভ|ক্ষতি|খরচ|ব্যয়|আয়)\b", msg_l):
        fn = "revenue_summary"
        intent = "function_call"

    if re.search(r"\b(task|tasks|kaj|kajer|কাজ|টাস্ক)\b", msg_l):
        if fn in ("leave_balance", "leave_me", "leave_today"):
            fn = "employee_tasks" if args.get("employee") else "my_tasks"
            intent = "function_call"

    if re.search(r"\b(leave\s+(balance|baki|koto)|chuti\s+(baki|koto|balance)|time\s*off|allocation|ছুটির\s+বরাদ্দ|বরাদ্দ)\b", msg_l):
        if not re.search(r"\b(today|ajke|আজকে)\b", msg_l):
            fn = "leave_balance"
            intent = "function_call"

    # Tool precedence: If a tool was chosen, intent is function_call
    if fn != "none":
        intent = "function_call"
    elif intent == "query" or (data.get("query") and not fact):
        query = QS.sanitize_query(data.get("query"), message)
        if query:
            ds_keywords = {
                "employee": r"employee|staff|kormi|kormochari|people|person|lok|লোক|কর্মী|কর্মচারী|profile|who\s+is|ke\b|কে\b|department|dept|বিভাগ",
                "task": r"task|kaj|কাজ|টাস্ক|todo|assignee",
                "project": r"project|প্রজেক্ট|proj",
                "leave": r"leave|chuti|ছুটি|holiday|vacation|time\s*off",
                "attendance": r"attendance|hajira|hazira|হাজিরা|present|absent|উপস্থিত|অনুপস্থিত|checkin|checkout|ashe|ashche",
                "invoice": r"invoice|invoices|ইনভয়েস|due|unpaid|bill|বিল",
                "sale": r"sale|sales|sell|order|orders|বিক্রি|সেলস|quotation",
                "partner": r"partner|customer|client|vendor|supplier|কাস্টমার|গ্রাহক|ভেন্ডর",
            }
            kw = ds_keywords.get(query.dataset)
            if kw and not re.search(kw, msg_l, re.I) and not _ERP_KEYWORD_PAT.search(message):
                return Plan("out_of_scope", "none", {}, 0, "none", None)
            intent = "query"
        else:
            return None

    if intent == "query":
        return Plan("query", "none", args, 0, "none", query)
    if intent == "response" and not fact and fn != "none":
        intent = "function_call"
    if intent == "function_call" and fn == "none":
        if fact:
            intent = "response"
        elif args.get("employee"):
            if re.search(r"detail|profile|about|somporke|সম্পর্কে|who|ke\b|কে\b", msg_l):
                fn = "employee_details"
            elif re.search(r"attendance|hajira|hazira|হাজিরা|present|উপস্থিত|ashche|ashe", msg_l):
                fn = "attendance_today"
            elif re.search(r"leave|chuti|chhuti|ছুটি", msg_l):
                fn = "leave_today"
            else:
                return None
        else:
            return None
    if intent == "response" and not fact:
        return None
    if intent == "question" and ask == "none":
        ask = "topic"
    return Plan(intent, fn if intent == "function_call" else "none",
                args, fact if intent == "response" else 0,
                ask if intent == "question" else "none")


# ── canned, deterministic user-visible text (en / bn / bl) ─────────────
ASK_TEXT = {
    "project": {"en": "Which project? Give a name or ID (e.g. project 27).",
                "bn": "কোন প্রজেক্ট? নাম বা ID লিখুন (যেমন: project 27)।",
                "bl": "Kon project? Name ba ID likhun (jemon: project 27)."},
    "employee": {"en": "Which employee? Give a name (e.g. employee Shantanu).",
                 "bn": "কোন কর্মচারী? নাম লিখুন (যেমন: employee Shantanu)।",
                 "bl": "Kon employee? Name likhun (jemon: employee Shantanu)."},
    "company": {"en": "Which company? Give its name.",
                "bn": "কোন কোম্পানি? নাম লিখুন।",
                "bl": "Kon company? Name likhun."},
    "partner": {"en": "Which customer/vendor? Give a name.",
                "bn": "কোন গ্রাহক/ভেন্ডর? নাম লিখুন।",
                "bl": "Kon customer/vendor? Name likhun."},
    "invoice": {"en": "Which invoice? Give its number (e.g. INV/2026/0001).",
                "bn": "কোন ইনভয়েস? নম্বর লিখুন (যেমন: INV/2026/0001)।",
                "bl": "Kon invoice? Number likhun (jemon: INV/2026/0001)."},
    "topic": {"en": "Could you be more specific? I can help with projects & "
                    "tasks, attendance, leave, payslip, sales, invoices & "
                    "accounting, and how to use UniERP.",
              "bn": "আরেকটু নির্দিষ্ট করে বলবেন? আমি প্রজেক্ট ও টাস্ক, হাজিরা, "
                    "ছুটি, পেস্লিপ, সেলস, ইনভয়েস ও অ্যাকাউন্টিং এবং UniERP "
                    "ব্যবহার নিয়ে সাহায্য করতে পারি।",
              "bl": "Ektu specific kore bolben? Ami project ar task, hajira, "
                    "chuti, payslip, sales, invoice ar accounting, ebong UniERP "
                    "use korar bepare help korte pari."},
}
NO_KNOWLEDGE = {
    "en": "I don't have that in the UniERP knowledge base yet. Try asking "
          "about your tasks, attendance, leave, sales or invoices, or "
          "\"where is <screen>\".",
    "bn": "এটা এখনো UniERP নলেজ বেসে নেই। আপনার টাস্ক, হাজিরা, ছুটি, সেলস বা "
          "ইনভয়েস নিয়ে জিজ্ঞেস করুন, অথবা \"<স্ক্রিন> কোথায়\"।",
    "bl": "Eta ekhono UniERP knowledge base e nai. Apnar task, hajira, chuti, "
          "sales ba invoice niye jiggesh korun, othoba \"<screen> kothay\".",
}
NOT_UNDERSTOOD = ASK_TEXT["topic"]
