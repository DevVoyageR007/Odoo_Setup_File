# usl_chatbot v4 — UniERP AI Assistant

## v4 in one page (read this first)

**What the production transcript showed, and why**

| Symptom (user's screenshots) | Root cause | v4 fix |
|---|---|---|
| "todays attendance record" → *33 of 47*, "who is present" → *38 of 47*, with check-ins at 23:00/23:04/23:59 "today" | v3 counted attendance rows **still open from earlier days** as present today (`check_out >= start OR check_out = False`), and `attendance_period("today")` used a different definition than `attendance_today` | present = a check-in **inside today's window** only; rows left open from earlier days are reported separately (`open_earlier`); a single-day `attendance_period` now delegates to `attendance_today` → one number everywhere |
| "all present employee list?" → 8 names, no hint there are more | template cut lists at 8, tools at 15 rows, "all" was not understood | `args.detail=all` / words *all, full, list, sob, সব, তালিকা* → tools run with `usl_full` (cap 100, rendered by code, zero LLM tokens); when a list is cut the answer says how to get the rest |
| "all employee list" → "No matching accessible employees (nothing to search)" | no tool could list employees; `employee_search` required a name/department | `employee_search` with no args lists everyone; new **dynamic query layer** answers this and every similar list/count/group question |
| every new phrasing needed a new tool | architecture: one hard-coded tool per question shape | **dynamic query layer** (below) |

**Dynamic query layer** (`ai_query_spec.py`, `ai_query.py`)

The planner may answer with `intent=query` and a *declarative* spec instead of a tool name:

    {"dataset":"employee","op":"list","filters":[{"field":"department","cmp":"contains","value":"QA"}],"limit":"all"}

Datasets: employee, attendance, leave, task, project, invoice, bill, sale_order, lead, ticket, customer
(skipped automatically when a model/field is not installed). Ops: list · count · sum · group.
Safe by construction: the LLM only picks whitelisted dataset/field/operator **names**; values are
coerced per field type (numbers like `50k`/`1 lakh`, dates like `this_month`/`October`, selection
synonyms like *unpaid → not_paid+partial*); text values must literally occur in the user's message;
a filter that cannot be honoured is **reported in the answer, never silently applied**; execution is
plain ORM `search` as the calling user (no sudo, no SQL, no raw domains, no writes); salary/wage,
bank, ID/passport, birthday and private contact fields are not in the catalogue (asserted by tests).
Fixed tools stay in charge where a business definition matters (attendance, tasks remaining,
invoices due, sales, payslip, leave).

**Natural wording** (`usl_chatbot.answer_style`, default `natural`)

Numbers and lists always come from code. The LLM may only reword the **first line** into a friendlier
sentence; the reword is accepted only if it keeps every count/amount, adds no number and no new
capitalised name, uses the right script, and is not degenerate — otherwise the deterministic line is
used. `template` = never call the LLM for wording (fastest, 0 extra calls). `narrate_mode=llm` is the
older full-narration mode.

**New / changed parameters**

| Key | Default | |
|---|---|---|
| `usl_chatbot.answer_style` | `natural` | `template` skips the extra LLM wording call |
| `usl_chatbot.use_llm_planner` | `1` | `0` = regex fallback only |
| `usl_chatbot.planner_model` | empty | e.g. `qwen3:4b` for planning only |
| `usl_chatbot.ollama_num_ctx` | `4096` | planner prompt is now ~2.2k tokens |

**Verify**

    python3 scripts/offline_check.py          # 42 checks: planner, query path, lists, attendance, wording guard
    python3 scripts/offline_query_check.py    # 22 checks: spec, coercion, executor on a fake ORM
    odoo-bin -d <testdb> --test-tags /usl_chatbot --stop-after-init   # real ORM (v2+v3+v4 tests)
    odoo-bin shell: run scripts/eval_chatbot.py                       # real model accuracy

**Not verified here (no Odoo/Ollama in the sandbox):** the real ORM paths, `tests/test_chatbot_v*.py`,
and qwen3's accuracy at emitting query specs (expect weaker results for multi-filter / cross-dataset
questions on 1.7B; use `planner_model` and the eval corpus to measure).

