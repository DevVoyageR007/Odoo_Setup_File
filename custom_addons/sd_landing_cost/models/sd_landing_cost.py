# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class LandingCost(models.Model):
    """Landing Cost Sheet with Bangladesh customs duty calculation engine."""

    _name = 'sd.landing.cost'
    _description = 'Landing Cost Sheet'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    # ── Identification ─────────────────────────────────────────────
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )

    # ── LC / Shipment Integration ──────────────────────────────────
    lc_id = fields.Many2one(
        'sd.lc.master',
        string='Letter of Credit',
        tracking=True,
        domain=[('state', 'in', ['opened', 'shipped', 'docs_received',
                                  'accepted', 'settled'])],
    )
    shipment_id = fields.Many2one(
        'sd.lc.shipment',
        string='Shipment',
        tracking=True,
    )

    # ── Supplier / Invoice ─────────────────────────────────────────
    supplier_id = fields.Many2one(
        'res.partner',
        string='Supplier',
        required=True,
        tracking=True,
        domain=[('is_company', '=', True)],
    )
    supplier_invoice_ref = fields.Char(
        string='Supplier Invoice Ref',
    )
    supplier_invoice_date = fields.Date(
        string='Invoice Date',
    )

    # ── Currency ───────────────────────────────────────────────────
    invoice_currency_id = fields.Many2one(
        'res.currency',
        string='Invoice Currency',
        required=True,
        default=lambda self: self.env.company.currency_id,
    )
    company_currency_id = fields.Many2one(
        related='company_id.currency_id',
    )
    exchange_rate = fields.Float(
        string='Exchange Rate',
        digits=(12, 6),
        default=1.0,
        tracking=True,
        help='Exchange rate: 1 unit of invoice currency = X BDT',
    )
    rate_date = fields.Date(
        string='Rate Date',
        default=fields.Date.context_today,
        help='Date of the exchange rate used',
    )

    # ── Invoice Values (in invoice currency) ───────────────────────
    fob_value = fields.Monetary(
        string='FOB Value',
        currency_field='invoice_currency_id',
        required=True,
        tracking=True,
        help='Free on Board value from supplier invoice',
    )
    freight_value = fields.Monetary(
        string='Freight',
        currency_field='invoice_currency_id',
        help='International freight charges',
    )
    insurance_value = fields.Monetary(
        string='Insurance',
        currency_field='invoice_currency_id',
        help='Marine/transport insurance',
    )
    cif_value = fields.Monetary(
        string='CIF Value',
        currency_field='invoice_currency_id',
        compute='_compute_cif',
        store=True,
        help='Cost + Insurance + Freight',
    )
    cif_value_bdt = fields.Monetary(
        string='CIF Value (BDT)',
        currency_field='company_currency_id',
        compute='_compute_cif_bdt',
        store=True,
        help='CIF value converted to BDT',
    )

    # ── Assessable Value ───────────────────────────────────────────
    assessable_value = fields.Monetary(
        string='Assessable Value (BDT)',
        currency_field='company_currency_id',
        compute='_compute_assessable_value',
        store=True,
        readonly=False,
        help='CIF in BDT + any landing charges before duty calculation',
    )

    # ── Duties (in BDT) — Sequential Cascading Calculation ─────────
    customs_duty = fields.Monetary(
        string='Customs Duty (CD)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        readonly=False,
    )
    customs_duty_rate = fields.Float(
        string='CD Rate (%)',
        digits=(5, 2),
        help='Customs Duty rate percentage',
    )

    value_after_cd = fields.Monetary(
        string='Value after CD (BDT)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        help='Assessable Value + Customs Duty',
    )

    regulatory_duty = fields.Monetary(
        string='Regulatory Duty (RD)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        readonly=False,
    )
    regulatory_duty_rate = fields.Float(
        string='RD Rate (%)',
        digits=(5, 2),
        help='Regulatory Duty rate percentage',
    )

    supplementary_duty = fields.Monetary(
        string='Supplementary Duty (SD)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        readonly=False,
    )
    supplementary_duty_rate = fields.Float(
        string='SD Rate (%)',
        digits=(5, 2),
        help='Supplementary Duty rate percentage',
    )

    value_after_sd = fields.Monetary(
        string='Value after SD (BDT)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        help='Value after CD + RD + SD — base for VAT/AIT',
    )

    import_vat = fields.Monetary(
        string='Import VAT',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        readonly=False,
    )
    import_vat_rate = fields.Float(
        string='VAT Rate (%)',
        digits=(5, 2),
        default=15.0,
        help='Import VAT rate percentage',
    )

    advance_tax = fields.Monetary(
        string='Advance Tax (AT)',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        readonly=False,
    )
    advance_tax_rate = fields.Float(
        string='AT Rate (%)',
        digits=(5, 2),
        default=5.0,
        help='Advance Tax rate percentage',
    )

    advance_income_tax = fields.Monetary(
        string='AIT',
        currency_field='company_currency_id',
        compute='_compute_duties',
        store=True,
        readonly=False,
    )
    ait_rate = fields.Float(
        string='AIT Rate (%)',
        digits=(5, 2),
        default=5.0,
        help='Advance Income Tax rate percentage',
    )

    # ── Other Charges (in BDT) ─────────────────────────────────────
    cnf_charges = fields.Monetary(
        string='C&F Charges',
        currency_field='company_currency_id',
        help='Clearing & Forwarding agent charges',
    )
    port_charges = fields.Monetary(
        string='Port Charges',
        currency_field='company_currency_id',
        help='Port handling and storage charges',
    )
    transport_charges = fields.Monetary(
        string='Transport',
        currency_field='company_currency_id',
        help='Inland transportation charges',
    )
    warehouse_charges = fields.Monetary(
        string='Warehouse Charges',
        currency_field='company_currency_id',
    )
    bank_charges = fields.Monetary(
        string='Bank Charges',
        currency_field='company_currency_id',
        help='LC-related bank charges allocated to this shipment',
    )
    testing_charges = fields.Monetary(
        string='Testing/Inspection',
        currency_field='company_currency_id',
        help='Product testing and inspection charges',
    )
    other_charges = fields.Monetary(
        string='Other Charges',
        currency_field='company_currency_id',
    )
    other_charges_description = fields.Char(
        string='Other Charges Description',
    )

    # ── Totals ─────────────────────────────────────────────────────
    total_duties = fields.Monetary(
        string='Total Duties & Taxes',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True,
    )
    total_charges = fields.Monetary(
        string='Total Other Charges',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True,
    )
    total_landing_cost = fields.Monetary(
        string='Total Landing Cost (BDT)',
        currency_field='company_currency_id',
        compute='_compute_totals',
        store=True,
    )
    duty_percentage = fields.Float(
        string='Duty % of CIF',
        compute='_compute_totals',
        store=True,
        digits=(5, 2),
        help='Total duties as percentage of CIF BDT value',
    )

    # ── Cost Allocation ────────────────────────────────────────────
    allocation_method = fields.Selection(
        [
            ('value', 'By Value'),
            ('quantity', 'By Quantity'),
            ('weight', 'By Weight'),
            ('volume', 'By Volume'),
        ],
        string='Allocation Method',
        default='value',
        required=True,
        help='Method for allocating duties and charges to product lines',
    )

    # ── Cost Lines ─────────────────────────────────────────────────
    line_ids = fields.One2many(
        'sd.landing.cost.line', 'landing_cost_id', string='Cost Lines',
    )

    # ── State ──────────────────────────────────────────────────────
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('calculated', 'Calculated'),
            ('confirmed', 'Confirmed'),
            ('applied', 'Applied'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        required=True,
        tracking=True,
        copy=False,
    )

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )
    notes = fields.Html(
        string='Notes',
    )

    # ══════════════════════════════════════════════════════════════
    # Compute Methods
    # ══════════════════════════════════════════════════════════════

    @api.depends('fob_value', 'freight_value', 'insurance_value')
    def _compute_cif(self):
        """Calculate CIF value: FOB + Freight + Insurance."""
        for rec in self:
            rec.cif_value = (
                rec.fob_value
                + rec.freight_value
                + rec.insurance_value
            )

    @api.depends('cif_value', 'exchange_rate')
    def _compute_cif_bdt(self):
        """Convert CIF value to BDT using exchange rate."""
        for rec in self:
            rec.cif_value_bdt = rec.cif_value * rec.exchange_rate

    @api.depends('cif_value_bdt')
    def _compute_assessable_value(self):
        """Set assessable value equal to CIF BDT by default."""
        for rec in self:
            rec.assessable_value = rec.cif_value_bdt

    @api.depends(
        'assessable_value',
        'customs_duty_rate',
        'regulatory_duty_rate',
        'supplementary_duty_rate',
        'import_vat_rate',
        'advance_tax_rate',
        'ait_rate',
    )
    def _compute_duties(self):
        """
        Calculate all Bangladesh customs duties using sequential cascading method.

        Bangladesh Customs Duty Calculation Order:
        1. Customs Duty (CD) = Assessable Value × CD%
        2. Value after CD = Assessable Value + CD
        3. Regulatory Duty (RD) = Value after CD × RD%
        4. Supplementary Duty (SD) = (Value after CD + RD) × SD%
        5. Value after SD = Value after CD + RD + SD
        6. Import VAT = Value after SD × VAT%
        7. Advance Tax (AT) = Value after SD × AT%
        8. AIT = Assessable Value × AIT%
        """
        for rec in self:
            av = rec.assessable_value or 0.0

            # Step 1: Customs Duty
            cd = av * (rec.customs_duty_rate / 100.0)
            rec.customs_duty = cd

            # Step 2: Value after CD
            vac = av + cd
            rec.value_after_cd = vac

            # Step 3: Regulatory Duty
            rd = vac * (rec.regulatory_duty_rate / 100.0)
            rec.regulatory_duty = rd

            # Step 4: Supplementary Duty
            sd_base = vac + rd
            sd = sd_base * (rec.supplementary_duty_rate / 100.0)
            rec.supplementary_duty = sd

            # Step 5: Value after SD (base for VAT/AIT/AT)
            vas = vac + rd + sd
            rec.value_after_sd = vas

            # Step 6: Import VAT
            rec.import_vat = vas * (rec.import_vat_rate / 100.0)

            # Step 7: Advance Tax
            rec.advance_tax = vas * (rec.advance_tax_rate / 100.0)

            # Step 8: AIT (on assessable value)
            rec.advance_income_tax = av * (rec.ait_rate / 100.0)

    @api.depends(
        'customs_duty', 'regulatory_duty', 'supplementary_duty',
        'import_vat', 'advance_tax', 'advance_income_tax',
        'cnf_charges', 'port_charges', 'transport_charges',
        'warehouse_charges', 'bank_charges', 'testing_charges',
        'other_charges', 'cif_value_bdt',
    )
    def _compute_totals(self):
        """Calculate total duties, charges, and landing cost."""
        for rec in self:
            rec.total_duties = (
                rec.customs_duty
                + rec.regulatory_duty
                + rec.supplementary_duty
                + rec.import_vat
                + rec.advance_tax
                + rec.advance_income_tax
            )
            rec.total_charges = (
                rec.cnf_charges
                + rec.port_charges
                + rec.transport_charges
                + rec.warehouse_charges
                + rec.bank_charges
                + rec.testing_charges
                + rec.other_charges
            )
            rec.total_landing_cost = (
                rec.cif_value_bdt
                + rec.total_duties
                + rec.total_charges
            )
            rec.duty_percentage = (
                (rec.total_duties / rec.cif_value_bdt * 100.0)
                if rec.cif_value_bdt else 0.0
            )

    # ══════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Assign auto sequence on creation."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.landing.cost'
                ) or _('New')
        return super().create(vals_list)

    @api.onchange('lc_id')
    def _onchange_lc_id(self):
        """Auto-fill supplier, currency, and exchange rate from LC."""
        if self.lc_id:
            self.supplier_id = self.lc_id.beneficiary_id
            self.invoice_currency_id = self.lc_id.currency_id
            self.exchange_rate = self.lc_id.exchange_rate

    @api.onchange('shipment_id')
    def _onchange_shipment_id(self):
        """Auto-fill freight and insurance from shipment."""
        if self.shipment_id:
            self.freight_value = self.shipment_id.freight_amount
            self.insurance_value = self.shipment_id.insurance_amount

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_calculate(self):
        """Calculate duty allocation to product lines."""
        for rec in self:
            if not rec.line_ids:
                raise UserError(
                    _('Please add product lines before calculating.')
                )
            if rec.state != 'draft':
                raise UserError(
                    _('Only draft landing costs can be calculated.')
                )
            rec._calculate_allocation()
            rec.write({'state': 'calculated'})
        return True

    def action_confirm(self):
        """Confirm the landing cost calculation after review."""
        for rec in self:
            if rec.state != 'calculated':
                raise UserError(
                    _('Only calculated landing costs can be confirmed.')
                )
            rec.write({'state': 'confirmed'})
        return True

    def action_apply(self):
        """Apply landing costs to product standard prices."""
        for rec in self:
            if rec.state != 'confirmed':
                raise UserError(
                    _('Only confirmed landing costs can be applied.')
                )
            rec._apply_product_costs()
            rec.write({'state': 'applied'})
        return True

    def action_cancel(self):
        """Cancel the landing cost sheet."""
        for rec in self:
            if rec.state == 'applied':
                raise UserError(
                    _('Applied landing costs cannot be cancelled. '
                      'Create a reversal instead.')
                )
            rec.write({'state': 'cancelled'})

    def action_reset_to_draft(self):
        """Reset cancelled landing cost back to draft."""
        for rec in self:
            if rec.state != 'cancelled':
                raise UserError(
                    _('Only cancelled landing costs can be reset to draft.')
                )
            rec.write({'state': 'draft'})

    # ══════════════════════════════════════════════════════════════
    # Calculation Engine
    # ══════════════════════════════════════════════════════════════

    def _calculate_allocation(self):
        """
        Allocate duties and charges to product lines based on the
        selected allocation method.
        """
        self.ensure_one()

        total_base = self._get_allocation_base_total()
        if not total_base:
            raise UserError(
                _('Allocation base total is zero. '
                  'Check product lines and allocation method.')
            )

        for line in self.line_ids:
            line_base = self._get_line_allocation_base(line)
            ratio = line_base / total_base

            line.allocated_duty = self.total_duties * ratio
            line.allocated_charges = self.total_charges * ratio
            line.allocated_cif = self.cif_value_bdt * ratio
            line.total_allocated = (
                line.allocated_duty + line.allocated_charges
            )

            cif_per_unit = line.allocated_cif / line.quantity if line.quantity else 0.0
            duty_per_unit = line.allocated_duty / line.quantity if line.quantity else 0.0
            charges_per_unit = line.allocated_charges / line.quantity if line.quantity else 0.0

            line.unit_cif_cost = cif_per_unit
            line.unit_duty_cost = duty_per_unit
            line.unit_charges_cost = charges_per_unit
            line.unit_landing_cost = cif_per_unit + duty_per_unit + charges_per_unit
            line.total_unit_cost = line.unit_landing_cost

    def _get_allocation_base_total(self):
        """Return the total base value for allocation based on method."""
        self.ensure_one()
        if self.allocation_method == 'value':
            return sum(self.line_ids.mapped('product_value_bdt'))
        elif self.allocation_method == 'quantity':
            return sum(self.line_ids.mapped('quantity'))
        elif self.allocation_method == 'weight':
            return sum(self.line_ids.mapped('weight'))
        elif self.allocation_method == 'volume':
            return sum(self.line_ids.mapped('volume'))
        return 0.0

    def _get_line_allocation_base(self, line):
        """Return the allocation base value for a single line."""
        if self.allocation_method == 'value':
            return line.product_value_bdt
        elif self.allocation_method == 'quantity':
            return line.quantity
        elif self.allocation_method == 'weight':
            return line.weight
        elif self.allocation_method == 'volume':
            return line.volume
        return 0.0

    def _apply_product_costs(self):
        """Update product standard prices with calculated landing costs."""
        self.ensure_one()
        for line in self.line_ids:
            if line.product_id and line.total_unit_cost:
                old_price = line.product_id.standard_price
                line.product_id.standard_price = line.total_unit_cost
                line.product_id.message_post(
                    body=_(
                        'Standard price updated from %(old)s to %(new)s '
                        'via Landing Cost %(ref)s.',
                        old=old_price,
                        new=line.total_unit_cost,
                        ref=self.name,
                    )
                )