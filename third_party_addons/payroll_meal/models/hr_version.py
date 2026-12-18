from odoo import fields, models


class HrVersion(models.Model):
    _inherit = "hr.version"

    is_meal_taker = fields.Boolean(
        string="Meal Taker",
        tracking=True,
        help="Tick if this employee takes the company meal. Ticked: +1400 "
             "meal allowance and -800 deducted from salary (enter the real "
             "monthly bill as a MEAL Other Input to override the default "
             "2200). Unticked: +750 meal allowance, no deduction.",
    )