---

## (previous notes) v3

## 1. Why v2 only answered the buttons (root-cause analysis)

Verified from source, not guessed.

| # | Finding | Where | Effect |
|---|---------|-------|--------|
| 1 | **Routing was 20 hand-written regexes.** The 3 chips, the 25-question unit-test corpus and the 30-question eval corpus all use phrasings the regexes were written for → "90 %+" on the corpus, but on 30 fresh free-text questions only **6/30 routed correctly** (9 wrong tool, 7 refused, 8 "could not find"). The test set was the training set. | `_INTENTS`, `tests/`, `eval_chatbot.py` | Chips work, typing doesn't |
| 2 | **Scope guard ran BEFORE routing and demanded ERP vocabulary** → "how many days off do I still have", "show me my work hours", "bills we have to pay" were refused as off-topic. | `handle_message` | In-scope questions refused |
| 3 | **Silent mis-routes to finance**: "who is absent today" and "what is my salary this month" matched the weak word *today / this month* → `revenue_summary`. | `_INTENTS["revenue_summary"]` | Confident wrong answers |
| 4 | **Project named without the word "project" → `my_tasks`**: "ERP Development e koyta task baki?" returned the *caller's own* tasks. This is the "koyta remaining" bug. | `_route`: `winners = ["my_tasks"]` | Wrong remaining counts |
| 5 | **Attendance crash**: `a.check_in[11:16]` slices a `datetime` (Odoo 19 returns objects, not strings) → `TypeError` the moment one attendance row exists → "information source unavailable". Also: present = users only (employees without a user ignored), capped at 50 rows. | `tool_attendance_*` | Attendance answers fail/wrong |
| 6 | **Unpaid invoices: count = `len(rows)` (max 15)**; total = first 15 `amount_total`. 100 unpaid invoices were reported as "15". | `tool_unpaid_invoices` | Wrong accounting numbers |
| 7 | **Sales summary counted every state** (drafts, cancelled quotations) over rolling 24 h/7 d/30 d windows labelled "today/week/month"; no currency conversion. | `tool_sales_summary` | Wrong sales numbers |
| 8 | "today" used the **server** date (BD is UTC+6 → wrong for 6 h/day); `datetime.now().isoformat()` compared with UTC deadlines. | tools | Edge-of-day errors |
| 9 | Dead ends in English only ("I could not find that in UniERP yet."). | `_answer` | Bangla users get English |
| 10 | The UI `context` parameter exists server-side but the widget never sends it. | `ai_chat_menu.js` | (not changed — see §6) |

## 2. v3 architecture

```
user message
   └─► LLM planner  (Ollama structured output = JSON schema, temp 0)
         {intent, function, args, fact, ask}
   └─► parse_plan()  whitelist · enum · hallucination guard (names must
                     occur in the message) · coherence repair      [code]
   └─► intent
        function_call → ONE read-only tool, as the caller (ACLs apply)
                        → answer: template (default) | LLM narration of DATA
        response      → curated fact (deterministic text)
        question      → canned clarification (project/employee/…)
        greeting      → canned
        out_of_scope  → canned refusal (rescued only by a STRONG legacy match)
   (planner off / Ollama down / unusable JSON → v2 regex pipeline, unchanged)
```

The planner **never writes user-visible prose**: with a 1.7 B model the worst
case is "picked the wrong whitelisted tool", never an invented fact, and
prompt injection has no write/exfiltration surface.

