# -*- coding: utf-8 -*-
from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class SalesGrossMarginWizard(models.TransientModel):
    """Wizard to configure and export the Product Gross Margin Report."""
    _name = 'sales.gross.margin.wizard'
    _description = 'Sales Gross Margin Report Wizard'

    date_from = fields.Date(required=True)
    date_to = fields.Date(required=True)
    company_id = fields.Many2one(
        'res.company', required=True,
        default=lambda self: self.env.company,
    )
    product_ids = fields.Many2many(
        'product.product', string='Products',
    )
    category_ids = fields.Many2many(
        'product.category', string='Categories',
    )
    group_by = fields.Selection([
        ('product', 'Product'),
        ('category', 'Category'),
    ], default='product', required=True)
    currency_id = fields.Many2one(
        'res.currency', related='company_id.currency_id',
    )

    # ── Actions ───────────────────────────────────────────────

    def action_export_pdf(self):
        self.ensure_one()
        self._validate_dates()
        return self.env.ref(
            'sd_reports.action_report_gross_margin_pdf'
        ).report_action(self)

    def action_export_xlsx(self):
        self.ensure_one()
        self._validate_dates()
        return self.env.ref(
            'sd_reports.action_report_gross_margin_xlsx'
        ).report_action(self)

    def _validate_dates(self):
        if self.date_from > self.date_to:
            raise UserError(_("Start date must be before end date."))

    # ── Core: Compute Report Data ─────────────────────────────

    def _get_report_data(self):
        """Compute the full report data and return a list of dicts + summary."""
        self.ensure_one()

        sales_rows = self._get_sales_data()
        if not sales_rows:
            return {'lines': [], 'summary': {}, 'insights': {}}

        cogs_map = self._get_cogs_data()
        total_amount = sum(r['amount'] for r in sales_rows)
        total_qty = sum(r['qty'] for r in sales_rows)

        lines = []
        total_cogs = 0.0
        for row in sales_rows:
            key = (
                row['product_id']
                if self.group_by == 'product' else row['categ_id']
            )
            unit_cost = cogs_map.get(key, 0.0)
            qty = row['qty']
            cogs = unit_cost * qty
            total_cogs += cogs
            qty = row['qty']
            amount = row['amount']
            avg_price = amount / qty if qty else 0.0
            avg_cogs = cogs / qty if qty else 0.0
            margin = amount - cogs
            margin_pct = margin / amount * 100.0 if amount else 0.0
            sales_pct = amount / total_amount * 100.0 if total_amount else 0.0

            line = {
                'product_id': row.get('product_id'),
                'product_name': row.get('product_name', ''),
                'category_id': row.get('categ_id'),
                'category_name': row.get('categ_name', ''),
                'qty': qty,
                'amount': amount,
                'sales_percent': round(sales_pct, 2),
                'avg_price': avg_price,
                'cogs': cogs,
                'avg_cogs': avg_cogs,
                'gross_margin': margin,
                'gross_margin_percent': round(margin_pct, 2),
            }
            lines.append(line)

        lines.sort(key=lambda v: v['amount'], reverse=True)

        total_margin = total_amount - total_cogs

        summary = {
            'total_qty': total_qty,
            'total_sales': total_amount,
            'total_cogs': total_cogs,
            'total_margin': total_margin,
            'margin_percent': round(
                total_margin / total_amount * 100.0 if total_amount else 0.0, 2
            ),
        }

        insights = {
            'top_revenue': lines[:5],
            'top_margin': sorted(lines, key=lambda x: x['gross_margin'], reverse=True)[:5],
            'bottom_margin': sorted(lines, key=lambda x: x['gross_margin_percent'])[:5],
        }

        return {'lines': lines, 'summary': summary, 'insights': insights}

    # ── Sales Query ───────────────────────────────────────────

    def _get_sales_data(self):
        self.ensure_one()

        where = [
            "am.move_type = 'out_invoice'",
            "am.state = 'posted'",
            "am.invoice_date >= %s",
            "am.invoice_date <= %s",
            "am.company_id = %s",
            "aml.display_type = 'product'",
            "aml.product_id IS NOT NULL",
        ]
        params = [self.date_from, self.date_to, self.company_id.id]

        if self.product_ids:
            where.append("aml.product_id IN %s")
            params.append(tuple(self.product_ids.ids))
        if self.category_ids:
            where.append("pt.categ_id IN %s")
            params.append(tuple(self.category_ids.ids))

        where_sql = " AND ".join(where)

        if self.group_by == 'product':
            select = (
                "aml.product_id, pt.categ_id, "
                "COALESCE(pp.default_code, '') AS default_code, "
                "pt.name AS product_name_raw, "
                "pc.name AS categ_name_raw"
            )
            group = ("aml.product_id, pt.categ_id, pp.default_code, "
                     "pt.name, pc.name")
        else:
            select = "pt.categ_id, pc.name AS categ_name_raw"
            group = "pt.categ_id, pc.name"

        query = """
            SELECT {select},
                   COALESCE(SUM(aml.quantity), 0) AS qty,
                   COALESCE(SUM(aml.price_subtotal), 0) AS amount
            FROM account_move_line aml
                JOIN account_move am ON aml.move_id = am.id
                JOIN product_product pp ON aml.product_id = pp.id
                JOIN product_template pt ON pp.product_tmpl_id = pt.id
                JOIN product_category pc ON pt.categ_id = pc.id
            WHERE {where}
            GROUP BY {group}
        """.format(select=select, where=where_sql, group=group)

        self.env.cr.execute(query, params)
        rows = self.env.cr.dictfetchall()

        # Extract string from JSONB translatable fields
        for row in rows:
            raw_name = row.get('product_name_raw', '')
            if isinstance(raw_name, dict):
                raw_name = next(iter(raw_name.values()), '')
            code = row.get('default_code', '')
            row['product_name'] = (
                f"[{code}] {raw_name}" if code else str(raw_name)
            )

            raw_categ = row.get('categ_name_raw', '')
            if isinstance(raw_categ, dict):
                raw_categ = next(iter(raw_categ.values()), '')
            row['categ_name'] = str(raw_categ)

        return rows

    # ── COGS Query ────────────────────────────────────────────

    def _get_cogs_data(self):
        """Compute COGS using product standard_price * qty sold.

        In Odoo 19 Community, ``stock_valuation_layer`` is not available.
        We calculate COGS as: for each product, cost = standard_price * total
        qty sold in the period.  This matches the approach used by the stock
        report wizard in this project.
        """
        self.ensure_one()

        # Get standard_price per product, then multiply by sales qty later
        # in _get_report_data.
        # We return {product_id|categ_id: unit_cost} and the caller
        # computes total COGS = unit_cost * qty.
        where = ["pp.active = TRUE"]
        params = []

        if self.product_ids:
            where.append("pp.id IN %s")
            params.append(tuple(self.product_ids.ids))
        if self.category_ids:
            where.append("pt.categ_id IN %s")
            params.append(tuple(self.category_ids.ids))

        where_sql = " AND ".join(where)

        if self.group_by == 'product':
            query = """
                SELECT pp.id AS product_id,
                       pp.standard_price AS unit_cost
                FROM product_product pp
                    JOIN product_template pt ON pp.product_tmpl_id = pt.id
                WHERE {where}
            """.format(where=where_sql)
            key_field = 'product_id'
        else:
            query = """
                SELECT pt.categ_id,
                       AVG(pp.standard_price) AS unit_cost
                FROM product_product pp
                    JOIN product_template pt ON pp.product_tmpl_id = pt.id
                WHERE {where}
                GROUP BY pt.categ_id
            """.format(where=where_sql)
            key_field = 'categ_id'

        self.env.cr.execute(query, params)
        rows = self.env.cr.dictfetchall()
        result = {}
        for row in rows:
            val = row['unit_cost']
            # Handle JSONB translatable fields in raw SQL
            if isinstance(val, dict):
                val = next(iter(val.values()), 0)
            result[row[key_field]] = float(val or 0)
        return result
