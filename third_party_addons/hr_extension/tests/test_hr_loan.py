# -*- coding: utf-8 -*-

from odoo.tests import common
from odoo.exceptions import UserError


class TestHrLoan(common.TransactionCase):

    def setUp(self):
        super().setUp()
        self.employee = self.env['hr.employee'].create({
            'name': 'Loan Test Employee',
        })
        self.loan = self.env['sd.hr.loan'].create({
            'employee_id': self.employee.id,
            'loan_type': 'personal',
            'loan_amount': 50000,
            'interest_rate': 0,
            'tenure_months': 10,
        })

    def test_loan_reference_generated(self):
        """Loan reference should be auto-generated."""
        self.assertNotEqual(self.loan.name, 'New')

    def test_emi_calculation_no_interest(self):
        """EMI without interest = principal / tenure."""
        self.assertAlmostEqual(self.loan.emi_amount, 5000.0)

    def test_emi_calculation_with_interest(self):
        """EMI with interest should be computed via formula."""
        self.loan.write({'interest_rate': 12.0, 'tenure_months': 12})
        self.assertGreater(self.loan.emi_amount, 0)

    def test_total_payable(self):
        """Total payable = EMI * tenure."""
        self.assertAlmostEqual(self.loan.total_payable, 50000.0)

    def test_initial_balance(self):
        """Initial balance should equal loan amount."""
        self.assertEqual(self.loan.balance, 50000.0)

    def test_action_submit(self):
        """Submit should change state to submitted."""
        self.loan.action_submit()
        self.assertEqual(self.loan.state, 'submitted')

    def test_action_approve(self):
        """Approve should set approval date."""
        self.loan.action_submit()
        self.loan.action_approve()
        self.assertEqual(self.loan.state, 'approved')
        self.assertTrue(self.loan.approval_date)

    def test_action_close_with_balance(self):
        """Cannot close loan with outstanding balance."""
        self.loan.action_submit()
        self.loan.action_approve()
        self.loan.action_disburse()
        with self.assertRaises(UserError):
            self.loan.action_close()

    def test_action_close_zero_balance(self):
        """Can close loan with zero balance."""
        self.loan.action_submit()
        self.loan.action_approve()
        self.loan.action_disburse()
        self.loan.balance = 0
        self.loan.action_close()
        self.assertEqual(self.loan.state, 'closed')