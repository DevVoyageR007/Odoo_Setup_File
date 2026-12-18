"""Pre-migration for usl_bi 19.0.1.7.1.

Fixes the relation table created by the buggy ``user_ids`` declaration in
19.0.1.7.0 (comodel was typo'd to ``usl.bi.dashboard`` instead of
``res.users``).  Because a m2m's column-2 foreign key targets the comodel's
table, ``usl_bi_dashboard_user_rel_user_id_fkey`` ended up referencing
``usl_bi_dashboard(id)`` — so inserting a real assignment (user_id = a user
id) failed with a ForeignKeyViolation whenever no dashboard shared that id.

This rebuilds the constraint against ``res_users(id)``.  Runs *pre*-migrate so
the table is correct before the fixed field's post-init FK reflection runs.

Idempotent and safe on fresh installs (table may not exist).
"""

import logging

from odoo.tools import sql

_logger = logging.getLogger(__name__)

_REL = "usl_bi_dashboard_user_rel"
_FK = f"{_REL}_user_id_fkey"


def migrate(cr, version):
    if not sql.table_exists(cr, _REL):
        return

    cr.execute(
        f"SELECT confrelid::regclass::text FROM pg_constraint "
        f"WHERE conname = %s AND conrelid = %s::regclass AND contype = 'f'",
        (_FK, _REL),
    )
    row = cr.fetchone()
    if row and row[0] == "res_users":
        _logger.info("usl_bi 19.0.1.7.1: %s already references res_users, skipping", _FK)
        return

    # Rows that only passed the broken FK by id collision (user id that also
    # exists as a dashboard id) are semantically correct; rows pointing at
    # non-existent users are removed so the new FK can be added.
    cr.execute(f"ALTER TABLE {_REL} DROP CONSTRAINT IF EXISTS {_FK}")
    cr.execute(f"DELETE FROM {_REL} WHERE user_id NOT IN (SELECT id FROM res_users)")
    cr.execute(f"DELETE FROM {_REL} WHERE dashboard_id NOT IN (SELECT id FROM usl_bi_dashboard)")
    cr.execute(
        f"ALTER TABLE {_REL} ADD CONSTRAINT {_FK} "
        f"FOREIGN KEY (user_id) REFERENCES res_users(id) ON DELETE CASCADE"
    )
    _logger.info("usl_bi 19.0.1.7.1: rebuilt %s -> res_users(id) ON DELETE CASCADE", _FK)
