{
    "name": "UniSoft Attendance — Enhanced UI",
    "version": "19.0.1.12.0",
    "category": "UniSoft/HR",
    "summary": "Production-ready attendance dashboard with enhanced views",
    "description": """
Enhanced attendance management UI for Odoo 19 CE.

Features:
- Enhanced list view with color-coded status, inline editing, avatar widget
- Enhanced kanban view grouped by employee with IN/OUT + hours badge
- Enhanced search with Missing Check-Out filter and By Department grouping
- Clean professional form layout
- Four attendance access levels on the user form
  (No Access / My Attendance Only / Officer / Administrator) with
  server-enforced self-service isolation
- Manual Attendance Requests (employee submits, HR approves —
  creates/updates hr.attendance automatically) with native
  Odoo mail notifications
    """,
    "author": "UniSoft Systems Limited",
    "website": "https://unisoft.com.bd",
    "license": "AGPL-3",
    "depends": ["hr_attendance"],
    "data": [
        "security/ir.model.access.csv",
        "security/groups.xml",
        "security/record_rules.xml",
        "data/websocket_watchdog_cron.xml",
        "data/attendance_cron.xml",
        "views/attendance_views.xml",
        "views/attendance_dashboard_views.xml",
        "views/manual_attendance_views.xml",
        "views/manual_attendance_menu.xml",
        "data/manual_attendance_repair.xml",
        "views/res_company_views.xml",
        "views/res_config_settings_views.xml",
        "views/attendance_device_log_views.xml",
        "views/zkteco_config_views.xml",
        "views/attendance_report_wizard_views.xml",
        "report/report_paperformat.xml",
        "report/attendance_report_templates.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "usl_attendances/static/src/js/timezone_mismatch_patch.js",
            "usl_attendances/static/src/js/attendance_dashboard.js",
            "usl_attendances/static/src/xml/attendance_dashboard.xml",
            "usl_attendances/static/src/scss/attendance_dashboard.scss",
        ],
    },
    "external_dependencies": {
        "python": ["redis", "websockets"],
    },
    "installable": True,
    "application": False,
    "auto_install": False,
}
