# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class StockReportWizard(models.TransientModel):
    """Wizard for Stock Report."""
    _name = 'sd.product.stock.wizard'
    _description = 'Stock Report Wizard'

    product_id = fields.Many2one(
        'product.product',
        string='Product',
        domain="[('type', '=', 'product')]",
    )
    categ_id = fields.Many2one(
        'product.category',
        string='Product Category',
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    location_id = fields.Many2one(
        'stock.location',
        string='Location',
        domain="[('usage', '=', 'internal')]",
    )
    group_by = fields.Selection([
        ('product', 'By Product'),
        ('category', 'By Category'),
    ], string='Group By', default='product', required=True)
    show_zero = fields.Boolean(
        string='Show Zero Stock',
        default=False,
    )

    @staticmethod
    def _jsonb_to_str(val):
        """Extract string from JSONB dict (translatable fields in raw SQL)."""
        if isinstance(val, dict):
            return next(iter(val.values()), '')
        return val or ''

    @staticmethod
    def _safe_float(val):
        """Extract float from potentially JSONB value."""
        if isinstance(val, dict):
            val = next(iter(val.values()), 0)
        return float(val or 0)

    def _get_stock_data(self):
        """Fetch stock data grouped by product/category."""
        self.ensure_one()

        where_clauses = [
            "sq.company_id = %s",
            "sl.usage = 'internal'",
        ]
        params = [self.company_id.id]

        if self.product_id:
            where_clauses.append("sq.product_id = %s")
            params.append(self.product_id.id)
        if self.categ_id:
            where_clauses.append("pt.categ_id = %s")
            params.append(self.categ_id.id)
        if self.location_id:
            where_clauses.append("sq.location_id = %s")
            params.append(self.location_id.id)

        where_sql = " AND ".join(where_clauses)

        self.env.cr.execute(f"""
            SELECT
                pt.id AS template_id,
                pp.id AS product_id,
                pt.name AS product_name,
                pp.default_code AS default_code,
                pc.id AS categ_id,
                pc.complete_name AS categ_name,
                sl.complete_name AS location_name,
                pu.name AS uom,
                SUM(sq.quantity) AS qty_on_hand,
                SUM(sq.reserved_quantity) AS qty_reserved,
                SUM(sq.quantity - sq.reserved_quantity) AS qty_available,
                pt.list_price AS sale_price,
                pp.standard_price AS cost_price
            FROM stock_quant sq
            JOIN stock_location sl ON sq.location_id = sl.id
            JOIN product_product pp ON sq.product_id = pp.id
            JOIN product_template pt ON pp.product_tmpl_id = pt.id
            JOIN product_category pc ON pt.categ_id = pc.id
            LEFT JOIN uom_uom pu ON pt.uom_id = pu.id
            WHERE {where_sql}
            GROUP BY pt.id, pp.id, pt.name, pp.default_code,
                     pc.id, pc.complete_name, sl.complete_name, pu.name,
                     pt.list_price, pp.standard_price
            ORDER BY pc.complete_name, pt.name
        """, tuple(params))
        rows = self.env.cr.fetchall()

        lines = []
        for r in rows:
            qty_on_hand = r[8] or 0
            qty_reserved = r[9] or 0
            qty_available = r[10] or 0
            if not self.show_zero and qty_on_hand == 0:
                continue
            lines.append({
                'template_id': r[0],
                'product_id': r[1],
                'product_name': self._jsonb_to_str(r[2]),
                'default_code': r[3] or '',
                'categ_id': r[4],
                'categ_name': self._jsonb_to_str(r[5]),
                'location_name': self._jsonb_to_str(r[6]),
                'uom': self._jsonb_to_str(r[7]) or 'Units',
                'qty_on_hand': qty_on_hand,
                'qty_reserved': qty_reserved,
                'qty_available': qty_available,
                'sale_price': self._safe_float(r[11]),
                'cost_price': self._safe_float(r[12]),
                'stock_value': qty_on_hand * self._safe_float(r[12]),
            })
        return lines

    def action_print_pdf(self):
        self.ensure_one()
        lines = self._get_stock_data()
        data = {
            'lines': lines,
            'group_by': self.group_by,
            'filters': {
                'product': self.product_id.display_name or 'All',
                'category': self.categ_id.complete_name or 'All',
                'location': self.location_id.display_name or 'All Locations',
            },
        }
        return self.env.ref(
            'sd_reports.action_stock_report_pdf'
        ).report_action(self, data=data)

    def action_print_xlsx(self):
        self.ensure_one()
        lines = self._get_stock_data()
        data = {
            'lines': lines,
            'group_by': self.group_by,
            'filters': {
                'product': self.product_id.display_name or 'All',
                'category': self.categ_id.complete_name or 'All',
                'location': self.location_id.display_name or 'All Locations',
            },
        }
        return self.env.ref(
            'sd_reports.action_stock_report_xlsx'
        ).report_action(self, data=data)
