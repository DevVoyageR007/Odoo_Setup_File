{
    'name': 'Custom Logout Redirect',
    'version': '19.0.1.0.0',
    'author': 'Tahsinul Islam Nishat, Unisoft Systems Ltd.',
    'category': 'Tools',
    'summary': 'Redirect to external URL after logout',
    'description': """
        Custom Logout Redirect - configurable external URL for post-logout navigation.

        This module overrides the default Odoo logout behavior and redirects users
        to a configurable external URL (e.g., a Next.js application) after logout.
        The redirect URL can be set under Settings -> General Settings -> Integrations.
    """,
    'depends': ['base_setup', 'web'],
    'data': [
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
