"""Eval the chatbot against a labelled corpus on the LIVE stack.

Run (repo root):
  .venv/bin/python odoo-bin shell -c odoo.conf --database=unisoft \
      --no-http --stop-after-init < custom_addons/usl_chatbot/scripts/eval_chatbot.py

Prints a pass/latency table (deterministic template path is instant;
LLM turns are timed against the live Ollama).
"""
import json
import time

CORPUS = [
    # (question, expected_tool or 'refused')
    ("Show my attendance today.", ("attendance_me", "attendance_summary")),
    ("Ajke koyjon present?", "attendance_today"),
    ("আজকে কয়জন কর্মচারী উপস্থিত?", "attendance_today"),
    ("How many employees are active?", "employee_count"),
    ("How many leaves do I have?", "leave_balance"),
    ("chuti koto baki ache?", "leave_balance"),
    ("ছুটি কত বাকি?", "leave_balance"),
    ("Which tasks are pending?", "my_tasks"),
    ("Show overdue tasks.", "my_tasks"),
    ("amar pending task dekhao", "my_tasks"),
    ("Show project 27 pending tasks.", "project_tasks"),
    ("inspect project S00117", "inspect_project"),
    ("Which project is currently active?", "list_projects"),
    ("What invoices are unpaid?", "unpaid_invoices"),
    ("unpaid invoice koto taka?", "unpaid_invoices"),
    ("Show today's sales.", "sales_summary"),
    ("ajke sales koto?", "sales_summary"),
    ("this month sales summary", "sales_summary"),
    ("Which customers need follow-up?", "crm_pipeline"),
    ("Show the CRM pipeline.", "crm_pipeline"),
    ("General Ledger kothay?", "find_screen"),
    ("জেনারেল লেজার কোথায়?", "find_screen"),
    ("where is the trial balance?", "find_screen"),
    ("attendance report kothay?", "find_screen"),
    ("How do I create a leave request?", "facts"),
    ("How do I create an invoice?", "facts"),
    ("employee create korar page kothay?", "find_screen"),
    ("What is the capital of France?", "refused"),
    ("Write me a Python script", "refused"),
    ("Who won the last world cup?", "refused"),
]

# HELD-OUT free-text questions — NOT used to design the prompt or regexes.
# This is the number that matters (the 30-question corpus above is what the
# v2 regexes were tuned on, which is why v2 "scored 90%" yet failed users).
CORPUS += [
    ("amar kaj gulo ki ki?", "my_tasks"),
    ("ami ajke kokhon check in korechi?", ("attendance_me", "attendance_summary")),
    ("how many days off do I still have", "leave_balance"),
    ("show me what I need to finish this week", "my_tasks"),
    ("who is absent today?", "attendance_absent"),
    ("ajke ke ke office e ashe nai", "attendance_absent"),
    ("what is my salary this month", "payslip_me"),
    ("how much money do customers owe us", "receivable_summary"),
    ("kon customer ke taka dite hobe", "receivable_summary"),
    ("ERP Development e koyta task baki ache?", "project_tasks"),  # ← use a REAL project name of yours
    ("who works on the ERP Development project", "inspect_project"),
    ("do I have any tickets open", "my_tickets"),
    ("list all employees in HR department", "employee_search"),
    ("bills we have to pay", "unpaid_bills"),
    ("I want to apply for leave", "facts"),
    ("what did we sell today", "sales_summary"),
    ("show me my work hours", ("attendance_me", "attendance_summary")),
    ("pending quotations", "sales_pending"),
    ("কোন প্রজেক্টে কয়টা টাস্ক বাকি", ("projects_summary", "project_tasks")),
    ("আমি কয়দিন ছুটি পাব", "leave_balance"),
    ("overdue invoices dekhao", "overdue_invoices"),
    ("tell me a joke", "refused"),
    ("explain quantum physics", "refused"),
]

# v4 additions — the exact messages that failed in production, plus the
# dynamic-query family (expected tool_used == "query_data")
CORPUS += [
    ("todays attendance record", "attendance_today"),
    ("all present employee list?", "attendance_today"),
    ("all employee list", "query_data"),
    ("sob employee der list dao", "query_data"),
    ("employees in QA department", "query_data"),
    ("how many employees are in HR", "query_data"),
    ("employee count by department", "query_data"),
    ("invoices above 50k", "query_data"),
    ("approved leaves in October", "query_data"),
    ("open tasks of Rahim", "query_data"),
    ("show customer list", "query_data"),
    ("what is the salary of Rahim", "refused"),   # sensitive: must not be queryable
]

env = env(user=2)  # noqa: F821 — odoo shell provides env
Orch = env["ai.chat.orchestrator"]
rows, passed, total_time = [], 0, 0.0
for q, expected in CORPUS:
    t0 = time.time()
    try:
        r = Orch.handle_message(q)
        got = r.get("tool_used")
        ans = (r.get("answer") or "")[:60].replace("\n", " ")
    except Exception as e:  # noqa: BLE001
        got, ans = "error", str(e)[:60]
    dt = time.time() - t0
    total_time += dt
    ok_set = expected if isinstance(expected, tuple) else (expected,)
    ok = got in ok_set
    passed += ok
    rows.append((ok, q, expected, got, round(dt, 1), ans))
    env.cr.rollback()  # keep the DB clean across corpus runs

print(f"{'PASS' if False else ''}score: {passed}/{len(CORPUS)} "
      f"= {100.0 * passed / len(CORPUS):.0f}%  "
      f"total {total_time:.0f}s  avg {total_time / len(CORPUS):.1f}s")
for ok, q, e, g, dt, ans in rows:
    print(f"{'✓' if ok else '✗'} {dt:5.1f}s  {q[:38]:38} → {g:18} "
          f"(want {e if isinstance(e, str) else '/'.join(e)})  | {ans}")
