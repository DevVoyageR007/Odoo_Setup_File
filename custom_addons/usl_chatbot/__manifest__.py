{
    "name": "UniSoft AI Chat Assistant (Ollama / Qwen3)",
    "version": "19.0.4.0.0",
    "author": "UniSoft",
    "external_dependencies": {"python": ["requests"]},
    "category": "UniSoft/Tools",
    "summary": "UniERP AI assistant: LLM planner (structured JSON → whitelisted "
               "read-only tools) + grounded answers via a local Ollama model (qwen3). Read-only ERP tools "
               "(employee, attendance, leave, payslip, sales, CRM, project, "
               "helpdesk, GL summary) executed as the calling user — plus a "
               "premium chat panel in the backend systray.",
    "depends": [
        "base",
        "web",
        "hr_attendance",
        "hr_holidays",
        "hr_payroll_community",
        "sale_management",
        "crm",
        "project",
        "account",
    ],
    "data": [
        "security/usl_chatbot_security.xml",
        "security/ir.model.access.csv",
        "data/ai_chat_facts.xml",
    ],
    "assets": {
        "web.assets_web": [
            "usl_chatbot/static/src/ai_chat_menu.js",
            "usl_chatbot/static/src/ai_chat_menu.xml",
            "usl_chatbot/static/src/ai_chat_menu.scss",
        ],
    },
    "installable": True,
    "icon": "/usl_chatbot/static/description/icon.png",
    "application": True,
    "license": "LGPL-3",
}