Your sketch — *prompt + function data → LLM → JSON → system → output* — is
implemented as above. The "function data → LLM → response" leg is
`narrate_mode=llm`; the default (`auto`) uses deterministic templates first
because qwen3-1.7B garbles Bangla/Banglish and invents numbers (the v2
audit's own finding). Numbers in any LLM narration are verified numerically
against the tool data; a mismatch falls back to the template.

## 3. Files

| File | Change |
|------|--------|
| `models/ai_planner.py` | **new** — tool catalogue, prompt + few-shot, JSON schema, `parse_plan`, grounding, fact ranking, canned bilingual text. Pure Python. |
| `models/ai_chat_orchestrator.py` | planner path (`_plan/_run_plan/_exec`), v2 path kept as fallback, templates for all tools, numeric `_numbers_valid`, narrate modes, router fix for #4 |
| `models/ai_tools.py` | fixes #5–#8; new tools `attendance_absent`, `overdue_invoices`, `unpaid_bills`, `invoice_lookup`, `employee_tasks`; explicit-argument resolvers (`ref=`) |
| `models/llm_client.py` | `num_ctx` 4096 (param), `model=` override, `warmup()` |
| `controllers/main.py` | `/ai/warmup` |
| `static/src/*` | warm-up on first open, 4 more example chips, "type freely" greeting |
| `data/ai_chat_facts.xml` | +8 facts (capabilities, definitions, how-tos) |
| `tests/test_chatbot_v3.py`, `scripts/offline_check.py`, `scripts/eval_chatbot.py` | tests; offline harness; held-out eval corpus |

## 4. System parameters (Settings → Technical → System Parameters)

| Key | Default | Meaning |
|-----|---------|---------|
| `usl_chatbot.use_llm_planner` | `1` | `0` = old regex pipeline only (kill switch) |
| `usl_chatbot.narrate_mode` | `auto` | `auto` template-first · `template` never narrate · `llm` LLM narrates every answer (numbers verified) |
| `usl_chatbot.ollama_model` | `qwen3:0.6b` code default (yours: `qwen3:1.7b`) | answer + planner model |
| `usl_chatbot.planner_model` | empty | optional larger model for the planner only (e.g. `qwen3:4b`) |
| `usl_chatbot.ollama_num_ctx` | `4096` | must hold the ~1.9k-token planner prompt |
| `usl_chatbot.ollama_timeout` | `60` (yours: 150) | seconds |
| `usl_chatbot.data_cap` | `2000` | max DATA chars in narration prompts |

## 5. Deploy & verify

1. Replace `custom_addons/usl_chatbot`, then `odoo-bin -u usl_chatbot -d <db>` and restart (JS/XML changed — hard-refresh the browser).
2. `ollama pull qwen3:1.7b`; after the first question `ollama ps` should show context 4096. The **first** planner call evaluates the whole ~1.9 k-token prompt (slow on CPU, ~10–30 s); later calls reuse Ollama's prompt cache because the system prompt is byte-identical. `/ai/warmup` pays that cost when the panel is opened.
3. Tests: `odoo-bin -d <testdb> --test-tags /usl_chatbot --stop-after-init`.
4. **Measure the real model**, in `odoo-bin shell`:
   `env = env(user=2)` … run `scripts/eval_chatbot.py` (replace "ERP Development" with a real project). The held-out block at the bottom is the number to trust. If planner accuracy is below ~85 %, set `usl_chatbot.planner_model=qwen3:4b`.
5. Debug a bad answer: server log lines `usl_chatbot plan: intent=… function=… args=[…]` show exactly what the planner decided.

## 6. Not verified here / known limits

* Written without access to your Odoo/Ollama: the pure logic is verified by `scripts/offline_check.py` (21 checks, scripted LLM, fake tools) and syntax checks; **ORM calls and `tests/test_chatbot_v3.py` have not been executed** — run them (step 3). Items worth a glance on the live DB: `hr.leave.date_from/date_to`, `account.move.amount_residual_signed/invoice_date_due`, `project.task.state` values (taken from your `ai_tools` docstring), `sale.order` currency conversion.
* qwen3-1.7B planner accuracy is **unmeasured** until you run step 4.
* One tool per question (no chains such as "manager of the project with most overdue tasks") — deliberately, for latency/accuracy on CPU.
* `leave_balance` still uses allocation − taken (ignores expiry/unlimited types); the UI `context` (current record) is still not sent by the widget.
* Add a tool: write `tool_x` in `ai_tools.py` → add to `registry()` → add a `Tool(...)` line in `ai_planner.TOOLS` → add a template in `_template_extra` (or rely on the generic renderer).
