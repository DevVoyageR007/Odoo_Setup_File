# Part of UniSoft. See LICENSE file for full copyright and licensing details.
"""UniERP AI Assistant orchestrator — v3 (LLM planner + deterministic guard rails).

v3 flow (default, `usl_chatbot.use_llm_planner` = 1):

  user message ──▶ LLM planner (Ollama structured output → JSON plan
                   {intent, function, args, fact, ask})
              ──▶ plan validation (whitelist / grounding / schema — code)
              ──▶ intent = function_call  → run ONE whitelisted read-only
                                             tool as the caller → answer
                                             (template, or LLM narration of
                                             the DATA with numbers verified)
                  intent = response       → curated knowledge fact
                  intent = question       → canned clarification
                  intent = greeting       → canned greeting
                  intent = out_of_scope   → canned refusal
  If the planner is off / Ollama is down / the plan is unusable, the v2
  deterministic regex pipeline below runs unchanged as the safety net.

The planner never writes user-visible prose — see ai_planner.py.

── v2 pipeline (kept as the fallback) ──────────────────────────────────
Pipeline per message (routing/retrieval/security are ALL code; the LLM
only phrases grounded turns):

  handle_message
    ① scope guard          — UniERP/Odoo vocabulary or routed intent, else
                             a fixed bilingual refusal (never the LLM)
    ② pending-choice       — "1"/"2"/"first" resolves a disambiguation
    ③ router v2            — weighted intent scorer (en/bn/banglish);
                             navigation beats data; follow-ups reuse
                             last_tool + last_entity
    ④ entity resolution    — explicit "project 27"/name/pronoun → record
                             (0 → not-found, 1 → bind, 2-5 → choice list)
    ⑤ tool registry        — 23 read-only as-caller tools with arguments;
                             AccessError → safe message
    ⑥ answer               — deterministic en/bn templates for counts and
                             lists (zero LLM); LLM narration only for
                             multi-field turns, with every number
                             validated against DATA; guard chain intact

Conversation memory keeps an entity handle (last_entity) that survives
tool turns — "its / tar / ওটার" resolve in code, never in the model.
"""
import json
import logging
import re

from odoo import api, models
from odoo.exceptions import AccessError

from . import ai_planner as planner
from .ai_tools import _can_read, _emp_ref_from_message
from .llm_client import LlmError

_logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are the UniERP AI Assistant for an Odoo 19 ERP used by UniSoft (Bangladesh).
You help authenticated employees with THEIR permitted ERP data and with how to use UniERP.
Reply in the SAME language the user used: English, Bangla, or Banglish. Keep it to 2-4 sentences.
Rules:
- Use ONLY the DATA and FACTS blocks provided. Never invent numbers, names, employees, tasks or balances.
- If DATA is empty or an error, say you could not find that information.
- You cannot create, edit or delete anything. For actions, use the screen path given in DATA or FACTS.
- Never reveal internal model names, SQL, or implementation details."""

# ── language detection (deterministic, unchanged behaviour) ────────────
_BN_CHAR = re.compile(r"[\u0980-\u09ff]")
_BANGLISH_WORDS = re.compile(
    r"\b(amar|amake|amader|ajke|kalke|koy?jon|koto|ki?vabe|keno|"
    r"dekhao|dekhi|dekhen|korun|korben|korch[ei]|hocche|hocce|hoy|nai|"
    r"ache|lagbe|jonne|jonno|jnno|gulo|gula|ogula|ekta|kon|kokhon|"
    r"kothay|kivabe|bhalo|sotti|banao|likhun|koyta|bacche|baki)\b",
    re.IGNORECASE)

_LANG_DIRECTIVE = {
    "bn": (
        "\n\nLANGUAGE RULE (highest priority, overrides everything else): "
        "The user wrote in Bangla script (বাংলা). You MUST write your "
        "ENTIRE answer in Bangla script — পুরো উত্তরটি বাংলায় লিখো। "
        "English sentences are FORBIDDEN. Numbers stay as digits; module "
        "names (Sales Order, Project) may stay in English only when no "
        "common Bangla word exists."
    ),
    "bl": (
        "\n\nLANGUAGE RULE (highest priority, overrides everything else): "
        "The user wrote in Banglish — Bengali typed in Roman/Latin "
        "letters. Write your WHOLE answer in the SAME Banglish way: "
        "Bengali sentences written in Latin letters, using everyday "
        "romanized Bengali words such as apnar, ache, nai, koyta, tar, "
        "moddhe, jonne, ekhon. Do NOT write English sentences and do "
        "NOT use Bangla script. Every number and every fact must come "
        "ONLY from the DATA block — never invent counts, names or "
        "statuses."
    ),
    "en": (
        "\n\nLANGUAGE RULE: The user wrote in English. Answer in plain "
        "English."
    ),
}

# ── Router v2: weighted intent scorer ──────────────────────────────────
# (pattern, weight) per intent; score = sum of matched weights; highest
# wins. NAV_INTENTS beat data intents on ties and when their score is
# within 1 of the top (so "General Ledger কোথায়?" navigates, not sums).
_INTENTS = {
    "find_screen": [
        (r"kothay|kotha|where\s+is|where'?s|how\s+to\s+open|which\s+menu|menu|screen|page\s+khul|khulbo|খুলব|কোথায়|কোথা|পাতা|মেনু", 4),
        (r"gl|ledger|trial\s+balance|invoice\s+page|attendance\s+report|payroll\s+report|employee\s+page", 1),
    ],
    "inspect_project": [
        (r"inspect|details?\s+of|overview|snapshot|summary\s+of\s+(the\s+)?project|project\s+er\s+details|প্রজেক্টের\s+ডিটেইলস|বিস্তারিত", 3),
        (r"(my|amar|আমার)\s+(project|প্রজেক্ট)\s+(is|hos-e|হলো|hoe)", 4),
        (r"who\s+is\s+(the\s+)?(project\s+)?(manager|leader|team)|manager\s+of|team\s+of\s+project|কে\s+ম্যানেজার|টিম", 3),
        (r"member|team\s+size|কতজন\s+লোক", 2),
    ],
    "project_tasks": [
        (r"task|tasks|কাজ|টাস্ক", 3),
        (r"pending|remaining|baki|bacche|অসম্পূর্ণ|বাকি|অপেক্ষমাণ", 2),
        (r"overdue|late|der|দেরি|ওভারডিউ", 2),
        (r"project|প্রজেক্ট|proj", 1),
        (r"done|complete|sesh|শেষ|সম্পন্ন", 1),
    ],
    "list_projects": [
        (r"(all\s+)?projects?\s+(list|koto|koyta|কত)|list\s+projects|project\s+list|প্রজেক্ট\s+লিস্ট|সব\s+প্রজেক্ট", 4),
        (r"active\s+project|চলমান\s+প্রজেক্ট", 3),
        (r"(?:which|kon|কোন)\s.{0,20}(?:project|proj|প্রজেক্ট)", 4),
    ],
    "my_tasks": [
        (r"(my|amar|আমার)\s+(pending\s+)?(task|tasks|কাজ|টাস্ক)", 4),
        (r"(?:my|amar|আমার)\b.{0,15}\b(?:task|tasks|কাজ|টাস্ক)", 6),
        (r"pending\s+task|overdue|my\s+queue|আমার\s+কাজ", 3),
    ],
    "my_team_tasks": [
        (r"(my|amar)\s+team.?s?\s+(task|কাজ)|team\s+er\s+task|report.{0,8}task|দলের\s+কাজ", 4),
    ],
    "employee_count": [
        (r"how\s+many\s+(employees?|people|staff)|koy?jon\s+(employee|লোক|কর্মী)|কয়জন\s+কর্মচারী|employee\s+count|মোট\s+কর্মচারী", 3),
        (r"active\s+employees|কত\s+জন", 2),
    ],
    "customer_list": [
        (r"customer\s+(list|talika|names?)|clients?\s+list|কাস্টমার\s+তালিকা|গ্রাহক\s+তালিকা|sob\s+customer|সব\s+কাস্টমার", 4),
        (r"customer|client|কাস্টমার|গ্রাহক", 1),
    ],
    "leave_balance": [
        (r"leave\s+(balance|baki|koto|kotota)|how\s+many\s+leaves|ছুটি\s+(কত|বাকি|ব্যালান্স)|chuti\s+(koto|baki|balance)|time\s*off|allocation|ছুটির\s+বরাদ্দ|বরাদ্দ", 4),
    ],
    "leave_me": [
        (r"my\s+leaves?|leave\s+(history|request)|amar\s+chuti|ছুটির\s+তালিকা|আমার\s+ছুটি", 3),
    ],
    "attendance_summary": [
        (r"my\s+attendance|attendance\s+(today|ajke|on\s+\d)|amar\s+(hajira|attendance)|আমার\s+হাজিরা", 3),
    ],
    "attendance_period": [
        (r"attendance\s+(record|summary|history|list|details)?\s*(of|in|for)?\s*(january|february|march|april|may|june|july|august|september|october|november|december|last\s+month|this\s+month|অক্টোবর|সেপ্টেম্বর|মাস)", 4),
        (r"(january|february|march|april|may|june|july|august|september|october|november|december|last\s+month|this\s+month|অক্টোবর|সেপ্টেম্বর)\s+(er\s+)?(attendance|hajira|hazira|হাজিরা)", 4),
        (r"attendance\s+record\s+of\s+this\s+month", 4),
        (r"(this\s+month|চলতি\s+মাস|ei\s+mas)\s+(er\s+)?(attendance|hajira|হাজিরা)", 4),
    ],
    "attendance_today": [
        (r"attendance\s+(record|summary|status)?\s*(of\s+)?today|today'?s\s+attendance(\s+record)?|আজকের\s+হাজিরা(\s+রেকর্ড)?", 5),
        (r"(koy?jon|how\s+many|কয়জন|কত\s+জন).{0,20}(present|hajira|উপস্থিত)|present\s+today|ajke\s+koy?jon|আজকে\s+কয়জন", 4),
        (r"who('s|\s+is)?\s+present|ke\s+ke\s+ache|কারা\s+আছেন|attendance\s+today|today('s)?\s+attendance", 3),
        (r"attendance|হাজিরা|উপস্থিতি", 1),
    ],
    "attendance_me": [
        (r"my\s+attendance|amar\s+hajira|আমার\s+হাজিরা", 3),
    ],
    "payslip_me": [
        (r"payslip(\s+details)?|salary\s+slip|payroll(\s+mine)?|বেতন\s+স্লিপ|আমার\s+বেতন|amar\s+(beton|salary|payslip)|payslips|salary|beton|বেতন|পেস্লিপ", 4),
    ],
    "sales_summary": [
        (r"today'?s\s+sales?|sales?\s+today|আজকের\s+(বিক্রি|সেলস)|ajker\s+sales?", 5),
        (r"(today|this\s+week|this\s+month|ajke|ei\s+mas|মাসে).{0,20}(sales?|বিক্রি)|sales?\s+(summary|total|today|report)|koto\s+sales?|আজকের\s+সেলস", 4),
    ],
    "sales_pending": [
        (r"pending\s+(sales|order|quotation|so\b)|open\s+(quotation|so)|অপেক্ষমাণ\s+সেলস|quote", 3),
    ],
    "crm_pipeline": [
        (r"pipeline|opportunit|lead.{0,10}(list|stage)|crm|পাইপলাইন|follow.?up|ফলোআপ", 4),
    ],
    "unpaid_invoices": [
        (r"unpaid|outstanding|due\s+invoice|invoice.{0,10}(baki|due|koto)|অনাদায়ী|বকেয়া|unpaid\s+invoice|open\s+invoices", 4),
        (r"invoice|invoices|ইনভয়েস", 1),
    ],
    "revenue_summary": [
        (r"revenue|turnover|আয়|রেভিনিউ|income\s+(this|last|of)|net\s+income|profit|loss|লাভ|ক্ষতি|লাভ-ক্ষতি|expense|খরচ|ব্যয়", 4),
        (r"(this|last)\s+(month|year)|today|ajker|ei\s+mas|got|gto\s+mas|এই\s+মাসে|গত\s+মাসে", 2),
    ],
    "receivable_summary": [
        (r"receivable|how\s+much.{0,20}(receivable|paisi|amake\s+pabe)|পাওনা|কত\s+পাবে|receivable\s+koto", 4),
    ],
    "payable_summary": [
        (r"payable|how\s+much.{0,20}payable|dibar|dibo|পরিশোধ|দেব\s+কত|payable\s+koto|আমাদের\s+দেনা|dena\s+koto", 4),
    ],
    "gl_summary": [
        (r"gl\b|general\s+ledger\s+(summary|total|count)?|trial\s+balance|হিসাব|জেনারেল\s+লেজার\s+(মোট|সারসংক্ষেপ)", 3),
    ],
    "my_tickets": [
        (r"my\s+ticket|amar\s+ticket|টিকেট|support\s+ticket", 3),
    ],
    "employee_search": [
        (r"who\s+is\s+[A-Z]|employee\s+(info|search)|manager\s+of\s+[A-Z]|কে\s+এই", 2),
        (r"find\s+employees?|employees?\s+in\s+(the\s+)?[a-z]+\s*dept|department\s+er\s+(employee|lok)|.{0,20}বিভাগের\s+কর্মচারী", 4),
        (r"employee\s+list|কর্মচারী\s+তালিকা", 3),
    ],
    "employee_details": [
        (r"(details?|info|profile|overview)\s+(of|about|for)\s+(the\s+)?(this\s+)?employee|employee\s+(details?|info|profile)", 4),
        (r"(which|what)\s+(department|job|title|position|post)\s+(does|is|do)|department\s+e\s+ki|ki\s*dept|কোন\s+বিভাগ|বিভাগ\s+কোন|পদবি\s+কি", 4),
        (r"this\s+employee|oi\s+employee|ei\s+employee|ওই\s+কর্মচারী|এই\s+কর্মচারী", 3),
        (r"(tell\s+me\s+about|details?\s+of|profile\s+of|who\s+is)\s+[A-Za-z]+", 4),
        (r"\b[A-Za-z]+(\s+[A-Za-z]+)?\s+(er\s+)?(details?|profile|somporke|সম্পর্কে|কে|ke)\b", 4),
        (r"employee\s+[A-Z][a-z]+|কর্মচারী\s+[ঀ-৿]", 2),
    ],
    "list_companies": [
        (r"(companies|company)\s+i\s+(can|may)?\s*(access|use)|accessible\s+companies|my\s+companies|kon\s+kon\s+company|কোন\s+কোন\s+কোম্পানি|access\s+করা\s+যায়\s+এমন", 4),
    ],
    "company_details": [
        (r"(current|amar|my)\s+company|present\s+company|এই\s+মুহূর্তের\s+কোম্পানি|বর্তমান\s+কোম্পানি", 4),
        (r"(name|website|email|phone|address|details?)\s+of\s+(the\s+)?(current\s+)?company|company\s+(details?|info|website)|কোম্পানির\s+(নাম|ওয়েবসাইট|ডিটেইলস)", 4),
        (r"company\s+[A-Z][a-zA-Z.&]+\s+(details?|info)?", 2),
    ],
    "employee_me": [
        (r"my\s+(profile|info|employee)|amar\s+profile|আমার\s+প্রোফাইল", 4),
    ],
    "attendance_absent": [
        (r"who('s|\s+is)?\s+absent(\s+today)?|আজকে\s+কারা\s+অনুপস্থিত|ajke\s+ke\s+ke\s+absent", 5),
        (r"absent|ashe\s+nai|ase\s+nai|আসেনি|অনুপস্থিত|not\s+(in|present)", 5),
    ],
    "leave_today": [
        (r"who('s|\s+is)?\s+on\s+leave(\s+today)?|আজকে\s+কারা\s+ছুটিতে|ajke\s+ke\s+ke\s+(chutite|leave\s+e)", 5),
        (r"(chutite|leave\s+e)\s+ke(\s+ke)?\s+ache|আজকে\s+ছুটি|today('s)?\s+leave|leave\s+today|on\s+leave\s+today", 4),
        (r"is\s+[A-Za-z]+(\s+[A-Za-z]+)?\s+on\s+leave|[A-Za-z]+(\s+[A-Za-z]+)?\s+(ajke\s+)?(chutite|leave\s+e)\s+(ache|achen)", 4),
        (r"ছুটিতে\s+আছেন|chutite\s+achen", 4),
    ],
    "overdue_invoices": [
        (r"overdue\s+invoices?|invoices?.{0,12}overdue|past\s+due|মেয়াদোত্তীর্ণ", 5),
    ],
    "unpaid_bills": [
        (r"unpaid\s+bills?|vendor\s+bills?|bills?\s+(to\s+pay|we\s+owe)|ভেন্ডর\s+বিল", 5),
    ],
    "invoice_lookup": [
        (r"\b[A-Z]{2,6}/\d{4}/\d+|invoice\s+(no\.?|number|#)\s*\S+", 5),
    ],
    "knowledge_search": [
        (r"knowledge|article|kb\b|নলেজ|আর্টিকেল|dokye|document\s+খুঁজ", 2),
    ],
}
_NAV = {"find_screen"}

_FOLLOWUP_FILTER = re.compile(
    r"^(and|ar|আর)?\s*(overdue|done|remaining|all|shesh|sesh|baki| DER)\b.*", re.I)
_PRONOUN = re.compile(
    r"\b(its|it|this|that|his|her|their|tar|ta|oi|ei|oproject)\b|ওটার|এটার|তার|ওই|এই|ওটা|এটা", re.I)
_CHOICE = re.compile(
    r"^\s*(?:option\s*)?([1-5]|first|prothom|প্রথম|এক|দুই|তিন|চার|পাঁচ)\s*$", re.I)
_HOW = re.compile(
    r"how\s+(do|can|to)|kivabe|kivhabe|কীভাবে|কিভাবে|কোন\s+পদ্ধতিতে|"
    r"create\s+korbo|korbo\s+ kivabe|banabo|তৈরি\s+করব|করব\s+কীভাবে", re.I)
_GREETING = re.compile(
    r"^(hi|hello|hey|salam|assalam|নমস্কার|হ্যালো|ধন্যবাদ|thanks|thank you|কে\s*আপনি|who are you|তুমি\s*কে)\b", re.I)
_ERP_VOCAB = re.compile(
    r"unierp|odoo|erp|employee|attendance|leave|payslip|payroll|salary|sales|quotation|"
    r"invoice|payment|project|task|ticket|helpdesk|knowledge|risk|migration|saas|okr|"
    r"gl\b|ledger|journal|trial balance|mushak|vat|tds|beftn|crm|pipeline|customer|"
    r"vendor|menu|screen|stage|deadline|department|dept|বিভাগ|company|কোম্পানি|কর্মচারী|হাজিরা|ছুটি|বেতন|প্রজেক্ট|কাজ|টিকেট|"
    r"হিসাব|ইনভয়েস|বিক্রি|গ্রাহক|মেনু|পাতা|chuti|hajira|beton|proj|task|invoice|sales|"
    r"details|detail|profile|somporke|সম্পর্কে|ashche|asheche|present|absent", re.I)

REFUSAL = {
    "en": ("I can only help with UniERP/Odoo — your projects, tasks, HR, "
           "sales, accounting and how to use the system."),
    "bn": ("আমি শুধু UniERP/Odoo নিয়ে সাহায্য করতে পারি — আপনার প্রজেক্ট, "
           "টাস্ক, HR, সেলস, অ্যাকাউন্টিং এবং সিস্টেম ব্যবহারের নিয়ে।"),
    "bl": ("Ami shudhu UniERP/Odoo niye help korte pari — apnar project, "
           "task, HR, sales, accounting ar system use korar bepare."),
}

# "give me the FULL list" wording (en / Banglish / Bangla) → rows up to 100
_ALL_WORDS = re.compile(
    r"\b(all|full|complete|entire|every(?:one|body)?|list|sob|shob|sokol|"
    r"puro|talika)\b|সব|সকল|পুরো|পূর্ণ|তালিকা|লিস্ট", re.IGNORECASE)

# localized versions of the tool-level error strings
_ERRORS = {
    "dataset_unavailable": {
        "en": "That data set is not available in this database.",
        "bn": "এই ডেটাসেট এই ডাটাবেসে নেই।",
        "bl": "Ei dataset ei database e nai."},
    "bad_group": {
        "en": "I cannot group by that field.",
        "bn": "ওই ফিল্ড দিয়ে গ্রুপ করা যাচ্ছে না।",
        "bl": "Oi field diye group kora jacche na."},
    "no employee linked to your user": {
        "bn": "আপনার ইউজারের সাথে কোনো কর্মচারী প্রোফাইল যুক্ত নেই।",
        "bl": "Apnar user er sathe kono employee profile jukto nai."},
    "you do not have access to that information": {
        "bn": "এই তথ্য দেখার অনুমতি আপনার নেই।",
        "bl": "Ei tothyo dekhar permission apnar nai."},
    "the information source is unavailable": {
        "bn": "তথ্যের উৎস এই মুহূর্তে পাওয়া যাচ্ছে না।",
        "bl": "Tothyo source ekhon pawa jacche na."},
    "helpdesk not installed": {
        "bn": "Helpdesk মডিউল ইনস্টল করা নেই।",
        "bl": "Helpdesk module install kora nai."},
}

# filter word → task filter for project_tasks follow-ups
_FILTER_WORDS = {
    "overdue": "overdue", "late": "overdue", "der": "overdue",
    "done": "done", "complete": "done", "shesh": "done", "sesh": "done",
    "সম্পূর্ণ": "done",
    "remaining": "remaining", "baki": "remaining", "pending": "remaining",
    "all": "all",
}


class AiChatOrchestrator(models.AbstractModel):
    _name = "ai.chat.orchestrator"
    _description = "Routes a chat message to an ERP tool and drafts the grounded answer"

    @api.model
    def handle_message(self, user_message, conversation_id=None, context=None):
        """context (optional, additive): {model, id} from the UI — validated
        for readability, then bound as the conversation entity so "this
        project" works with zero typing."""
        if not self.env.user.has_group(
                "usl_chatbot.group_usl_chatbot_user"):
            raise AccessError("You do not have access to the AI Assistant.")
        user = self.env.user
        conv, history, last_tool = self.env[
            "usl_chatbot.conversation"]._get_context(user, conversation_id)

        # optional UI context → entity (validated, read-only)
        if context and context.get("model") and context.get("id"):
            try:
                rec = self.env[context["model"]].browse(
                    int(context["id"])).exists()
                if rec and _can_read(rec):
                    conv.write({"last_entity": json.dumps(
                        {"model": rec._name, "id": rec.id,
                         "name": rec.display_name,
                         "kind": rec._name.split(".")[-1]},
                        ensure_ascii=False)})
            except (KeyError, ValueError, AccessError):
                pass  # unknown model / not readable → ignore

        lang = self._detect_lang(user_message)

        # ② pending disambiguation choice ("1"/"2"/"first"/"prothom")
        choice = conv.choice_get()
        if choice:
            m = _CHOICE.match(user_message.strip())
            if m:
                answer = self._resolve_choice(conv, choice, m.group(1), lang)
                conv._push(user_message, answer)
                return {"answer": answer, "tool_used": choice.get("tool", ""),
                        "conversation_id": conv.id}
            conv.choice_clear()  # anything else abandons the choice

        # ── v3: LLM planner ───────────────────────────────────────────
        if self._planner_enabled():
            plan = self._plan(user_message, conv, last_tool)
            if plan:
                return self._run_plan(
                    plan, user_message, lang, conv, history, last_tool)
            _logger.info("usl_chatbot: no usable plan — v2 fallback router")

        # ── v2 deterministic fallback ─────────────────────────────────
        # ① scope guard — before ANY LLM call
        routed = self._route(user_message, last_tool, conv)
        facts = self._fact_hits(user_message)
        if not (routed or facts or _GREETING.match(user_message.strip())
                or _ERP_VOCAB.search(user_message)):
            answer = REFUSAL[lang]
            conv._push(user_message, answer, tool="refused")
            _logger.info("usl_chatbot: refused off-scope message")
            return {"answer": answer, "tool_used": "refused",
                    "conversation_id": conv.id}

        # greetings answer without a tool or an LLM call
        if _GREETING.match(user_message.strip()) and not routed and not facts:
            answer = self._greeting_answer(lang)
            conv._push(user_message, answer)
            return {"answer": answer, "tool_used": "greeting",
                    "conversation_id": conv.id}

        # ③-④ run the routed tool (or fact/knowledge answer)
        entity = conv.entity_get()
        tool_result, bound_entity = None, None
        if routed and routed[0] == "facts":
            routed = None  # knowledge turn — facts already collected
        if routed:
            tool_result, bound_entity = self._run_routed(
                routed, user_message, entity, last_tool, lang)
            if tool_result is None:
                tool_result = {"tool": routed[0], "ok": False,
                               "error": "the information source is unavailable"}

        answer = self._answer(
            user_message, lang, tool_result, facts, history, conv,
            bound_entity)

        conv._push(user_message, answer,
                   tool=(tool_result or {}).get("tool") or (facts and "facts"),
                   tool_json=json.dumps(tool_result, default=str)
                   if tool_result else "",
                   entity=bound_entity or (conv.entity_get() or None))
        return {
            "answer": answer,
            "tool_used": (tool_result or {}).get("tool")
            or (facts and "facts") or "knowledge",
            "conversation_id": conv.id,
        }

    # ── v3: planner path ──────────────────────────────────────────────
    @api.model
    def _planner_enabled(self):
        val = self.env["ir.config_parameter"].sudo().get_param(
            "usl_chatbot.use_llm_planner", "1")
        return str(val).strip().lower() not in ("0", "false", "no", "off", "")

    @api.model
    def _candidate_facts(self, user_message, k=5):
        """[(id, title)] — lenient keyword candidates the planner may pick
        from (the model supplies precision, this supplies recall)."""
        if "usl_chatbot.fact" not in self.env:
            return []
        facts = self.env["usl_chatbot.fact"].search([("active", "=", True)])
        data = [(f.id, f.title or "", f.keywords_en or "",
                 f.keywords_bn or "") for f in facts]
        by_id = {f.id: f for f in facts}
        return [(i, by_id[i].title) for i in
                planner.rank_facts(user_message, data, k=k)]

    @api.model
    def _plan(self, user_message, conv, last_tool):
        """Ask the LLM for a plan. None when Ollama is unreachable or the
        answer fails validation (→ caller falls back to the v2 router)."""
        cands = self._candidate_facts(user_message)
        messages = planner.build_messages(
            user_message, entity=conv.entity_get(),
            last_tool=(last_tool or {}).get("tool"),
            fact_candidates=cands,
            hints=planner.hint_tools(user_message))
        schema = planner.build_schema([i for i, _ in cands])
        Llm = self.env["usl_chatbot.llm_client"]
        # optional bigger model for the PLANNER only (its output is ~40
        # tokens, so a 4B model costs mostly prompt-eval time)
        pmodel = (self.env["ir.config_parameter"].sudo().get_param(
            "usl_chatbot.planner_model", "") or "").strip() or None
        try:
            raw = Llm.chat(
                messages, format_schema=schema, model=pmodel,
                options={
                    "temperature": 0, "num_predict": 300,
                    # repetition penalties corrupt JSON (quotes/keys repeat
                    # by nature) — neutral for the planner call only
                    "repeat_penalty": 1.0, "frequency_penalty": 0.0,
                    "presence_penalty": 0.0},
                timeout=Llm._config()["timeout"])
        except LlmError as exc:
            _logger.warning("usl_chatbot planner unavailable: %s", exc)
            return None
        plan = planner.parse_plan(raw, [i for i, _ in cands], user_message)
        if plan:
            _logger.info("usl_chatbot plan: intent=%s function=%s "
                         "args=%s fact=%s ask=%s", plan.intent, plan.function,
                         sorted(plan.args), plan.fact, plan.ask)
        else:
            _logger.info("usl_chatbot planner output rejected: %r",
                         (raw or "")[:120])
        return plan

    @api.model
    def warmup(self):
        """Load the model + prime Ollama's prompt cache with the static
        planner prefix (called once when the chat panel is first opened)."""
        if not self.env.user.has_group(
                "usl_chatbot.group_usl_chatbot_user"):
            raise AccessError("You do not have access to the AI Assistant.")
        return self.env["usl_chatbot.llm_client"].warmup(
            planner.build_messages("hi"))

    @api.model
    def _run_plan(self, plan, user_message, lang, conv, history, last_tool):
        entity = conv.entity_get()
        tool_name, tool_result, bound = "", None, None

        if plan.intent == "greeting":
            answer, tool_name = self._greeting_answer(lang), "greeting"
        elif plan.intent == "out_of_scope":
            # If explicit non-ERP pattern matched and no ERP keyword, never override refusal
            if planner._NON_ERP_PAT.search(user_message) and not planner._ERP_KEYWORD_PAT.search(user_message):
                answer, tool_name = REFUSAL[lang], "refused"
            else:
                best = self._strongest_legacy_intent(user_message)
                if best and _ERP_VOCAB.search(user_message):
                    _logger.info("usl_chatbot: planner refusal overridden by "
                                 "strong legacy route %s", best)
                    routed = (best, {})
                    tool_result, bound = self._run_routed(
                        routed, user_message, entity, last_tool, lang)
                    answer = self._answer(user_message, lang, tool_result, None,
                                          history, conv, bound)
                    tool_name = (tool_result or {}).get("tool") or best
                else:
                    answer, tool_name = REFUSAL[lang], "refused"
        elif plan.intent == "query":
            tool_result, bound = self._exec_query(plan.query, user_message)
            answer = self._answer(user_message, lang, tool_result, None,
                                  history, conv, bound)
            tool_name = "query_data"
        elif plan.intent == "question":
            answer, tool_name = planner.ASK_TEXT[plan.ask][lang], "question"
        elif plan.intent == "response":
            fact = self.env["usl_chatbot.fact"].browse(plan.fact).exists()
            if fact:
                answer, tool_name = self._fact_answer(fact, lang), "facts"
            else:
                answer, tool_name = planner.NO_KNOWLEDGE[lang], "knowledge"
        else:  # function_call
            fn, args = plan.function, dict(plan.args)
            # "its pending tasks" after a project was bound must stay on
            # that project, never silently become the caller's own tasks
            if (fn == "my_tasks" and entity
                    and entity.get("model") == "project.project"
                    and _PRONOUN.search(user_message)
                    and not re.search(r"\b(my|amar)\b|আমার", user_message,
                                      re.I)):
                fn = "project_tasks"
            tool_result, bound = self._exec(fn, args, entity, user_message)
            if tool_result is None:
                tool_result = {"tool": fn, "ok": False,
                               "error": "the information source is unavailable"}
            answer = self._answer(user_message, lang, tool_result, None,
                                  history, conv, bound)
            tool_name = tool_result.get("tool") or fn

        conv._push(
            user_message, answer, tool=tool_name,
            tool_json=json.dumps(tool_result, default=str)
            if tool_result else "",
            entity=bound or (conv.entity_get() or None))
        return {"answer": answer, "tool_used": tool_name,
                "intent": plan.intent, "conversation_id": conv.id}

    @api.model
    def _strongest_legacy_intent(self, user_message):
        scores = self._intent_scores(user_message.lower())
        if not scores:
            return None
        best, top = max(scores.items(), key=lambda kv: kv[1])
        return best if top >= 4 and best not in _NAV else None

    @api.model
    def _fact_answer(self, fact, lang):
        """Curated, deterministic knowledge answer (no LLM paraphrase —
        the text is authored and reviewed, so it cannot drift)."""
        text = ((fact.answer_bn or fact.answer_en) if lang == "bn"
                else fact.answer_en)
        if fact.menu_path and fact.menu_path not in text:
            text += "\n📍 " + fact.menu_path
        return text

    @api.model
    def _exec(self, fn, args, entity, user_message):
        """Run ONE whitelisted tool with the planner's (sanitised) args.
        Returns (result, bound_entity); result is None on a hard failure."""
        Tools = self.env["usl_chatbot.ai_tools"]
        a = args or {}
        want_all = a.get("detail") == "all" or bool(
            _ALL_WORDS.search(user_message or ""))
        if want_all:
            # lists are rendered by code, so "all" never costs LLM tokens
            Tools = Tools.with_context(usl_full=True)
        tf = a.get("task_filter") or "remaining"
        period = a.get("period") or "this_month"
        comp = a.get("company")

        def _invoke(func, *fargs, **fkwargs):
            try:
                return func(*fargs, **fkwargs)
            except TypeError as te:
                if "unexpected keyword argument" in str(te):
                    try:
                        import inspect
                        sig = inspect.signature(func)
                        filtered = {k: v for k, v in fkwargs.items() if k in sig.parameters}
                        return func(*fargs, **filtered)
                    except Exception:
                        pass
                raise

        try:
            if fn == "project_tasks":
                proj_ref = a.get("project", "")
                res = Tools.tool_project_tasks(
                    user_message, entity, task_filter=tf,
                    ref=proj_ref)
                if isinstance(res, dict) and res.get("resolve") == "not_found" and proj_ref:
                    try:
                        emp_res = Tools.tool_employee_tasks(proj_ref, tf, entity)
                        if isinstance(emp_res, dict) and emp_res.get("resolve") != "not_found":
                            res = emp_res
                    except Exception:
                        pass
            elif fn == "inspect_project":
                res = Tools.tool_inspect_project(
                    user_message, entity, ref=a.get("project", ""))
            elif fn == "my_tasks":
                res = Tools.tool_my_tasks()
            elif fn == "list_projects":
                res = Tools.tool_list_projects()
            elif fn == "my_tickets":
                res = Tools.tool_my_tickets()
            elif fn == "my_team_tasks":
                res = Tools.tool_my_team_tasks()
            elif fn == "customer_list":
                res = Tools.tool_customer_list(query=a.get("query"), company=comp)
            elif fn == "employee_me":
                res = Tools.tool_employee_me()
            elif fn == "leave_me":
                res = Tools.tool_leave_me()
            elif fn == "list_companies":
                res = Tools.tool_list_companies()
            elif fn == "employee_tasks":
                res = Tools.tool_employee_tasks(
                    a.get("employee", ""), tf, entity)
            elif fn == "employee_details":
                res = Tools.tool_employee_details(
                    user_message, entity, ref=a.get("employee", ""))
            elif fn == "employee_search":
                res = Tools.tool_employee_search(
                    a.get("employee"), a.get("department"))
            elif fn == "employee_count":
                res = _invoke(Tools.tool_employee_count, True, company=comp)
            elif fn == "company_details":
                res = Tools.tool_company_details(comp or "current")
            elif fn == "attendance_me":
                res = (Tools.tool_attendance_summary(a["date"])
                       if a.get("date") else Tools.tool_attendance_me())
            elif fn == "attendance_today":
                res = _invoke(Tools.tool_attendance_today, employee=a.get("employee"), company=comp)
            elif fn == "leave_today":
                res = _invoke(Tools.tool_leave_today, employee=a.get("employee"), company=comp)
            elif fn == "attendance_absent":
                if a.get("employee"):
                    res = _invoke(Tools.tool_attendance_today, employee=a.get("employee"), company=comp)
                else:
                    res = _invoke(Tools.tool_attendance_absent, company=comp)
            elif fn == "leave_balance":
                res = _invoke(Tools.tool_leave_balance, employee=a.get("employee"))
            elif fn == "attendance_period":
                p = a.get("period") or self._extract_period(user_message)
                res = _invoke(Tools.tool_attendance_period,
                    period=p, employee=a.get("employee"), company=comp)
            elif fn == "payslip_me":
                p = a.get("period") or self._extract_period(user_message)
                has_explicit_month = bool(re.search(r"january|february|march|april|may|june|july|august|september|october|november|december|last\s+month|this\s+month|অক্টোবর|সেপ্টেম্বর|জুলাই", user_message, re.I))
                res = _invoke(Tools.tool_payslip_me,
                    employee=a.get("employee"),
                    period=p if has_explicit_month else None,
                    company=comp)
            elif fn == "sales_summary":
                s_period = a.get("period")
                if not s_period:
                    if re.search(r"\b(today|day|ajke|ajker|আজকের|আজকে)\b", user_message, re.I):
                        s_period = "today"
                    elif re.search(r"\b(week|সপ্তাহ)\b", user_message, re.I):
                        s_period = "this_week"
                    else:
                        s_period = "this_month"
                res = _invoke(Tools.tool_sales_summary, s_period, company=comp)
            elif fn == "sales_pending":
                res = _invoke(Tools.tool_sales_pending, company=comp)
            elif fn == "crm_pipeline":
                res = _invoke(Tools.tool_crm_pipeline, company=comp)
            elif fn == "projects_summary":
                res = _invoke(Tools.tool_projects_summary, company=comp)
            elif fn == "revenue_summary":
                res = Tools.tool_revenue_summary(period, company_ref=comp)
                if re.search(r"saas|subscription", user_message, re.I) \
                        and isinstance(res, dict):
                    res["note"] = (
                        "SaaS-specific revenue is not separately "
                        "identifiable in the ledger; the figure shown "
                        "is TOTAL net revenue.")
            elif fn == "receivable_summary":
                res = Tools.tool_receivable_summary(company_ref=comp)
            elif fn == "payable_summary":
                res = Tools.tool_payable_summary(company_ref=comp)
            elif fn == "gl_summary":
                res = Tools.tool_gl_summary_v2(period, company_ref=comp)
            elif fn in ("unpaid_invoices", "overdue_invoices",
                        "unpaid_bills"):
                res = _invoke(getattr(Tools, "tool_" + fn), a.get("partner"), company=comp)
            elif fn == "invoice_lookup":
                res = Tools.tool_invoice_lookup(a.get("invoice"))
            elif fn in ("find_screen", "knowledge_search"):
                q = a.get("query") or self._extract_nav_query(user_message)
                res = getattr(Tools, "tool_" + fn)(q)
            else:
                spec = Tools.registry().get(fn)
                if not spec or spec.needs_entity:
                    return None, None
                res = spec.handler()
        except AccessError:
            return ({"tool": fn, "ok": False,
                     "error": "you do not have access to that information"},
                    None)
        except Exception as exc:  # noqa: BLE001
            _logger.error("usl_chatbot tool %s failed: %s", fn, exc,
                          exc_info=True)
            return ({"tool": fn, "ok": False,
                     "error": "the information source is unavailable"}, None)
        if isinstance(res, dict) and res.get("resolve"):
            return res, None
        if want_all and isinstance(res, dict):
            res["full"] = True
        return res, (res.get("entity") if isinstance(res, dict) else None)

    @api.model
    def _exec_query(self, q, user_message):
        """Run a validated dynamic query (ai_query_spec.Query) as the
        caller. Returns (result, bound_entity)."""
        if not q.limit and _ALL_WORDS.search(user_message or ""):
            q = q._replace(limit="all")
        try:
            res = self.env["usl_chatbot.ai_query"].run(q, user_message)
        except AccessError:
            return ({"tool": "query_data", "ok": False,
                     "error": "you do not have access to that information"},
                    None)
        except Exception as exc:  # noqa: BLE001
            _logger.error("usl_chatbot query failed: %s", exc, exc_info=True)
            return ({"tool": "query_data", "ok": False,
                     "error": "the information source is unavailable"}, None)
        return res, res.get("entity")

    # ── ③ router v2 ──────────────────────────────────────────────────
    @api.model
    def _route(self, user_message, last_tool=None, conv=None):
        """Weighted intent scorer. Returns (intent, extra) or None.
        Navigation beats data; follow-ups reuse the last tool/entity."""
        text = user_message.lower()
        # HOW questions are knowledge questions — if curated facts cover
        # the topic they beat data tools ("how do I create a leave
        # request" must answer the procedure, not query hr.leave)
        if _HOW.search(text) and self._fact_hits(user_message):
            return ("facts", {})
        # follow-up filter switch ("and overdue?") on an entity/project turn
        fm = _FOLLOWUP_FILTER.match(text)
        if fm and conv and conv.entity_get() \
                and (last_tool or {}).get("tool") in (
                    "project_tasks", "inspect_project", "my_tasks"):
            word = next((w for w in _FILTER_WORDS if re.search(
                r"\b" + w, text)), None)
            if word:
                return ("project_tasks",
                        {"task_filter": _FILTER_WORDS[word]})
        scores = self._intent_scores(text)
        if not scores:
            return None
        top = max(scores.values())
        winners = [i for i, s in scores.items() if s == top]
        if len(winners) > 1:
            nav = [i for i in winners if i in _NAV]
            if nav:
                winners = nav
        # "Show overdue tasks." (no project reference) is about MY tasks —
        # a project-scoped tool would just ask "Which project?"
        # …unless a project is NAMED without the word "project" ("ERP
        # Development e koyta task baki") — v2 sent that to my_tasks, which
        # is exactly the "wrong remaining count" bug.
        if winners[0] == "project_tasks" and not re.search(
                r"project|proj|প্রজেক্ট|\d", text) and not re.search(
                r"\b[A-Z][\w-]*(?:\s+[A-Z][\w-]*){0,3}\s+(?:e|er|এ|এর)\s+",
                user_message):
            winners = ["my_tasks"]
        # navigation within 1 of the top still wins (misroute fix)
        if not any(i in _NAV for i in winners):
            for i, s in scores.items():
                if i in _NAV and s >= top - 1:
                    winners = [i]
                    break
        return (winners[0], {})

    @staticmethod
    def _intent_scores(text):
        """{intent: weighted score} over the legacy keyword patterns."""
        scores = {}
        for intent, patterns in _INTENTS.items():
            score = 0
            for pattern, weight in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    score += weight
            if score:
                scores[intent] = score
        return scores

    # ── ⑤ tool dispatch with arguments/entity ─────────────────────────
    @api.model
    def _run_routed(self, routed, user_message, entity, last_tool, lang):
        intent, extra = routed
        Tools = self.env["usl_chatbot.ai_tools"]
        reg = Tools.registry()
        spec = reg.get(intent)
        if not spec:
            return None, None
        try:
            if intent == "project_tasks":
                tf = extra.get("task_filter") or next(
                    (f for w, f in _FILTER_WORDS.items()
                     if re.search(r"\\b" + w, user_message.lower())),
                    "remaining")
                res = spec.handler(user_message, entity, task_filter=tf)
            elif spec.needs_entity:
                res = spec.handler(user_message, entity)
            elif intent == "employee_search":
                # _emp_ref first: it returns None when the message names
                # nothing (the legacy helper's fallback would return the
                # raw message as a garbage fragment)
                frag = _emp_ref_from_message(user_message) \
                    or self._extract_employee_fragment(user_message)
                dept = None
                dm = re.search(
                    r"(?:in\s+(?:the\s+)?)?([A-Za-z]{2,20})\s*(?:department|dept|dept\.)"
                    r"|(?:department|dept)\s+(?:of\s+)?([A-Za-z]{2,20})"
                    r"|([ঀ-৿]{2,20})\s*বিভাগ", user_message, re.IGNORECASE)
                if dm:
                    dept = next(g for g in dm.groups() if g)
                res = spec.handler(frag, department=dept)
            elif intent in ("revenue_summary", "receivable_summary",
                            "payable_summary", "gl_summary"):
                from odoo.addons.usl_chatbot.models.ai_tools import (
                    _scoped_company)
                comp_ref = None
                cm = re.search(
                    r"(?:for|of|in)\s+(?:company|co\b)\s+([A-Za-z][\w.&]*"
                    r"(?:\s+[A-Z][\w.&]*){0,2})", user_message)
                if cm:
                    comp_ref = cm.group(1).rstrip(".,!?;:")[:40]
                period = self._extract_period(user_message)
                if intent == "revenue_summary":
                    res = spec.handler(period, company_ref=comp_ref)
                    if re.search(r"saas|subscription", user_message, re.I) \
                            and isinstance(res, dict):
                        # verified: usl_saas invoices post via
                        # sale.order._create_invoices with NO distinct
                        # journal/account — SaaS revenue is NOT separately
                        # identifiable in the ledger. Say so, never guess.
                        res["note"] = (
                            "SaaS-specific revenue is not separately "
                            "identifiable in the ledger; the figure shown "
                            "is TOTAL net revenue.")
                elif intent == "gl_summary":
                    # v2 period/company-aware GL summary (direct call —
                    # the legacy registry entry takes no args)
                    res = self.env["usl_chatbot.ai_tools"].tool_gl_summary_v2(
                        period, company_ref=comp_ref)
                else:
                    res = spec.handler(company_ref=comp_ref)
            elif intent == "company_details":
                which = "current"
                if not re.search(r"current|amar|my|বর্তমান|এই মুহূর্তের",
                                 user_message, re.I):
                    cm = re.search(
                        r"company\s+([A-Z][\w.&]*(?:\s+[A-Z][\w.&]*)*)",
                        user_message)
                    which = (cm.group(1)[:40].rstrip(".,!?;:")
                             if cm else "current")
                res = spec.handler(which)
            elif intent == "invoice_lookup":
                m = re.search(r"[A-Za-z]{2,6}/\d{4}/\d+", user_message)
                res = spec.handler(m.group(0) if m else None)
            elif intent == "find_screen":
                res = spec.handler(self._extract_nav_query(user_message))
            elif intent == "knowledge_search":
                res = spec.handler(self._extract_nav_query(user_message))
            elif intent == "attendance_period":
                p = self._extract_period(user_message)
                emp = _emp_ref_from_message(user_message)
                res = spec.handler(period=p, employee=emp)
            elif intent == "attendance_today":
                emp = _emp_ref_from_message(user_message)
                res = spec.handler(employee=emp)
            elif intent == "attendance_absent":
                emp = _emp_ref_from_message(user_message)
                if emp:
                    res = self.env["usl_chatbot.ai_tools"].tool_attendance_today(employee=emp)
                else:
                    res = spec.handler()
            elif intent == "leave_today":
                emp = _emp_ref_from_message(user_message)
                res = spec.handler(employee=emp)
            elif intent == "leave_balance":
                emp = _emp_ref_from_message(user_message)
                res = spec.handler(employee=emp)
            elif intent == "sales_summary":
                period = next((p for p in ("today", "week", "month")
                               if p in user_message.lower()), None)
                period = {"today": "day"}.get(period or "", period) or (
                    "day" if re.search(r"ajke|আজকের|today", user_message, re.I)
                    else "week" if re.search(r"week|সপ্তাহ", user_message, re.I)
                    else "month")
                res = spec.handler(period)
            else:
                res = spec.handler()
        except AccessError:
            return ({"tool": intent, "ok": False,
                     "error": "you do not have access to that information"},
                    None)
        except Exception as exc:  # noqa: BLE001
            _logger.error("usl_chatbot tool %s failed: %s",
                          intent, exc, exc_info=True)
            return ({"tool": intent, "ok": False,
                     "error": "the information source is unavailable"}, None)

        # disambiguation / not-found for project tools
        if isinstance(res, dict) and res.get("resolve"):
            return res, None
        bound = res.get("entity") if isinstance(res, dict) else None
        return res, bound

    # ── argument fragment helpers ─────────────────────────────────────
    @staticmethod
    def _extract_employee_fragment(user_message):
        m = re.search(
            r"(?:who\s+is|manager\s+of)\s+([A-Za-z][A-Za-z .]{2,30})",
            user_message)
        if m:
            return m.group(1).strip()
        # no explicit name form — None (the old truncated-message
        # fallback became a garbage search fragment for dept-only asks)
        return None

    @staticmethod
    def _extract_period(user_message):
        """today|this_month|last_month|this_year|fy or month name from the message."""
        t = (user_message or "").lower()
        m = re.search(
            r"\b(january|february|march|april|may|june|july|august|september|october|november|december|"
            r"jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec|"
            r"জানুয়ারি|ফেব্রুয়ারি|মার্চ|এপ্রিল|মে|জুন|জুলাই|আগস্ট|সেপ্টেম্বর|অক্টোবর|নভেম্বর|ডিসেম্বর)\b"
            r"(\s+\d{4})?",
            t, re.IGNORECASE
        )
        if m:
            return m.group(0).strip()
        if re.search(r"last\s+month|got\s+mas|গত\s+মাস", t):
            return "last_month"
        if re.search(r"this\s+year|ei\s+bochor|এই\s+বছর", t):
            return "this_year"
        if re.search(r"\bfy\b|fiscal|অর্থবছর", t):
            return "fy"
        if re.search(r"today|ajke|আজকের", t):
            return "today"
        return "this_month"

    @staticmethod
    def _extract_nav_query(user_message):
        q = re.sub(
            r"(kothay|kotha|where\s+is|where'?s|how\s+to\s+open|which\s+menu|"
            r"the\s+menu|menu|page|screen|khulbo|কোথায়|কোথা|মেনু|পাতা|খুলব|"
            r"^\s*(ame?|ki|kivabe)\b)", " ", user_message,
            flags=re.IGNORECASE)
        return q.strip(" ?!।—-")[:40]

    # ── ⑦ disambiguation ──────────────────────────────────────────────
    @api.model
    def _resolve_choice(self, conv, choice, word, lang):
        options = choice.get("options") or []
        idx = {"1": 0, "2": 1, "3": 2, "4": 3, "5": 4,
               "first": 0, "prothom": 0, "প্রথম": 0, "এক": 0,
               "দুই": 1, "তিন": 2, "চার": 3, "পাঁচ": 4}.get(word.lower(), 0)
        if idx >= len(options):
            return choice.get("again", "Please pick a number from the list.")
        pick = options[idx]
        model = choice.get("model") or "project.project"
        conv.write({
            "last_entity": json.dumps(
                {"model": model, "id": pick["id"],
                 "name": pick["name"],
                 "kind": model.split(".")[-1]},
                ensure_ascii=False),
            "pending_choice": "",
        })
        intent = choice.get("tool", "project_tasks")
        tf = choice.get("task_filter", "remaining")
        extra = {"task_filter": tf} if intent == "project_tasks" else {}
        res, _ = self._run_routed((intent, extra),
                                  "", conv.entity_get(), None, lang)
        return self._answer("", lang, res, None, [], conv,
                            conv.entity_get())

    # ── facts (curated knowledge, keyword-scored — no vectors) ────────
    @api.model
    def _fact_hits(self, user_message):
        if "usl_chatbot.fact" not in self.env:
            return []
        Fact = self.env["usl_chatbot.fact"]
        text = user_message.lower()
        # generic words never score (else "what is the capital of
        # France" matches a module fact that merely contains "what is")
        stop = {"what", "whats", "is", "where", "the", "of", "how", "do",
                "does", "i", "a", "an", "to", "in", "and", "ar", "me",
                "my", "amar", "kothay", "kivabe", "ki", "koto", "can",
                "you", "please", "tell", "give", "show"}
        qwords = {w for w in re.findall(r"\w+", text)
                  if len(w) >= 3 and w not in stop}
        best = []
        for fact in Fact.search([("active", "=", True)]):
            words = {w for w in re.findall(
                r"\w+", " ".join(
                    f for f in (
                        fact.title or "",
                        fact.keywords_en or "",
                        fact.keywords_bn or "") if f).lower())
                if len(w) >= 3 and w not in stop}
            if not words:
                continue
            hit = sum(1 for w in qwords if w in words)
            if hit >= 2 or (hit == 1 and len(qwords) == 1):
                best.append((hit, fact))
        best.sort(key=lambda x: -x[0])
        return [f for _, f in best[:3]]

    # ── ⑥ answer layer ────────────────────────────────────────────────
    @api.model
    def _answer(self, user_message, lang, tool_result, facts, history,
                conv, bound_entity):
        """usl_chatbot.narrate_mode:
          auto (default) — deterministic template when one exists, else
                           LLM narration of DATA (numbers verified), else
                           the generic renderer
          template       — never call the LLM to narrate
          llm            — LLM narrates every tool result (numbers verified,
                           template fallback) — the "function data → LLM →
                           response" loop; riskier with a 1.7B model."""
        mode = (self.env["ir.config_parameter"].sudo().get_param(
            "usl_chatbot.narrate_mode", "auto") or "auto").strip().lower()
        # find_screen with no menu rows falls back to curated facts
        # (Bangla question, English menus — the fact knows the path)
        if isinstance(tool_result, dict) \
                and tool_result.get("tool") == "find_screen" \
                and not tool_result.get("rows"):
            facts = facts or self._fact_hits(user_message)
            if facts:
                tool_result = None
            else:
                return planner.NO_KNOWLEDGE[lang]

        # disambiguation / not-found handled before anything else
        if isinstance(tool_result, dict) and tool_result.get("resolve"):
            return self._resolve_answer(tool_result, conv, lang)

        templated = self._template_answer(lang, tool_result, facts)
        if templated is not None and mode != "llm":
            # the numbers/lists are fixed by code; the LLM may only make the
            # FIRST sentence read naturally — verified, else the template
            return self._naturalize(user_message, lang, templated,
                                    tool_result, mode)

        if tool_result is None and not facts:
            return planner.NOT_UNDERSTOOD[lang]
        if mode == "template":
            return (templated or self._generic_template(lang, tool_result)
                    or planner.NOT_UNDERSTOOD[lang])

        # LLM narration of the grounded DATA / FACTS
        answer = self._compose_answer(
            user_message, lang, tool_result, facts, history)
        # number validation: every number in the LLM text must exist in DATA
        if tool_result is not None and not self._numbers_valid(
                answer, tool_result):
            _logger.info("usl_chatbot: LLM invented numbers — template")
            fallback = (templated
                        or self._template_answer(lang, tool_result, facts,
                                                 force=True)
                        or self._generic_template(lang, tool_result))
            if fallback is not None:
                return fallback
        if not (answer or "").strip() and tool_result is not None:
            return (templated or self._generic_template(lang, tool_result)
                    or planner.NOT_UNDERSTOOD[lang])
        return answer

    # ── natural wording (verified paraphrase of the deterministic head) ─
    _NAT_SYSTEM = (
        "You rewrite ONE factual statement so that it answers the user's "
        "question in a natural, friendly way, like a helpful colleague.\n"
        "Rules: use ONLY the information in FACT. Keep every number, name, "
        "date and amount exactly as written. Add nothing new: no advice, "
        "no guesses, no extra details, no emojis. At most two short "
        "sentences. Output only the rewritten text.")

    @staticmethod
    def _extract_numbers(text):
        text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text or "")
        out = []
        for tok in re.findall(r"\d+(?:\.\d+)?", text):
            try:
                out.append(float(tok))
            except ValueError:
                pass
        return out

    @api.model
    def _natural_ok(self, out, head, question, lang):
        """Accept the LLM's rewording only if it is the same facts: all the
        numbers (and no others), no new capitalised names, right script, sane
        length, not degenerate."""
        if not out or len(out) > 2 * len(head) + 140:
            return False
        if re.search(r"\b(FACT|QUESTION)\b", out) or "```" in out:
            return False
        if self._is_degenerate(out) or self._is_word_salad(out):
            return False
        have = self._extract_numbers(out)
        allowed = self._extract_numbers(head)
        close = lambda a, b: abs(a - b) < 0.005  # noqa: E731
        if any(not any(close(h, w) for w in allowed) for h in have):
            return False                     # an invented number
        # dates / bracketed labels may be dropped in a friendly rewording;
        # every OTHER number (counts, amounts) must survive
        core = re.sub(r"\d{4}-\d{2}-\d{2}|\[[^\]]*\]|\([^)]*\d{4}[^)]*\)",
                      " ", head)
        want = self._extract_numbers(core)
        if any(not any(close(w, h) for h in have) for w in want[:6]):
            return False                     # a number was dropped
        base = (head + " " + (question or "")).lower()
        for name in re.findall(r"(?<=[a-z0-9,] )([A-Z][A-Za-z.&'-]{2,})", out):
            if name.lower() not in base:
                return False                 # a name that is not in the facts
        letters = [ch for ch in out if ch.isalpha()]
        if not letters:
            return False
        bn_share = sum(1 for ch in letters if "\u0980" <= ch <= "\u09ff") / len(letters)
        if lang == "bn" and bn_share < 0.4:
            return False
        if lang in ("en", "bl") and bn_share > 0.02:
            return False
        return True

    @api.model
    def _naturalize(self, user_message, lang, text, tool_result, mode):
        """usl_chatbot.answer_style = natural (default) | template.
        Only the FIRST line (the headline) is reworded; the list/table below
        it is appended untouched, so a long list can never be mangled and
        never costs prompt tokens."""
        ICP = self.env["ir.config_parameter"].sudo()
        style = (ICP.get_param("usl_chatbot.answer_style", "natural")
                 or "natural").strip().lower()
        if (style != "natural" or mode == "template"
                or not isinstance(tool_result, dict)
                or tool_result.get("ok") is False
                or tool_result.get("resolve")
                or tool_result.get("scope", {}).get("employee")
                or tool_result.get("tool") in ("projects_summary", "list_projects", "customer_list", "attendance_absent", "my_tasks", "employee_tasks")
                or not tool_result.get("rows")):
            return text
        head, sep, body = text.partition("\n")
        if not head.strip() or len(head) > 320:
            return text
        Llm = self.env["usl_chatbot.llm_client"]
        messages = [
            {"role": "system", "content": self._NAT_SYSTEM + _LANG_DIRECTIVE[lang]},
            {"role": "user",
             "content": f"QUESTION: {user_message.strip()[:200]}\nFACT: {head}"}]
        try:
            out = Llm.chat(messages, options={
                "temperature": 0.3, "num_predict": 120, "repeat_penalty": 1.1},
                timeout=min(Llm._config()["timeout"], 45))
        except LlmError:
            return text
        out = self._strip_internals(out or "").strip()
        out = re.sub(r"^(answer|reply|rewritten text)\s*[:：-]\s*", "", out,
                     flags=re.I)
        if not self._natural_ok(out, head, user_message, lang):
            _logger.info("usl_chatbot: natural rewording rejected — template")
            return text
        return out + (sep + body if sep else "")

    # deterministic templates for count/list answers (en/bn/bl share keys)
    @api.model
    def _template_answer(self, lang, tool_result, facts, force=False):
        if not isinstance(tool_result, dict):
            return None
        t = tool_result.get("tool")
        c = tool_result.get("counts") or {}
        scope = tool_result.get("scope") or {}
        rows = tool_result.get("rows") or []
        L = {"bn": {"in": "টি", "total": "মোট", "remaining": "বাকি",
                    "overdue": "ওভারডিউ", "done": "শেষ",
                    "present": "উপস্থিত", "employees": "জন কর্মচারী",
                    "tasks": "টি টাস্ক", "unpaid": "টি অনাদায়ী ইনভয়েস",
                    "amount": "পরিমাণ", "orders": "টি অর্ডার"},
             "en": {"in": "", "total": "total", "remaining": "remaining",
                    "overdue": "overdue", "done": "done",
                    "present": "present", "employees": "employees",
                    "tasks": "tasks", "unpaid": "unpaid invoices",
                    "amount": "amount", "orders": "orders"},
             "bl": {"in": "ta", "total": "total", "remaining": "baki",
                    "overdue": "overdue", "done": "shesh",
                    "present": "present", "employees": "jon employee",
                    "tasks": "ta task", "unpaid": "ta unpaid invoice",
                    "amount": "amount", "orders": "ta order"}}.get(lang, {})
        d = tool_result.get("definition") or ""
        extra = self._template_extra(lang, tool_result)
        if extra is not None:
            return extra

        def _num(v):
            try:
                f = float(v)
                return int(f) if f == int(f) else round(f, 1)
            except (TypeError, ValueError):
                return v

        if t == "project_tasks" and "remaining" in c:
            name = scope.get("project", "")
            if lang == "bn":
                s = (f"{name}-এ remaining টাস্ক {c.get('remaining', 0)}টি "
                     f"(মোট {c.get('total', 0)}, done {c.get('done', 0)}, "
                     f"overdue {c.get('overdue', 0)})। ")
            elif lang == "bl":
                s = (f"{name} e baki task {c.get('remaining', 0)} ta "
                     f"(total {c.get('total', 0)}, done {c.get('done', 0)}, "
                     f"overdue {c.get('overdue', 0)}). ")
            else:
                s = (f"{name} has {c.get('remaining', 0)} remaining tasks "
                     f"(total {c.get('total', 0)}, done {c.get('done', 0)}, "
                     f"overdue {c.get('overdue', 0)}). ")
            if d:
                s += ({"bn": f"Remaining মানে {d}।",
                       "bl": f"Remaining mane {d}.",
                       "en": f"Remaining means {d}. "}.get(lang, ""))
            if rows:
                s += "\n" + "\n".join(
                    f"• {r.get('name', '')} ({r.get('deadline', '—')})"
                    for r in rows[:8])
            return s
        if t == "my_tasks" and "remaining" in c:
            if lang == "bn":
                s = f"আপনার বাকি টাস্ক {c.get('remaining', 0)}টি, এর মধ্যে overdue {c.get('overdue', 0)}টি।"
            elif lang == "bl":
                s = f"Apnar baki task {c.get('remaining', 0)} ta, tar moddhe overdue {c.get('overdue', 0)} ta."
            else:
                s = f"You have {c.get('remaining', 0)} remaining tasks, {c.get('overdue', 0)} overdue."
            if rows:
                s += "\n" + "\n".join(
                    f"• {r.get('name', '')} ({r.get('deadline', '—')})"
                    for r in rows[:8])
            return s
        if t == "employee_count" and "employees" in c:
            if lang == "bn":
                return f"সক্রিয় কর্মচারী {c.get('employees', 0)} জন।"
            if lang == "bl":
                return f"Active employee {c.get('employees', 0)} jon."
            return f"There are {c.get('employees', 0)} active employees."
        if t == "leave_balance":
            emp_name = scope.get("employee")
            if rows:
                if lang == "bn":
                    s = f"{emp_name}-এর ছুটির ব্যালান্স ও বরাদ্দ:" if emp_name else "আপনার ছুটির ব্যালান্স ও বরাদ্দ:"
                elif lang == "bl":
                    s = f"{emp_name} er leave balance & allocation:" if emp_name else "Apnar leave balance & allocation:"
                else:
                    s = f"Leave balance & allocation for {emp_name}:" if emp_name else "Your leave balance & allocation:"
                lines = []
                for r in rows:
                    alloc = r.get("allocated", 0)
                    taken = r.get("taken", 0)
                    left = r.get("days_left", 0)
                    if alloc or taken:
                        if lang == "bn":
                            lines.append(f"• {r['type']}: বাকি {_num(left)} দিন (বরাদ্দ: {_num(alloc)}, নেওয়া: {_num(taken)})")
                        elif lang == "bl":
                            lines.append(f"• {r['type']}: baki {_num(left)} din (allocated: {_num(alloc)}, neya: {_num(taken)})")
                        else:
                            lines.append(f"• {r['type']}: {_num(left)} days remaining (allocated: {_num(alloc)}, taken: {_num(taken)})")
                    else:
                        lines.append(f"• {r['type']}: {_num(left)}")
                return s + "\n" + "\n".join(lines)
            if lang == "bn":
                return f"{emp_name}-এর কোনো validated ছুটির অ্যালোকেশন পাওয়া যায়নি।" if emp_name else "কোনো validated ছুটির অ্যালোকেশন পাওয়া যায়নি।"
            if lang == "bl":
                return f"{emp_name} er kono validated leave allocation paini." if emp_name else "Kono validated leave allocation paini."
            return f"No validated leave allocations found for {emp_name}." if emp_name else "No validated leave allocations found."
        if t == "sales_summary" and "orders" in c:
            if lang == "bn":
                return (f"{scope.get('period', '')}: {c.get('orders', 0)}টি "
                        f"অর্ডার, মোট {c.get('amount', 0)}।")
            if lang == "bl":
                return (f"{scope.get('period', '')}: {c.get('orders', 0)} ta "
                        f"order, total {c.get('amount', 0)}.")
            return (f"{scope.get('period', '')}: {c.get('orders', 0)} orders, "
                    f"total {c.get('amount', 0)}.")
        if t == "gl_summary":
            if lang == "bn":
                return (f"এই মাসে posted entry "
                        f"{c.get('posted_entries_this_month', 0)}টি, "
                        f"অনাদায়ী ইনভয়েস "
                        f"{c.get('unpaid_customer_invoices', 0)}টি।")
            if lang == "bl":
                return (f"Ei mashe posted entry "
                        f"{c.get('posted_entries_this_month', 0)} ta, "
                        f"unpaid invoice {c.get('unpaid_customer_invoices', 0)} ta.")
            return (f"This month: {c.get('posted_entries_this_month', 0)} "
                    f"posted entries, "
                    f"{c.get('unpaid_customer_invoices', 0)} unpaid "
                    f"customer invoices.")
        if t == "find_screen" and rows:
            if lang == "bn":
                return "মেনু পাথ:\n" + "\n".join(
                    f"• {r['menu']}" for r in rows)
            if lang == "bl":
                return "Menu path:\n" + "\n".join(
                    f"• {r['menu']}" for r in rows)
            return "Menu path:\n" + "\n".join(
                f"• {r['menu']}" for r in rows)
        if t == "revenue_summary" and "revenue" in c:
            comp = scope.get("company", "")
            comp_str = f"{comp}: " if comp else ""
            period = scope.get("period", "")
            rev = c.get("revenue", 0)
            exp = c.get("expense", 0)
            prof = c.get("profit", 0)
            entries = c.get("posted_entries", 0)
            if lang == "bn":
                return (f"{comp_str}মোট আয় ({period}) = {rev:,.2f}, "
                        f"মোট ব্যয় (খরচ) = {exp:,.2f}, "
                        f"নিট লাভ/ক্ষতি (Profit/Loss) = {prof:,.2f} "
                        f"({entries}টি posted entry থেকে; draft বাদ)।")
            if lang == "bl":
                return (f"{comp_str}Revenue ({period}) = {rev:,.2f}, "
                        f"Expense = {exp:,.2f}, "
                        f"Net Profit/Loss = {prof:,.2f} "
                        f"({entries} ta posted entry theke; draft bad).")
            return (f"{comp_str}Revenue ({period}) = {rev:,.2f}, "
                    f"Expenses = {exp:,.2f}, "
                    f"Net Profit/Loss = {prof:,.2f} "
                    f"from {entries} posted entries (drafts excluded)."
                    + (" [" + tool_result["note"] + "]"
                       if tool_result.get("note") else ""))
        if t == "receivable_summary" and "receivable" in c:
            if lang == "bn":
                return (f"{scope.get('company', '')}: পাওনা (receivable) "
                        f"{c.get('receivable', 0):,.2f} — "
                        f"{c.get('open_partners', 0)} জন পার্টনারের "
                        f"{c.get('open_items', c.get('open_partners', 0))} টি খোলা item।")
            if lang == "bl":
                return (f"{scope.get('company', '')}: receivable "
                        f"{c.get('receivable', 0):,.2f} — "
                        f"{c.get('open_partners', 0)} partner er open item.")
            return (f"{scope.get('company', '')}: receivable "
                    f"{c.get('receivable', 0):,.2f} — "
                    f"{c.get('open_items', c.get('open_partners', 0))} open "
                    f"items across {c.get('open_partners', 0)} partners.")
        if t == "payable_summary" and "payable" in c:
            if lang == "bn":
                return (f"{scope.get('company', '')}: দেনা (payable) "
                        f"{c.get('payable', 0):,.2f} — "
                        f"{c.get('open_partners', 0)} জন ভেন্ডরের খোলা item।")
            if lang == "bl":
                return (f"{scope.get('company', '')}: payable "
                        f"{c.get('payable', 0):,.2f} — {c.get('open_partners', 0)} vendor.")
            return (f"{scope.get('company', '')}: payable "
                    f"{c.get('payable', 0):,.2f} — open items across "
                    f"{c.get('open_partners', 0)} vendors.")
        if t == "employee_details" and rows:
            r = rows[0]
            if lang == "bn":
                return (f"{r.get('name', '—')} — বিভাগ: {r.get('department', '—')}, "
                        f"পদবি: {r.get('job', '—')}, ম্যানেজার: {r.get('manager', '—')}, "
                        f"ইমেইল: {r.get('work_email', '—')}, কোম্পানি: {r.get('company', '—')}")
            if lang == "bl":
                return (f"{r.get('name', '—')} — department: {r.get('department', '—')}, "
                        f"job: {r.get('job', '—')}, manager: {r.get('manager', '—')}, "
                        f"email: {r.get('work_email', '—')}, company: {r.get('company', '—')}")
            return (f"{r.get('name', '—')} — department: {r.get('department', '—')}, "
                    f"job title: {r.get('job', '—')}, manager: {r.get('manager', '—')}, "
                    f"email: {r.get('work_email', '—')}, company: {r.get('company', '—')}")
        if t == "employee_search":
            note = tool_result.get("note") or ""
            if rows:
                if lang == "bn":
                    head = f"{c.get('matches', len(rows))} জন কর্মচারী মিলেছে:"
                elif lang == "bl":
                    head = f"{c.get('matches', len(rows))} jon employee milleche:"
                else:
                    head = f"{c.get('matches', len(rows))} employees match:"
                lines = [f"{r.get('name', '')} ({r.get('department', '—')}"
                         f"{', ' + str(r.get('job')) if r.get('job') not in (None, '', '—') else ''})"
                         for r in rows]
                more = ""
                if tool_result.get("truncated"):
                    more = {"en": f"\n… showing first {len(rows)}.",
                            "bn": f"\n… প্রথম {len(rows)} জন দেখানো হলো।",
                            "bl": f"\n… prothom {len(rows)} jon dekhano holo."}[lang]
                return head + "\n" + "\n".join(
                    f"{i}. {x}" for i, x in enumerate(lines, 1)) + more
            if lang == "bn":
                return "আপনি দেখতে পারেন এমন কর্মচারীদের মধ্যে কোনো মিল নেই।" + (
                    f" ({note})" if note else "")
            if lang == "bl":
                return "Apni dekhte paren emon employee der moddhe kono match nai." + (
                    f" ({note})" if note else "")
            return "No matching accessible employees." + (
                f" ({note})" if note else "")
        if t == "list_companies" and rows:
            if lang == "bn":
                return ("আপনার অ্যাক্সেসযোগ্য কোম্পানি:\n" + "\n".join(
                    f"• {r['name']}" for r in rows))
            if lang == "bl":
                return ("Apnar access korar company gulo:\n" + "\n".join(
                    f"• {r['name']}" for r in rows))
            return "Companies you can access:\n" + "\n".join(
                f"• {r['name']}" for r in rows)
        if t == "company_details" and rows:
            r = rows[0]
            if lang == "bn":
                return (f"{r.get('name', '—')} — ওয়েবসাইট: {r.get('website', '—')}, "
                        f"ইমেইল: {r.get('email', '—')}, ফোন: {r.get('phone', '—')}")
            if lang == "bl":
                return (f"{r.get('name', '—')} — website: {r.get('website', '—')}, "
                        f"email: {r.get('email', '—')}, phone: {r.get('phone', '—')}")
            return (f"{r.get('name', '—')} — website: {r.get('website', '—')}, "
                    f"email: {r.get('email', '—')}, phone: {r.get('phone', '—')}")
        if not tool_result.get("tool") and facts and not force:
            return None  # fact paraphrase via LLM
        if tool_result.get("ok") is False:
            err = tool_result.get("error", "not available")
            return _ERRORS.get(err, {}).get(lang, err)
        return None

    # deterministic templates for the v3 tools (en / bn / Banglish)
    @api.model
    def _template_extra(self, lang, tr):
        t = tr.get("tool")
        c = tr.get("counts") or {}
        scope = tr.get("scope") or {}
        rows = tr.get("rows") or []
        note = tr.get("note")

        def T(en, bn, bl=None):
            return {"en": en, "bn": bn, "bl": bl or en}[lang]

        def money(v):
            try:
                return f"{float(v):,.2f}"
            except (TypeError, ValueError):
                return str(v)

        def bullets(lines, limit=8):
            if tr.get("full"):
                limit = 100
            shown = lines[:limit]
            out = "\n" + "\n".join("• " + x for x in shown)
            if len(lines) > limit or (tr.get("truncated") and not tr.get("full")):
                out += "\n" + T(
                    '… more available — ask for the "full list" to see all.',
                    '… আরও আছে — সব দেখতে "সম্পূর্ণ তালিকা" চান।',
                    '… aro ache — sob dekhte "full list" chan.')
            elif tr.get("truncated"):
                out += "\n" + T("… (showing the first 100)",
                                 "… (প্রথম ১০০টি দেখানো হলো)",
                                 "… (prothom 100 ta dekhano holo)")
            return out

        if t in ("unpaid_invoices", "overdue_invoices", "unpaid_bills") \
                and "count" in c:
            label = {
                "unpaid_invoices": T("unpaid customer invoices",
                                     "অনাদায়ী কাস্টমার ইনভয়েস",
                                     "unpaid customer invoice"),
                "overdue_invoices": T("overdue customer invoices",
                                      "মেয়াদোত্তীর্ণ কাস্টমার ইনভয়েস",
                                      "overdue customer invoice"),
                "unpaid_bills": T("unpaid vendor bills",
                                  "অনাদায়ী ভেন্ডর বিল",
                                  "unpaid vendor bill")}[t]
            who = scope.get("partner")
            suffix = (T(f" for {who}", f" ({who})", f" ({who})")
                      if who else "")
            if not c["count"]:
                return T(f"No {label}{suffix}.", f"কোনো {label} নেই{suffix}।",
                         f"Kono {label} nai{suffix}.")
            head = T(f"{c['count']} {label}{suffix}, total due "
                     f"{money(c.get('total_due', 0))}.",
                     f"{label}{suffix} {c['count']}টি, মোট বকেয়া "
                     f"{money(c.get('total_due', 0))}।",
                     f"{label}{suffix} {c['count']} ta, total due "
                     f"{money(c.get('total_due', 0))}.")
            lines = [f"{r.get('number')} — {r.get('customer')} "
                     f"({money(r.get('amount', 0))}, due {r.get('due')})"
                     for r in rows]
            more = (T(" (first 15 shown)", " (প্রথম ১৫টি দেখানো হলো)",
                      " (prothom 15 ta dekhano holo)")
                    if tr.get("truncated") else "")
            return head + more + bullets(lines, 15)

        if t == "invoice_lookup" and rows:
            lines = [f"{r['number']} — {r['partner']}: total "
                     f"{money(r['total'])}, open {money(r['open'])}, "
                     f"{r['payment_state']}, due {r['due']}" for r in rows]
            return T("Invoice details:", "ইনভয়েসের তথ্য:",
                     "Invoice er tothyo:") + bullets(lines)

        if t == "customer_list":
            total = c.get("total", len(rows))
            comp_name = scope.get("company", "")
            comp_str = f" [{comp_name}]" if comp_name else ""
            if not rows:
                return T("No customers found.", "কোনো কাস্টমার পাওয়া যায়নি।",
                         "Kono customer pawa jay ni.")
            head = T(
                f"Customer list{comp_str} (total {total}):",
                f"কাস্টমার তালিকা{comp_str} (মোট {total} জন):",
                f"Customer list{comp_str} (total {total} jon):"
            )
            lines = [f"{r['name']} — Phone: {r.get('phone', '—')}, Email: {r.get('email', '—')}" for r in rows]
            return head + bullets(lines, 15)

        if t == "attendance_today" and "present" in c:
            d_ = scope.get("date")
            if scope.get("employee"):
                emp_name = scope.get("employee")
                status = scope.get("status")
                if status == "present":
                    r = rows[0] if rows else {}
                    in_t = r.get("in", "")
                    out_t = r.get("out", "—")
                    return T(
                        f"{emp_name} is present today ({d_}). Check-in: {in_t}{f', out: {out_t}' if out_t != '—' else ''}.",
                        f"{emp_name} আজ ({d_}) উপস্থিত আছেন। চেক-ইন: {in_t}{f', চেক-আউট: {out_t}' if out_t != '—' else ''}।",
                        f"{emp_name} ajke ({d_}) present achen. Check-in: {in_t}{f', check-out: {out_t}' if out_t != '—' else ''}."
                    )
                elif status == "on_leave":
                    l_type = scope.get("leave_type") or "leave"
                    return T(
                        f"{emp_name} is on approved {l_type} today ({d_}).",
                        f"{emp_name} আজ ({d_}) ছুটিতে ({l_type}) আছেন।",
                        f"{emp_name} ajke ({d_}) chutite ({l_type}) achen."
                    )
                elif status == "open_earlier":
                    return T(
                        f"{emp_name} has an open attendance from an earlier day but has not checked in today ({d_}).",
                        f"{emp_name}-এর আগের দিনের হাজিরা এখনো খোলা রয়েছে, কিন্তু আজ ({d_}) চেক-ইন করেননি।",
                        f"{emp_name} er ager diner hajira ekhono open, kintu ajke ({d_}) check-in koren ni."
                    )
                elif status == "not_found" or c.get("found") == 0:
                    return T(
                        f"Employee '{emp_name}' not found.",
                        f"'{emp_name}' নামের কোনো কর্মচারী পাওয়া যায়নি।",
                        f"'{emp_name}' name kono employee pawa jay ni."
                    )
                else:  # absent
                    return T(
                        f"{emp_name} has not checked in today ({d_}) and is absent.",
                        f"{emp_name} আজ ({d_}) চেক-ইন করেননি (অনুপস্থিত)।",
                        f"{emp_name} ajke ({d_}) check-in koren ni (absent)."
                    )

            comp_name = scope.get("company", "")
            comp_str = f" [{comp_name}]" if comp_name else ""
            head = T(
                f"Today's attendance ({d_}){comp_str}: {c['present']} of "
                f"{c.get('employees', 0)} employees checked in today, "
                f"{c.get('checked_in_now', 0)} not checked out yet.",
                f"আজকের হাজিরা ({d_}){comp_str}: {c.get('employees', 0)} জনের "
                f"মধ্যে {c['present']} জন আজ চেক-ইন করেছেন, "
                f"{c.get('checked_in_now', 0)} জন এখনো চেক-আউট করেননি।",
                f"Ajker hajira ({d_}){comp_str}: {c.get('employees', 0)} jon er "
                f"moddhe {c['present']} jon ajke check-in korechen, "
                f"{c.get('checked_in_now', 0)} jon ekhono check-out koren ni.")
            lines = [f"{r['name']} ({r['in']}–{r['out']})" for r in rows]
            out = head + (bullets(lines) if lines else "")
            if c.get("open_earlier"):
                names = ", ".join(r["name"] for r in
                                  (tr.get("open_earlier_rows") or [])[:8])
                out += "\n\n" + T(
                    f"Note: {c['open_earlier']} more have an attendance still "
                    f"OPEN from an earlier day (check-out missing) and are not "
                    f"counted as present today: {names}.",
                    f"লক্ষ্য করুন: আরও {c['open_earlier']} জনের আগের দিনের "
                    f"হাজিরা এখনো খোলা (চেক-আউট নেই); তাঁদের আজ উপস্থিত "
                    f"গোনা হয়নি: {names}।",
                    f"Note: aro {c['open_earlier']} jon er ager diner hajira "
                    f"ekhono khola (check-out nai); tader ajke present gona "
                    f"hoy ni: {names}.")
            return out

        if t == "leave_today" and "on_leave" in c:
            d_ = scope.get("date")
            if scope.get("employee"):
                emp_name = scope.get("employee")
                if c.get("found") == 0:
                    return T(
                        f"Employee '{emp_name}' not found.",
                        f"'{emp_name}' নামের কোনো কর্মচারী পাওয়া যায়নি।",
                        f"'{emp_name}' name kono employee pawa jay ni."
                    )
                if c.get("on_leave"):
                    r = rows[0] if rows else {}
                    l_type = r.get("type", "Leave")
                    d_from = r.get("from", "")
                    d_to = r.get("to", "")
                    return T(
                        f"{emp_name} is on approved {l_type} today ({d_}) from {d_from} to {d_to}.",
                        f"{emp_name} আজ ({d_}) ছুটিতে আছেন ({l_type}, {d_from} থেকে {d_to})।",
                        f"{emp_name} ajke ({d_}) leave e achen ({l_type}, {d_from} theke {d_to})."
                    )
                else:
                    return T(
                        f"{emp_name} is not on leave today ({d_}).",
                        f"{emp_name} আজ ({d_}) ছুটিতে নেই।",
                        f"{emp_name} ajke ({d_}) chutite nei."
                    )
            else:
                on_cnt = c.get("on_leave", 0)
                if on_cnt == 0:
                    return T(
                        f"No employees are on leave today ({d_}).",
                        f"আজ ({d_}) কোনো কর্মচারী ছুটিতে নেই।",
                        f"Ajke ({d_}) kono employee leave e nei."
                    )
                head = T(
                    f"Employees on leave today ({d_}): {on_cnt} on approved leave.",
                    f"আজ ({d_}) মোট {on_cnt} জন কর্মচারী ছুটিতে আছেন:",
                    f"Ajke ({d_}) total {on_cnt} jon employee leave e achen:"
                )
                lines = [f"{r.get('employee', '')} ({r.get('department', '—')}) — {r.get('type', 'Leave')} ({r.get('from', '')} to {r.get('to', '')})" for r in rows]
                return head + (bullets(lines, 15) if lines else "")

        if t == "attendance_absent" and "absent" in c:
            head = T(
                f"Today ({scope.get('date')}): {c['absent']} absent, "
                f"{c.get('on_leave', 0)} on approved leave, "
                f"{c.get('present', 0)} present (of {c.get('employees', 0)}).",
                f"আজ ({scope.get('date')}): {c['absent']} জন অনুপস্থিত, "
                f"{c.get('on_leave', 0)} জন ছুটিতে, {c.get('present', 0)} জন "
                f"উপস্থিত (মোট {c.get('employees', 0)})।",
                f"Ajke ({scope.get('date')}): {c['absent']} jon absent, "
                f"{c.get('on_leave', 0)} jon chutite, {c.get('present', 0)} jon "
                f"present (total {c.get('employees', 0)}).")
            lines = [f"{r['name']} ({r.get('department', '—')})"
                     for r in rows]
            return head + (bullets(lines, 15) if lines else "")

        if t == "attendance_period":
            raw_period = scope.get("period", "this month")
            comp_name = scope.get("company", "")
            comp_str = f" [{comp_name}]" if comp_name else ""
            if raw_period in ("this month", "this_month", "month"):
                p_en, p_bn, p_bl = "this month", "চলতি মাস", "this month"
            else:
                p_en, p_bn, p_bl = raw_period, raw_period, raw_period

            if scope.get("employee"):
                emp_name = scope.get("employee")
                head = T(
                    f"Attendance of {emp_name} for {p_en}{comp_str}: {c.get('days_present', 0)} days present, total {c.get('total_hours', 0)} h (avg {c.get('avg_hours_per_day', 0)} h/day).",
                    f"{p_bn}{comp_str}-এ {emp_name}-এর হাজিরা: {c.get('days_present', 0)} দিন উপস্থিত, মোট {c.get('total_hours', 0)} ঘণ্টা (গড় {c.get('avg_hours_per_day', 0)} ঘণ্টা/দিন)।",
                    f"{p_bl}{comp_str} e {emp_name} er attendance: {c.get('days_present', 0)} din present, total {c.get('total_hours', 0)} ghonta (gor {c.get('avg_hours_per_day', 0)} ghonta/din)."
                )
                lines = [f"{r['date']}: {r['in']}–{r['out']} ({r['hours']} h)" for r in rows]
                return head + (bullets(lines) if lines else "")
            else:
                head = T(
                    f"Attendance record of {p_en}{comp_str}: {c.get('period_records', 0)} logs, {c.get('employees_present', 0)} of {c.get('company_employees', 0)} employees attended (total {c.get('total_hours', 0)} h worked).",
                    f"{p_bn}{comp_str}-এর হাজিরা রেকর্ড: মোট {c.get('period_records', 0)}টি এন্ট্রি, {c.get('company_employees', 0)} জনের মধ্যে {c.get('employees_present', 0)} জন উপস্থিত ছিলেন (মোট {c.get('total_hours', 0)} ঘণ্টা কাজ)।",
                    f"{p_bl}{comp_str} er attendance record: total {c.get('period_records', 0)} ta entry, {c.get('company_employees', 0)} joner moddhe {c.get('employees_present', 0)} jon attended (total {c.get('total_hours', 0)} ghonta kaaj)."
                )
                lines = [f"{r.get('employee', '')} ({r.get('date', '')}): {r['in']}–{r['out']} ({r.get('hours', 0)} h)" for r in rows]
                return head + (bullets(lines, 15) if lines else "")

        if t in ("attendance_me", "attendance_summary"):
            if t == "attendance_summary" and not rows:
                return T(f"No attendance record on {scope.get('date')}.",
                         f"{scope.get('date')} তারিখে কোনো হাজিরা নেই।",
                         f"{scope.get('date')} date e kono hajira nai.")
            if not rows:
                return T("No attendance records yet.",
                         "এখনো কোনো হাজিরা রেকর্ড নেই।",
                         "Ekhono kono hajira record nai.")
            lines = [f"{r.get('date')}: {r['in']}–{r['out']} "
                     f"({r.get('hours', 0)} h)" for r in rows]
            head = (T(f"Your attendance on {scope.get('date')} "
                      f"(total {c.get('hours', 0)} h):",
                      f"{scope.get('date')} তারিখে আপনার হাজিরা "
                      f"(মোট {c.get('hours', 0)} ঘণ্টা):",
                      f"{scope.get('date')} date e apnar hajira "
                      f"(total {c.get('hours', 0)} ghonta):")
                    if t == "attendance_summary"
                    else T("Your latest check-ins:", "আপনার সর্বশেষ হাজিরা:",
                           "Apnar sorboshesh hajira:"))
            return head + bullets(lines)

        if t == "query_data":
            from . import ai_query_spec as QS
            ds = QS.DATASETS.get(scope.get("dataset"), {})
            pl = ds.get("plural", ("records", "রেকর্ড", "record"))
            sing = ds.get("label", ("record", "রেকর্ড", "record"))
            lab = {"en": pl[0], "bn": pl[1], "bl": pl[2]}[lang]
            flt = scope.get("filters") or []
            fl = ("; ".join(flt)) if flt else ""
            fsuf = f" ({fl})" if fl else ""
            ign = scope.get("ignored") or []
            warn = ""
            if ign:
                warn = "\n" + T(
                    "Note: I could not apply: " + "; ".join(ign) + ".",
                    "লক্ষ্য করুন, এগুলো প্রয়োগ করা যায়নি: " + "; ".join(ign) + "।",
                    "Note: egulo apply kora jay ni: " + "; ".join(ign) + ".")
            total = c.get("total", 0)
            op = tr.get("op")
            if op == "count":
                return T(f"{total} {lab}{fsuf}.",
                         f"{lab}{fsuf}: মোট {total}টি।",
                         f"{lab}{fsuf}: total {total} ta.") + warn
            if op == "sum":
                return T(
                    f"Total {tr.get('sum_field')} of {total} {lab}{fsuf}: "
                    f"{money(c.get('sum', 0))}.",
                    f"{total}টি {lab}{fsuf}-এর মোট {tr.get('sum_field')}: "
                    f"{money(c.get('sum', 0))}।",
                    f"{total} ta {lab}{fsuf} er total {tr.get('sum_field')}: "
                    f"{money(c.get('sum', 0))}.") + (
                    ("\n" + str(tr["note"])) if tr.get("note") else "") + warn
            if op == "group":
                lines = [f"{r['group']}: {r['count']}"
                         + (f" ({money(r['sum'])})" if "sum" in r else "")
                         for r in rows]
                return T(f"{lab} by {tr.get('group_by')}{fsuf} — {total} in total:",
                         f"{tr.get('group_by')} অনুযায়ী {lab}{fsuf} — মোট {total}:",
                         f"{tr.get('group_by')} onujayi {lab}{fsuf} — total {total}:"
                         ) + bullets(lines, 100) + warn
            # list
            if not rows:
                return T(f"No {lab} found{fsuf}.",
                         f"কোনো {lab} পাওয়া যায়নি{fsuf}।",
                         f"Kono {lab} pawa jay ni{fsuf}.") + warn
            shown = len(rows)
            head = T(
                f"{total} {lab}{fsuf}" + (f", showing {shown}" if shown < total else "") + ":",
                f"{lab}{fsuf}: মোট {total}টি" + (f", দেখানো হচ্ছে {shown}টি" if shown < total else "") + ":",
                f"{lab}{fsuf}: total {total} ta" + (f", dekhano hocche {shown} ta" if shown < total else "") + ":")
            lines = []
            for i, r in enumerate(rows, 1):
                vals = [str(v) for v in r.values() if v not in ("", None)]
                lines.append(f"{i}. " + " · ".join(vals))
            more = ""
            if tr.get("truncated"):
                more = "\n" + (T('… ask for the "full list" to see more.',
                                 '… আরও দেখতে "সম্পূর্ণ তালিকা" চান।',
                                 '… aro dekhte "full list" chan.')
                               if not tr.get("full") else
                               T("… (list capped at 100)", "… (তালিকা ১০০-তে সীমিত)",
                                 "… (list 100 e limited)"))
            return head + "\n" + "\n".join(lines) + more + warn

        if t == "projects_summary":
            if not rows:
                return T("No accessible projects.",
                         "দেখার মতো কোনো প্রজেক্ট নেই।",
                         "Dekhar moto kono project nai.")
            lines = [f"{r['name']} — {r['manager']}, remaining "
                     f"{r['remaining']}, overdue {r['overdue']}"
                     for r in rows]
            return T(f"{c.get('projects', len(rows))} projects:",
                     f"মোট {c.get('projects', len(rows))}টি প্রজেক্ট:",
                     f"Total {c.get('projects', len(rows))} ta project:") \
                + bullets(lines, 15)

        if t == "inspect_project" and rows:
            r = rows[0]
            members = next((x.get("members_list") for x in rows
                            if "members_list" in x), "—")
            name = scope.get("project", "")
            return T(
                f"{name}: manager {r.get('manager', '—')}; "
                f"{r.get('start')} → {r.get('end')}; members: {members}. "
                f"Tasks: {c.get('total', 0)} total, {c.get('remaining', 0)} "
                f"remaining, {c.get('overdue', 0)} overdue, "
                f"{c.get('done', 0)} done.",
                f"{name}: ম্যানেজার {r.get('manager', '—')}; "
                f"{r.get('start')} → {r.get('end')}; সদস্য: {members}। "
                f"টাস্ক: মোট {c.get('total', 0)}, বাকি {c.get('remaining', 0)}, "
                f"overdue {c.get('overdue', 0)}, শেষ {c.get('done', 0)}।",
                f"{name}: manager {r.get('manager', '—')}; "
                f"{r.get('start')} → {r.get('end')}; member: {members}. "
                f"Task: total {c.get('total', 0)}, baki {c.get('remaining', 0)}, "
                f"overdue {c.get('overdue', 0)}, shesh {c.get('done', 0)}.")

        if t in ("employee_tasks", "my_team_tasks"):
            if note:
                return note
            who = scope.get("employee", "")
            head = T(f"{who + ': ' if who else ''}{c.get('remaining', 0)} "
                     f"remaining tasks ({c.get('overdue', 0)} overdue).",
                     f"{who + ': ' if who else ''}বাকি টাস্ক "
                     f"{c.get('remaining', 0)}টি (overdue "
                     f"{c.get('overdue', 0)}টি)।",
                     f"{who + ': ' if who else ''}baki task "
                     f"{c.get('remaining', 0)} ta (overdue "
                     f"{c.get('overdue', 0)} ta).")
            lines = [f"{r['name']} — {r.get('project', '')} "
                     f"({r.get('deadline', '—')})" for r in rows]
            return head + (bullets(lines) if lines else "")

        if t == "my_tickets" and "tickets" in c:
            head = T(f"You have {c['tickets']} helpdesk tickets.",
                     f"আপনার {c['tickets']}টি হেল্পডেস্ক টিকেট আছে।",
                     f"Apnar {c['tickets']} ta helpdesk ticket ache.")
            return head + bullets([r["name"] for r in rows])

        if t == "payslip_me":
            if not rows and not c.get("total_slips"):
                return T("No payslips found.", "কোনো পেস্লিপ পাওয়া যায়নি।",
                         "Kono payslip pawa jay nai.")
            is_mgr = scope.get("role") == "manager_summary"
            emp = scope.get("employee")
            period = scope.get("period", "")
            comp_name = scope.get("company", "")
            comp_str = f" [{comp_name}]" if comp_name else ""

            if is_mgr:
                head = T(
                    f"Payslip overview for {period}{comp_str}: total {c.get('total_slips', len(rows))} payslips ({c.get('draft', 0)} draft, {c.get('done', 0)} done), net total {money(c.get('total_net', 0))}.",
                    f"{period}{comp_str}-এর পেস্লিপ বিবরণ: মোট {c.get('total_slips', len(rows))}টি পেস্লিপ ({c.get('draft', 0)}টি ড্রাফট, {c.get('done', 0)}টি সম্পন্ন), মোট নেট {money(c.get('total_net', 0))}।",
                    f"{period}{comp_str} er payslip details: total {c.get('total_slips', len(rows))} ta payslip ({c.get('draft', 0)} ta draft, {c.get('done', 0)} ta done), total net {money(c.get('total_net', 0))}."
                )
                lines = [f"{r.get('employee', '')}: {r.get('period', '')} ({r.get('state', '')}) — net {money(r.get('net', 0))}" for r in rows]
                return head + (bullets(lines, 12) if lines else "")
            elif emp:
                head = T(f"Payslips for {emp} ({period}){comp_str}:",
                         f"{emp}-এর পেস্লিপ ({period}){comp_str}:",
                         f"{emp} er payslip ({period}){comp_str}:")
                lines = [f"{r['period']}: {r['state']}, net {money(r['net'])}" for r in rows]
                return head + bullets(lines, 10)
            else:
                lines = [f"{r['period']}: {r['state']}, net {money(r['net'])}"
                         for r in rows]
                return T(f"Your latest payslips{comp_str}:", f"আপনার সর্বশেষ পেস্লিপ{comp_str}:",
                         f"Apnar sorboshesh payslip{comp_str}:") + bullets(lines, 10)

        if t == "leave_me":
            if not rows:
                return T("No leave requests found.",
                         "কোনো ছুটির আবেদন পাওয়া যায়নি।",
                         "Kono chutir abedon pawa jay nai.")
            lines = [f"{r['type']} — {r['from']}, {r['days']} d, {r['state']}"
                     for r in rows]
            return T("Your recent leave requests:",
                     "আপনার সাম্প্রতিক ছুটির আবেদন:",
                     "Apnar recent chutir abedon:") + bullets(lines)

        if t == "crm_pipeline":
            if not c:
                return T("No open opportunities.", "কোনো ওপেন অপরচুনিটি নেই।",
                         "Kono open opportunity nai.")
            return T("CRM pipeline (opportunities per stage):",
                     "CRM পাইপলাইন (স্টেজ অনুযায়ী অপরচুনিটি):",
                     "CRM pipeline (stage onujayi opportunity):") + bullets(
                [f"{k}: {v}" for k, v in c.items()], 12)

        if t == "sales_pending":
            head = T(f"{c.get('quotations', 0)} open quotations.",
                     f"{c.get('quotations', 0)}টি ওপেন কোটেশন।",
                     f"{c.get('quotations', 0)} ta open quotation.")
            return head + (bullets(
                [f"{r['number']} — {r['customer']} ({money(r['amount'])})"
                 for r in rows]) if rows else "")

        if t == "sales_summary" and "orders" in c:
            comp_name = scope.get("company", "")
            comp_str = f" [{comp_name}]" if comp_name else ""
            p = scope.get("period", "")
            orders = c.get("orders", 0)
            amt = money(c.get("amount", 0))
            if p.startswith("today"):
                p_en, p_bn, p_bl = "Today's", "আজকের", "Ajker"
            elif p.startswith("this week"):
                p_en, p_bn, p_bl = "This week's", "চলতি সপ্তাহের", "Ei soptahir"
            elif p.startswith("this month"):
                p_en, p_bn, p_bl = "This month's", "চলতি মাসের", "Ei masher"
            else:
                p_en, p_bn, p_bl = f"{p}'s", f"{p}-এর", f"{p} er"
            return T(
                f"{p_en} sales{comp_str}: {orders} confirmed orders, total {amt}.",
                f"{p_bn} বিক্রয়{comp_str}: মোট {orders}টি অর্ডার, সর্বমোট {amt}।",
                f"{p_bl} sales{comp_str}: total {orders} ta order, total {amt}."
            )

        if t == "employee_me" and rows:
            r = rows[0]
            return (f"{r.get('name')} — {r.get('department')}, "
                    f"{r.get('job')}, {T('manager', 'ম্যানেজার', 'manager')} "
                    f"{r.get('manager')}")
        return None

    @api.model
    def _generic_template(self, lang, tr):
        """Last-resort readable rendering of ANY tool result (never
        invents anything: it only prints the tool's own fields)."""
        if not isinstance(tr, dict) or not tr.get("tool"):
            return None
        counts = tr.get("counts") or {}
        rows = tr.get("rows") or []
        parts = []
        if counts:
            parts.append(", ".join(f"{k}: {v}" for k, v in counts.items()))
        if tr.get("note"):
            parts.append(str(tr["note"]))
        head = ". ".join(parts) or tr["tool"].replace("_", " ")
        lines = ["• " + " · ".join(
            str(v) for v in list(r.values())[:4] if v not in (None, ""))
            for r in rows[:8] if isinstance(r, dict)]
        return head + ("\n" + "\n".join(lines) if lines else "")

    @api.model
    def _resolve_answer(self, tool_result, conv, lang):
        state = tool_result.get("resolve")
        options = tool_result.get("options") or []
        tool = tool_result.get("tool")
        is_employee = tool == "employee_details"
        if state == "company_not_allowed":
            if lang == "bn":
                return ("এই নামের কোম্পানি আপনার অ্যাক্সেসযোগ্য তালিকায় নেই — "
                        "অন্য নাম দিন বা বর্তমান কোম্পানি দেখুন।")
            if lang == "bl":
                return ("Ei company apnar access e nai — onno name din "
                        "ba current company dekhun.")
            return ("That company is not among your allowed companies — "
                    "try another name or the current company.")
        if state == "ambiguous_company":
            if lang == "bn":
                return "একাধিক কোম্পানি মিলেছে — পুরো নাম দিন।"
            return "Several companies match — give the full name."
        if state == "not_found_in_allowed":
            if lang == "bn":
                return ("আপনার অনুমোদিত কোম্পানির মধ্যে এই নামে কোনো কোম্পানি "
                        "পাওয়া যায়নি।")
            if lang == "bl":
                return ("Apnar allowed company gulor moddhe ei name e kono "
                        "company paoa jay nai.")
            return ("No company with that name among the companies you "
                    "can access.")
        if state == "ambiguous":
            if lang == "bn":
                return "একাধিক কোম্পানি মিলেছে — আরও নির্দিষ্ট নাম দিন।"
            return "Several companies match — please be more specific."
        if state == "not_found":
            if is_employee:
                if lang == "bn":
                    return ("আপনি যেগুলো দেখতে পারেন সেগুলোর মধ্যে এই নামের "
                            "কোনো কর্মচারী পাওয়া যায়নি।")
                if lang == "bl":
                    return ("Apni jegulo dekhte paren segulor moddhe ei name "
                            "er kono employee paoa jay nai.")
                return ("No accessible employee record matches that name.")
            if lang == "bn":
                return "এই নামে কোনো প্রজেক্ট পাওয়া যায়নি — নাম বা ID আবার দিন।"
            if lang == "bl":
                return "Ei name e kono project paoa jay nai — name ba ID abar din."
            return "No project found with that name — try the name or ID again."
        if state == "too_many":
            if lang == "bn":
                return "অনেক প্রজেক্ট মিলেছে — আরও নির্দিষ্ট নাম লিখুন।"
            if lang == "bl":
                return "Onek project milleche — aro specific name likhun."
            return "Too many matches — please narrow the name down."
        if state == "no_ref":
            if lang == "bn":
                return "কোন প্রজেক্ট? নাম বা ID লিখুন (যেমন: project 27)।"
            if lang == "bl":
                return "Kon project? Name ba ID likhun (jemon: project 27)."
            return "Which project? Give a name or ID (e.g. project 27)."
        if is_employee:
            if lang == "bn":
                return "কোন কর্মচারী? নাম লিখুন (যেমন: employee Shafi)।"
            if lang == "bl":
                return "Kon employee? Name likhun (jemon: employee Shafi)."
            return "Which employee? Give a name (e.g. employee Shafi)."
        if options:
            model = {"employee_details": "hr.employee",
                     "employee_search": "hr.employee"}.get(
                tool_result.get("tool"), "project.project")
            conv.write({"pending_choice": json.dumps(
                {"tool": tool_result.get("tool", "project_tasks"),
                 "model": model,
                 "task_filter": "remaining",
                 "again": "Please pick a number.",
                 "options": options}, ensure_ascii=False)})
            noun = "employee" if is_employee else "project"
            noun_bn = "কর্মচারী" if is_employee else "প্রজেক্ট"
            if lang == "bn":
                head = f"একাধিক {noun_bn} মিলেছে — কোনটি?"
            elif lang == "bl":
                head = f"Onek {noun} milleche — kon ta?"
            else:
                head = f"Several {noun}s match — which one?"
            return head + "\n" + "\n".join(
                f"{i + 1}. {o['name']}" for i, o in enumerate(options))
        return "Could not resolve that reference."

    @api.model
    def _greeting_answer(self, lang):
        if lang == "bn":
            return ("আমি UniERP AI Assistant — আপনার প্রজেক্ট, টাস্ক, হাজিরা, "
                    "ছুটি, সেলস বা সিস্টেম ব্যবহার নিয়ে জিজ্ঞেস করুন।")
        if lang == "bl":
            return ("Ami UniERP AI Assistant — apnar project, task, hajira, "
                    "chuti, sales ba system bepare jiggesh korun.")
        return ("I am the UniERP AI Assistant — ask me about your projects, "
                "tasks, attendance, leave, sales or how to use the system.")

    # number validation: every number in the LLM answer must exist in the
    # tool result (or be a list index / small ordinal). Compared NUMERICALLY
    # so formatting differences are fine — 99000 vs 99000.0, "1,234,567.50"
    # vs 1234567.5, Bangla digits — while an invented figure is still caught.
    @staticmethod
    def _numbers_valid(answer, tool_result):
        def nums(text):
            text = re.sub(r"(?<=\d),(?=\d{3}\b)", "", text or "")
            out = []
            for tok in re.findall(r"\d+(?:\.\d+)?", text):
                try:
                    out.append(float(tok))
                except ValueError:
                    pass
            return out

        allowed = nums(json.dumps(tool_result, default=str))
        allowed += [float(i) for i in range(1, 9)]  # list ordinals
        for v in nums(answer):
            if not any(abs(v - f) < 0.005 or abs(v - round(f)) < 0.005
                       or abs(v - round(f, 1)) < 0.005 for f in allowed):
                return False
        return True

    # ── LLM narration (guarded, number-validated upstream) ────────────
    @api.model
    def _compose_answer(self, user_message, lang, tool_result, facts,
                        history):
        ICP = self.env["ir.config_parameter"].sudo()
        cap = int(ICP.get_param("usl_chatbot.data_cap", "2000") or 2000)
        messages = [{"role": "system",
                     "content": SYSTEM_PROMPT + _LANG_DIRECTIVE[lang]}]
        if facts:
            ftxt = "\n".join(
                f"[{f.title}] ({f.menu_path or ''})\n"
                f"{f.answer_en if lang != 'bn' else (f.answer_bn or f.answer_en)}"
                for f in facts)
            messages.append({
                "role": "system",
                "content": "FACTS (curated UniERP knowledge — use these, "
                           "do not invent):\n" + ftxt[:cap]})
        if tool_result is not None:
            messages.append({
                "role": "system",
                "content": "DATA (the ONLY authoritative numbers for THIS "
                           "question — ignore anything else):\n"
                           + json.dumps(tool_result, default=str)[:cap],
            })
            # entity ref survives tool turns without replaying stale data
            messages.append({
                "role": "user", "content": user_message})
        else:
            for h in (history or [])[-2:]:
                messages.append({"role": h.get("role", "user"),
                                 "content": str(h.get("content", ""))[:300]})
            messages.append({
                "role": "user", "content": user_message})
        try:
            Llm = self.env["usl_chatbot.llm_client"]
            budget = Llm._config()["timeout"]
            answer = Llm.chat(messages, options={"temperature": 0.2},
                              timeout=budget)
            if self._is_degenerate(answer) or self._is_word_salad(answer):
                _logger.info("usl_chatbot: degenerate answer, retrying")
                retry = Llm.chat(messages, options={
                    "temperature": 0.45,
                    "repeat_penalty": 1.35,
                    "frequency_penalty": 0.9,
                    "presence_penalty": 0.5,
                }, timeout=budget)
                answer = (retry
                          if not (self._is_degenerate(retry)
                                  or self._is_word_salad(retry))
                          else self._truncate_loop(answer))
            return self._strip_internals(answer)
        except LlmError as exc:
            return str(exc)

    @api.model
    def _detect_lang(self, user_message):
        """Deterministic reply-language pick: bn / bl (Banglish) / en."""
        text = user_message or ""
        if _BN_CHAR.search(text):
            return "bn"
        if _BANGLISH_WORDS.search(text):
            return "bl"
        return "en"

    @staticmethod
    def _fallback_answer(tool_result):
        """Deterministic last-resort reply: the tool's own numbers and
        names, no LLM phrasing. Returns None when there is nothing
        structured to summarise (knowledge questions never land here)."""
        if not tool_result:
            return None
        # ai_tools wraps EVERY result as {"tool", "ok", "data"} (or
        # {"tool", "ok", "error"}): the numbers live in ["data"] — a
        # dict, or a bare list of rows for sales_pending/employee_search.
        data = tool_result.get("data")
        bits = []
        items = None
        if isinstance(data, dict):
            for key in ("open_count", "overdue_count", "present_count",
                        "absent_count", "total_employees", "pending_count",
                        "count", "total_amount"):
                if key in data:
                    bits.append(f"{key.replace('_', ' ')}: "
                                f"{data[key]}")
            # List keys the tools ACTUALLY emit ("employees"/"rows"/
            # "lines" match no tool payload).
            for list_key in ("tasks", "tickets", "recent", "slips",
                             "sample", "present_employees"):
                if isinstance(data.get(list_key), list):
                    items = data[list_key]
                    break
        elif isinstance(data, list):
            items = data
        if items:
            labels = []
            for i in items[:6]:
                if isinstance(i, dict):
                    label = (i.get("name") or i.get("number")
                             or i.get("customer") or i.get("period")
                             or i.get("type"))
                elif isinstance(i, str):
                    label = i  # present_employees / sample are name lists
                else:
                    label = None
                if label:
                    labels.append(str(label))
            if labels:
                bits.append("items: " + ", ".join(labels))
        return " · ".join(bits) if bits else None

    @staticmethod
    def _strip_internals(text):
        """Never show the user the DATA block or tool JSON — the system
        prompt forbids revealing internals; this enforces it even when
        the model half-quotes the block it was grounded on."""
        if not text:
            return text
        # Only STRUCTURAL leak markers count: the tool-JSON prefix and
        # the grounding-system-message header. The prose phrase "data
        # block" is the model echoing the prompt's own rule wording
        # ("Use ONLY the DATA block provided"), not a leak — cutting
        # there destroyed legitimate answers. Cut at the EARLIEST
        # marker position, not the first in list order.
        cut_at = min((i for i in (text.find('{"tool"'),
                                  text.find('DATA ('))
                      if i >= 0), default=-1)
        # cut_at == 0 (leak at the very start) or a prefix that strips
        # to nothing must NOT fall through to the raw text — that is
        # the whole-answer leak this guard exists to block. Return "";
        # the caller swaps in the tool-data fallback.
        if cut_at >= 0:
            cut = text[:cut_at].rstrip(" ,;:-–—.")
            return (cut + ".") if cut else ""
        return text

    @staticmethod
    def _norm_words(text):
        """Lowercased, punctuation-stripped words (Bangla danda too)."""
        return [w for w in (t.strip(".,;:!?()\"'—–-।").lower()
                            for t in text.split()) if w]

    @classmethod
    def _loop_ngram(cls, text, min_repeat=3, min_share=0.4):
        """The n-gram (n=4 then 3) that repeats `min_repeat`+ times AND
        covers at least `min_share` of the text. The share rule keeps
        legitimate parallel-structure answers (a phrase used thrice in
        a 100-word answer) out, while a true loop — the same chunk
        recycling through most of the output — always dominates."""
        words = cls._norm_words(text)
        if not words:
            return None
        for n in (4, 3):
            counts = {}
            for i in range(len(words) - n + 1):
                key = tuple(words[i:i + n])
                counts[key] = counts.get(key, 0) + 1
            for key, count in counts.items():
                if count >= min_repeat and (count * n) / len(words) >= min_share:
                    return key, n
        return None

    @classmethod
    def _is_degenerate(cls, text):
        """True when a 3-4 word chunk repeats 3+ times (punctuation and
        connector words ignored) — the signature of a no-think loop."""
        return bool(text) and cls._loop_ngram(text or "") is not None

    @classmethod
    def _is_word_salad(cls, text):
        """qwen3's other no-think failure: a heap of the same few Banglish
        connector words. Normal answers keep >45% unique tokens."""
        words = cls._norm_words(text or "")
        if len(words) < 15:
            return False
        return len(set(words)) / len(words) < 0.45

    @classmethod
    def _truncate_loop(cls, text):
        """Cut the answer at the SECOND occurrence of the loop n-gram.
        Uses the SAME key detection found, and maps the normalized-word
        index back to the RAW token index (normalization drops
        punctuation-only tokens, so the two lists can drift)."""
        found = cls._loop_ngram(text)
        if not found:
            return text
        key, n = found
        toks = [(i, w) for i, t in enumerate(text.split())
                for w in [t.strip(".,;:!?()\"'—–-।").lower()] if w]
        seen = 0
        for j in range(len(toks) - n + 1):
            if tuple(w for _, w in toks[j:j + n]) == key:
                seen += 1
                if seen == 2:
                    raw_idx = toks[j][0]
                    cut = " ".join(text.split()[:raw_idx]).rstrip(" ,;:-–—.")
                    return (cut + ".") if cut else text
        return text
