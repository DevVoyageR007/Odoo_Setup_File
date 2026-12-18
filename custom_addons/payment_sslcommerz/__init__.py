# Part of UniSoft ERP. See LICENSE file for full copyright and licensing details.
#
# This module is registered as a server-wide module so its controllers are
# available before any database is selected (needed for SSLCommerz callbacks).

from . import controllers
from . import const
from . import models
from . import wizards


def post_init_hook(env):
    """Create a copy of the SSLCommerz provider record for each company."""
    from odoo.addons.payment import setup_provider
    setup_provider(env, 'sslcommerz')


def uninstall_hook(env):
    """Clean up SSLCommerz provider records on module uninstall."""
    from odoo.addons.payment import reset_payment_provider
    reset_payment_provider(env, 'sslcommerz')
