{
    'name': 'MuK Web Theme Animation',
    'summary': 'Micro-animations, transitions, and modern UI polish for the MuK backend theme',
    'description': '''
        Layers Next.js / shadcn-style polish on top of the MuK Backend Theme:

        - Entrance, hover and loading animations (animations.scss)
        - Modern UI overlay: small border-radii, soft borders, layered
          shadows (modern_ui.scss)

        The module never overrides the theme's colour palette — only
        shape, depth and edge softness. It depends on ``muk_web_theme``
        and applies rules on top of both standard Odoo backend classes
        and the MuK-specific classes (``.mk_app_menu``,
        ``.mk_apps_sidebar_panel``, ``.mk_app_icon`` ...).
    ''',
    'version': '19.0.1.0.0',
    'category': 'Theme/Backend',
    'license': 'LGPL-3',
    'author': 'Tahsinul Islam Nishat, Unisoft Systems Ltd.',
    'website': 'https://uslbd.com',
    'depends': [
        'muk_web_theme',
    ],
    'assets': {
        'web.assets_backend': [
            'web_material_theme/static/src/scss/animations.scss',
            'web_material_theme/static/src/scss/modern_ui.scss',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}
