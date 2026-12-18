# Part of USL Attendances. See LICENSE file for full copyright and licensing details.
"""Menu visibility for the "No Attendance Access" tier.

Odoo menu visibility is a positive OR over ``ir.ui.menu.group_ids`` — it
cannot express "hide this menu for members of group X".  The deny tier
(``usl_attendances.group_attendance_no_access``) therefore hides the
attendance menus here, in the single hook the webclient's menu loader
consults (``ir.ui.menu._visible_menu_ids``).

The cache key of ``_visible_menu_ids`` is the user's group set, so a role
change (e.g. Employee → No Access) invalidates it automatically and the
menus disappear/immediately reappear after the usual security-cache
refresh.
"""

from odoo import api, models

# Menus removed for "No Attendance Access" members.  XML IDs only — no
# database IDs, safe on a fresh/restored database.
_ATTENDANCE_MENU_XMLIDS = (
    "usl_attendances.menu_my_attendance",
    "usl_attendances.menu_attendance_dashboard",
    "usl_attendances.menu_manual_attendance_employee",
    "usl_attendances.menu_manual_attendance_hr",
    "hr_attendance.menu_hr_attendance_root",
)


class IrUiMenu(models.Model):
    _inherit = "ir.ui.menu"

    @api.model
    def _visible_menu_ids(self, debug=False):
        visible = super()._visible_menu_ids(debug)
        if visible and self.env.user.has_group(
            "usl_attendances.group_attendance_no_access"
        ):
            data = self.env["ir.model.data"]
            hidden = {
                data._xmlid_to_res_id(xid, raise_if_not_found=False)
                for xid in _ATTENDANCE_MENU_XMLIDS
            }
            visible = frozenset(visible) - {m for m in hidden if m}
        return visible
