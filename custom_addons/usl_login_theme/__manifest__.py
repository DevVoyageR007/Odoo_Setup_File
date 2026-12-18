{
    'name': 'USL Login Theme',
    'summary': 'UniSoft branded split-screen login page (design only, no auth changes)',
    'description': """
UniSoft ERP - Premium Enterprise Login Redesign
===============================================

Brings the UniSoft split-screen login design (branding panel + premium
auth card) into this project as a fully isolated module.

Design principles:
  * QWeb template inheritance only - no core file is edited, no core
    template is fully replaced (login form is preserved verbatim via
    t-out="0": CSRF, redirect, OAuth/Passkey, multi-db, user-switch and
    auth_signup links all keep working untouched).
  * All styling is scoped under `body:has(.usl-login-shell)` /
    `.usl-login-content`, which only exist on pages rendered through
    web.login_layout - zero impact on backend, portal or website.
  * No JavaScript, no models, no controllers: this module changes the
    appearance of the login page and nothing else.

Migrated from the previous project's muk_web_theme extension
(views/login_theme_views.xml + static/src/scss/login.scss).
    """,
    'version': '19.0.1.0.0',
    'category': 'Theme/Backend',
    'author': 'Unisoft Systems Ltd.',
    'license': 'LGPL-3',
    'depends': [
        'web',
        'website',  # login_split_screen_website inherits website.login_layout
    ],
    'data': [
        'views/login_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'usl_login_theme/static/src/scss/login.scss',
        ],
    },
    'images': [
        'static/description/icon.png',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
