# -*- coding: utf-8 -*-
from odoo.tests.common import TransactionCase


class TestPartnerCredit(TransactionCase):
    """Test partner credit scoring, aging, and hold functionality."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({
            'name': 'Test Credit Customer',
            'customer_rank': 1,
        })

    def test_default_values(self):
        """Test default credit values for new partner."""
        self.assertFalse(self.partner.credit_hold)
        self.assertEqual(self.partner.payment_score, 50)
        self.assertEqual(self.partner.risk_category, 'medium')

    def test_credit_hold_action(self):
        """Test placing partner on credit hold."""
        self.partner.action_credit_hold()
        self.assertTrue(self.partner.credit_hold)

    def test_release_credit_hold(self):
        """Test releasing credit hold."""
        self.partner.action_credit_hold()
        self.assertTrue(self.partner.credit_hold)
        self.partner.action_release_credit_hold()
        self.assertFalse(self.partner.credit_hold)

    def test_credit_hold_sets_blocked(self):
        """Test that credit hold changes risk category to blocked."""
        self.partner.action_credit_hold()
        self.assertEqual(self.partner.risk_category, 'blocked')

    def test_pending_so_amount_empty(self):
        """Test pending SO amount is 0 when no sale orders."""
        self.assertEqual(self.partner.pending_so_amount, 0.0)

    def test_total_credit_exposure_no_so(self):
        """Test total exposure equals credit when no pending SOs."""
        self.assertEqual(self.partner.total_credit_exposure, self.partner.credit)

    def test_aging_empty(self):
        """Test aging is 0 when no overdue invoices."""
        self.assertEqual(self.partner.aging_0_30, 0.0)
        self.assertEqual(self.partner.aging_31_60, 0.0)
        self.assertEqual(self.partner.aging_61_90, 0.0)
        self.assertEqual(self.partner.aging_90_plus, 0.0)
        self.assertEqual(self.partner.aging_total_overdue, 0.0)

    def test_credit_policy_assignment(self):
        """Test assigning a credit policy to partner."""
        policy = self.env['sd.credit.policy'].create({
            'name': 'Test Policy for Assignment',
        })
        self.partner.credit_policy_id = policy.id
        self.assertEqual(self.partner.credit_policy_id, policy)