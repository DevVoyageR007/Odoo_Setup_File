# Part of UniSoft ERP. See LICENSE file for full copyright and licensing details.

from odoo import _, models, Command
from odoo.exceptions import UserError

from odoo.addons.payment import utils as payment_utils
from odoo.addons.payment.controllers.post_processing import PaymentPostProcessing


class AccountPaymentRegister(models.TransientModel):
    _inherit = 'account.payment.register'

    def action_create_payments(self):
        """Override to intercept SSLCommerz payments and redirect to gateway.

        When the selected payment method is SSLCommerz, instead of creating
        an account.payment record (manual payment), we:
        1. Create a payment.transaction linked to the invoice(s)
        2. Create an SSLCommerz session to obtain the gateway redirect URL
        3. Monitor the transaction for post-processing upon return
        4. Return an ir.actions.act_url to redirect the user's browser

        The standard manual payment flow is unaffected.
        """
        self.ensure_one()

        # Only intercept when the selected payment method is SSLCommerz
        if self.payment_method_code != 'sslcommerz':
            return super().action_create_payments()

        # === Validate prerequisites ===
        provider = self.payment_method_line_id.payment_provider_id
        if not provider:
            raise UserError(_(
                "No SSLCommerz payment provider is configured. "
                "Please configure it under Accounting → Configuration → Payment Providers."
            ))
        if provider.state not in ('enabled', 'test'):
            raise UserError(_(
                "The SSLCommerz payment provider is not enabled. "
                "Please enable it under Accounting → Configuration → Payment Providers."
            ))

        # Get the payment.method (e.g. Card) configured on the provider.
        # This is payment.method (from the payment module), NOT account.payment.method.
        payment_method = provider.payment_method_ids[:1]
        if not payment_method:
            raise UserError(_(
                "No payment method (e.g. Card) is configured for SSLCommerz. "
                "Please check the provider settings."
            ))

        # === Collect invoice IDs from the lines to be paid ===
        invoice_ids = self.line_ids.move_id.filtered(
            lambda m: m.is_invoice(include_receipts=True)
        ).ids

        # === Create the payment transaction ===
        reference = self.env['payment.transaction'].sudo()._compute_reference(
            provider.code,
            prefix=payment_utils.singularize_reference_prefix(prefix='INV'),
            invoice_ids=[Command.set(invoice_ids)],
        )

        tx_values = {
            'provider_id': provider.id,
            'payment_method_id': payment_method.id,
            'amount': self.amount,
            'currency_id': self.currency_id.id,
            'partner_id': self.partner_id.commercial_partner_id.id,
            'operation': 'online_redirect',
            'reference': reference,
        }

        if invoice_ids:
            tx_values['invoice_ids'] = [Command.set(invoice_ids)]

        tx_sudo = self.env['payment.transaction'].sudo().create(tx_values)

        # === Create the SSLCommerz payment session ===
        processing_values = tx_sudo._get_specific_processing_values({})
        gateway_url = processing_values.get('sslcommerz_gateway_url', '')

        if not gateway_url:
            failed_reason = processing_values.get('sslcommerz_failedreason', '')
            raise UserError(
                _("Failed to initiate SSLCommerz payment session. %s", failed_reason)
                if failed_reason
                else _("Failed to initiate SSLCommerz payment session. "
                       "Please check your credentials and try again.")
            )

        # === Set landing route: after payment the user returns to the invoice form ===
        if invoice_ids:
            tx_sudo.landing_route = (
                f'/web#id={invoice_ids[0]}'
                f'&model=account.move'
                f'&view_type=form'
            )
        else:
            tx_sudo.landing_route = '/payment/status'

        # === Log and monitor for post-processing ===
        tx_sudo._log_sent_message()
        PaymentPostProcessing.monitor_transaction(tx_sudo)

        # === Redirect to SSLCommerz hosted payment page ===
        return {
            'type': 'ir.actions.act_url',
            'url': gateway_url,
            'target': 'self',
        }
