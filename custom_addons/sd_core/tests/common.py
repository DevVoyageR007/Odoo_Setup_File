# -*- coding: utf-8 -*-
"""
Common test base classes for sd_core module tests.
"""
from odoo.tests import TransactionCase, BaseCase


class SDCoreTestBase(BaseCase):
    """Base test class for non-transaction tests (utility functions)."""
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.test_date_strings = {
            'valid_bd_format': '15/03/2026',
            'invalid_bd_format': '2026/03/15',
            'valid_iso': '2026-03-15',
        }


class SDCoreTransactionCase(TransactionCase):
    """Base transaction test class for sd_core module tests."""
    
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        
        # Create test company
        cls.test_company = cls.env['res.company'].create({
            'name': 'Test Company BD',
            'currency_id': cls.env.ref('base.BDT').id or cls.env.company.currency_id.id,
        })
        
        # Create test user
        cls.test_user = cls.env['res.users'].create({
            'name': 'Test User',
            'login': 'test_user_sd_core',
            'email': 'test@example.com',
            'company_id': cls.test_company.id,
            'company_ids': [(4, cls.test_company.id)],
        })
        
        # Get test groups
        cls.group_sd_user = cls.env.ref('sd_core.group_sd_user')
        cls.group_sd_manager = cls.env.ref('sd_core.group_sd_manager')
        cls.group_sd_admin = cls.env.ref('sd_core.group_sd_admin')