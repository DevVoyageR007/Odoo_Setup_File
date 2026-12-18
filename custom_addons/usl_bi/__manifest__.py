# __manifest__.py — usl_bi
{
    "name": "UniSoft Business Intelligence & Analytics",
    "version": "19.0.1.7.8",
    "category": "UniSoft/BI",
    "summary": "Enterprise-wide analytics with role-based dashboards, self-service report builder, and scheduled report distribution.",
    "description": """
Enterprise-wide analytics with role-based dashboards (Executive, Management, Financial,
Project, Sales, CRM, Employee seeded by default — more can be created from All Dashboards),
self-service report builder, and scheduled report distribution.

Key Features:
- Role-based dashboards, fully managed from the UI — BI submenus sync automatically
  with usl.bi.dashboard records (create adds a menu, archive hides it, delete removes it)
- Drill-down from KPI widget to underlying records
- Self-service report builder: drag-and-drop fields/filters/groupings
- Scheduled report distribution via email (PDF/Excel/CSV)
- Export: Excel (xlsx), PDF, CSV
- Data refresh: real-time for Odoo data, hourly for OSS, 5-min for Prometheus
- Embedded Grafana panels via iframe with Keycloak SSO
- Cross-company consolidated views
    """,
    "author": "UniSoft Systems Limited",
    "website": "https://unisoft.com.bd",
    "license": "AGPL-3",
    "depends": [
        "base",
        "mail",
        "web",
    ],
    "external_dependencies": {
        "python": [
            "openpyxl",
            "requests",
        ],
    },
    "data": [
        "security/groups.xml",
        "security/ir.model.access.csv",
        "security/record_rules.xml",
        "views/res_users_views.xml",
        "data/ir_sequence.xml",
        "data/scheduled_actions.xml",
        # bi_dashboard_views.xml must load before bi_menus.xml: the
        # action_usl_bi_dashboard record refs view_usl_bi_dashboard_search.
        # bi_menus.xml must stay before the dashboard data files: the
        # usl.bi.dashboard create() override looks up menu_usl_bi_root.
        "views/bi_dashboard_views.xml",
        "views/bi_menus.xml",
        "data/dashboard_data.xml",
        "data/dashboard_data_extended.xml",
        "data/scheduled_reports_data.xml",
        "views/bi_dashboard_widget_views.xml",
        "views/bi_custom_report_views.xml",
        "views/bi_scheduled_report_views.xml",
        "views/bi_grafana_config_views.xml",
        "wizard/bi_report_builder_wizard_views.xml",
        "wizard/bi_export_wizard_views.xml",
        "report/bi_report_templates.xml",
        "report/bi_report_actions.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "usl_bi/static/src/js/bi_dashboard.js",
            "usl_bi/static/src/js/report_builder_dnd.js",
            "usl_bi/static/src/xml/bi_dashboard_renderer.xml",
            "usl_bi/static/src/xml/report_builder_dnd.xml",
            "usl_bi/static/src/scss/usl_bi.scss",
        ],
    },
    "application": True,
    "installable": True,
    "auto_install": False,
    "sequence": 3,
    "images": ["static/description/icon.png"],
}
