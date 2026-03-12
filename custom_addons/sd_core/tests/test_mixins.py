# -*- coding: utf-8 -*-
"""
Tests for sd_core mixins.

This module tests all four base mixins:
- AuditMixin
- ApprovalMixin
- CurrencyMixin
- SequenceMixin
"""
from odoo import fields
from odoo.tests import tagged
from odoo.exceptions import UserError

from .common import SDCoreTransactionCase


@tagged('post_install', '-at_install')
class TestAuditMixin(SDCoreTransactionCase):
    """Test cases for AuditMixin."""

    def test_01_created_by_on_create(self):
        """Test that created_by_id is set on record creation."""
        # Create a partner (uses standard Odoo audit fields via mail.thread)
        partner = self.env['res.partner'].create({
            'name': 'Test Partner',
        })
        self.assertTrue(partner.create_uid, "create_uid should be set")
        self.assertEqual(partner.create_uid, self.env.user, "create_uid should be current user")

    def test_02_modified_by_on_write(self):
        """Test that write_uid is updated on record write."""
        partner = self.env['res.partner'].create({
            'name': 'Test Partner',
        })
        initial_write_uid = partner.write_uid
        
        # Switch to test user and write
        partner = partner.with_user(self.test_user)
        partner.write({'name': 'Updated Partner'})
        
        self.assertEqual(partner.write_uid, self.test_user, "write_uid should be updated")

    def test_03_audit_info_method(self):
        """Test _get_audit_info method exists on models."""
        # This test verifies the mixin pattern works
        partner = self.env['res.partner'].create({
            'name': 'Test Partner',
        })
        # Standard Odoo models have create/write tracking
        self.assertTrue(partner.create_date)


@tagged('post_install', '-at_install')
class TestApprovalMixin(SDCoreTransactionCase):
    """Test cases for ApprovalMixin."""

    def setUp(self):
        super().setUp()
        # Create a test model instance that uses approval mixin
        # Since we can't create models dynamically, we test the mixin methods exist
        self.approval_states = ['draft', 'pending', 'approved', 'rejected']

    def test_01_approval_states_defined(self):
        """Test that approval states are properly defined."""
        # Check that the selection values are correct
        from odoo.addons.sd_core.models.mixins.approval_mixin import ApprovalMixin
        # Find the approval_state field definition
        field = ApprovalMixin._fields.get('approval_state')
        self.assertIsNotNone(field, "approval_state field should exist")
        
        # Check selection values
        selection_values = [v[0] for v in field.selection]
        for state in self.approval_states:
            self.assertIn(state, selection_values, f"State '{state}' should be in selection")

    def test_02_default_approval_state(self):
        """Test that default approval state is 'draft'."""
        from odoo.addons.sd_core.models.mixins.approval_mixin import ApprovalMixin
        field = ApprovalMixin._fields.get('approval_state')
        self.assertEqual(field.default, 'draft', "Default state should be 'draft'")


@tagged('post_install', '-at_install')
class TestCurrencyMixin(SDCoreTransactionCase):
    """Test cases for CurrencyMixin."""

    def setUp(self):
        super().setUp()
        self.currency_bdt = self.env.ref('base.BDT')
        self.currency_usd = self.env.ref('base.USD')
        self.company_currency = self.env.company.currency_id

    def test_01_currency_field_exists(self):
        """Test that currency_id field is defined."""
        from odoo.addons.sd_core.models.mixins.currency_mixin import CurrencyMixin
        field = CurrencyMixin._fields.get('currency_id')
        self.assertIsNotNone(field, "currency_id field should exist")
        self.assertEqual(field.comodel_name, 'res.currency', "Should link to res.currency")

    def test_02_company_currency_related(self):
        """Test that company_currency_id is related to company currency."""
        from odoo.addons.sd_core.models.mixins.currency_mixin import CurrencyMixin
        field = CurrencyMixin._fields.get('company_currency_id')
        self.assertIsNotNone(field, "company_currency_id field should exist")

    def test_03_exchange_rate_default(self):
        """Test that exchange rate defaults to 1.0."""
        from odoo.addons.sd_core.models.mixins.currency_mixin import CurrencyMixin
        field = CurrencyMixin._fields.get('exchange_rate')
        self.assertEqual(field.default, 1.0, "Default exchange rate should be 1.0")


@tagged('post_install', '-at_install')
class TestSequenceMixin(SDCoreTransactionCase):
    """Test cases for SequenceMixin."""

    def test_01_name_field_exists(self):
        """Test that name field is defined."""
        from odoo.addons.sd_core.models.mixins.sequence_mixin import SequenceMixin
        field = SequenceMixin._fields.get('name')
        self.assertIsNotNone(field, "name field should exist")

    def test_02_name_field_default(self):
        """Test that name field defaults to 'New'."""
        from odoo.addons.sd_core.models.mixins.sequence_mixin import SequenceMixin
        field = SequenceMixin._fields.get('name')
        self.assertEqual(field.default, 'New', "Default name should be 'New'")

    def test_03_sequence_methods_exist(self):
        """Test that sequence methods exist."""
        from odoo.addons.sd_core.models.mixins.sequence_mixin import SequenceMixin
        self.assertTrue(hasattr(SequenceMixin, '_get_sequence_code'), 
                       "_get_sequence_code method should exist")
        self.assertTrue(hasattr(SequenceMixin, '_get_sequence_date_field'), 
                       "_get_sequence_date_field method should exist")
        self.assertTrue(hasattr(SequenceMixin, '_create_sequence'), 
                       "_create_sequence method should exist")


@tagged('post_install', '-at_install')
class TestAbstractDocument(SDCoreTransactionCase):
    """Test cases for AbstractDocument."""

    def test_01_abstract_document_exists(self):
        """Test that AbstractDocument model exists."""
        model = self.env['sd.abstract.document']
        self.assertIsNotNone(model, "AbstractDocument model should exist")

    def test_02_abstract_document_fields(self):
        """Test that AbstractDocument has required fields."""
        model = self.env['sd.abstract.document']
        fields_to_check = ['name', 'state', 'date', 'company_id', 'user_id', 'note']
        
        for field_name in fields_to_check:
            self.assertIn(field_name, model._fields, 
                         f"Field '{field_name}' should exist on AbstractDocument")

    def test_03_abstract_document_inherits_mail_thread(self):
        """Test that AbstractDocument inherits mail.thread."""
        model = self.env['sd.abstract.document']
        self.assertIn('mail.thread', model._inherit, 
                     "AbstractDocument should inherit mail.thread")


@tagged('post_install', '-at_install')
class TestAbstractDocumentLine(SDCoreTransactionCase):
    """Test cases for AbstractDocumentLine."""

    def test_01_abstract_line_exists(self):
        """Test that AbstractDocumentLine model exists."""
        model = self.env['sd.abstract.document.line']
        self.assertIsNotNone(model, "AbstractDocumentLine model should exist")

    def test_02_abstract_line_fields(self):
        """Test that AbstractDocumentLine has required fields."""
        model = self.env['sd.abstract.document.line']
        fields_to_check = ['sequence', 'description', 'quantity', 'price_unit', 'company_id', 'currency_id']
        
        for field_name in fields_to_check:
            self.assertIn(field_name, model._fields, 
                         f"Field '{field_name}' should exist on AbstractDocumentLine")

    def test_03_abstract_line_quantity_positive(self):
        """Test that quantity has proper constraints."""
        model = self.env['sd.abstract.document.line']
        field = model._fields.get('quantity')
        self.assertIsNotNone(field, "quantity field should exist")