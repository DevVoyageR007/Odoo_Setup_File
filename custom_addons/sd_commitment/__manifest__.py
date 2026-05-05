{
    'name': 'Smart Distribution - Commitment Tracking',
    'version': '19.0.1.0.0',
    'category': 'Smart Distribution/Finance',
    'summary': 'Track invoice commitments with due date notifications and revision history',
    'description': """
        Adds commitment note, description and due date to invoices.
        Automatic email notification on commitment due date.
        Facility to revise commitment date with full history tracking.
    """,
    'author': 'Smart Distribution',
    'website': '',
    'license': 'LGPL-3',
    'depends': [
        'sd_core',
        'sd_accounting',
        'account',
        'mail',
    ],
    'data': [
        'security/sd_commitment_security.xml',
        'security/ir.model.access.csv',
        'data/sd_commitment_data.xml',
        'data/sd_commitment_cron.xml',
        'wizard/sd_commitment_revise_wizard_views.xml',
        'views/account_move_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
