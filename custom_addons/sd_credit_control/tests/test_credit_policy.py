# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase


class TestCreditPolicy(TransactionCase):
    """Test credit policy and follow-up level functionality."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.policy = cls.env['sd.credit.policy'].create({
            'name': 'Test Policy',
        })
        cls.policy_line_1 = cls.env['sd.credit.policy.line'].create({
            'policy_id': cls.policy.id,
            'level': 1,
            'name': 'First Reminder',
            'days_overdue': 7,
            'channel': 'email',
        })
        cls.policy_line_2 = cls.env['sd.credit.policy.line'].create({
            'policy_id': cls.policy.id,
            'level': 2,
            'name': 'Urgent Notice',
            'days_overdue': 30,
            'channel': 'letter',
            'block_sales': True,
        })

    def test_policy_creation(self):
        """Test policy is created correctly."""
        self.assertEqual(self.policy.name, 'Test Policy')
        self.assertTrue(self.policy.active)
        self.assertEqual(len(self.policy.line_ids), 2)

    def test_policy_line_ordering(self):
        """Test policy lines are ordered by level."""
        levels = self.policy.line_ids.mapped('level')
        self.assertEqual(levels, [1, 2])

    def test_policy_line_defaults(self):
        """Test policy line defaults."""
        self.assertFalse(self.policy_line_1.block_sales)
        self.assertTrue(self.policy_line_2.block_sales)
        self.assertEqual(self.policy_line_1.channel, 'email')
        self.assertEqual(self.policy_line_2.channel, 'letter')

    def test_default_policy_loaded(self):
        """Test that the default policy from data is loaded."""
        default_policy = self.env.ref(
            'sd_credit_control.credit_policy_standard',
            raise_if_not_found=False,
        )
        self.assertTrue(default_policy, 'Default credit policy should be loaded')
        if default_policy:
            self.assertEqual(len(default_policy.line_ids), 5)

    def test_partner_count(self):
        """Test partner count computation."""
        partner = self.env['res.partner'].create({
            'name': 'Test Customer',
            'credit_policy_id': self.policy.id,
            'customer_rank': 1,
        })
        self.assertEqual(self.policy.partner_count, 1)

    def test_action_view_partners(self):
        """Test partner view action."""
        action = self.policy.action_view_partners()
        self.assertEqual(action['res_model'], 'res.partner')
        self.assertIn(('credit_policy_id', '=', self.policy.id), action['domain'])