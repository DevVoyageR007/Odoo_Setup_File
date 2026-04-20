# -*- coding: utf-8 -*-

from odoo.tests import common
from odoo.exceptions import ValidationError


class TestHrEmployee(common.TransactionCase):

    def setUp(self):
        super().setUp()
        self.employee = self.env['hr.employee'].create({
            'name': 'Test Employee BD',
            'employment_type': 'probation',
            'nid_number': '1234567890123',
        })

    def test_employee_code_generated(self):
        """Employee code should be auto-generated."""
        self.assertNotEqual(self.employee.employee_code, 'New')

    def test_nid_validation_valid(self):
        """Valid NID lengths (10, 13, 17) should pass."""
        self.employee.nid_number = '1234567890'
        self.assertEqual(self.employee.nid_number, '1234567890')

    def test_nid_validation_invalid(self):
        """Invalid NID length should raise ValidationError."""
        with self.assertRaises(ValidationError):
            self.employee.nid_number = '12345'
            self.employee._check_nid_number()

    def test_years_of_service(self):
        """Years of service should compute from joining date."""
        from datetime import date
        self.employee.joining_date = date(2020, 1, 1)
        self.assertGreater(self.employee.years_of_service, 0)

    def test_gratuity_eligible(self):
        """Employee with 5+ years should be gratuity eligible."""
        from datetime import date
        self.employee.joining_date = date(2015, 1, 1)
        self.assertTrue(self.employee.gratuity_eligible)

    def test_gratuity_not_eligible(self):
        """Employee with less than 5 years should not be eligible."""
        from datetime import date
        self.employee.joining_date = date(2024, 1, 1)
        self.assertFalse(self.employee.gratuity_eligible)

    def test_probation_status(self):
        """Probation employee should be on probation."""
        self.employee.employment_type = 'probation'
        self.assertTrue(self.employee.is_on_probation)

    def test_permanent_not_probation(self):
        """Permanent employee should not be on probation."""
        self.employee.employment_type = 'permanent'
        self.assertFalse(self.employee.is_on_probation)