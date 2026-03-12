# -*- coding: utf-8 -*-
"""
Tests for sd_core utility functions.

This module tests all utility modules:
- date_utils.py
- number_utils.py
- validation_utils.py
- system_params.py
"""
from datetime import date, datetime, timedelta
from odoo.tests import tagged

from .common import SDCoreTestBase, SDCoreTransactionCase
from odoo.addons.sd_core.utils import date_utils, number_utils, validation_utils


@tagged('post_install', '-at_install')
class TestDateUtils(SDCoreTestBase):
    """Test cases for date_utils module."""

    def test_01_get_fiscal_year_dates_july(self):
        """Test fiscal year dates for July (start of BD FY)."""
        ref_date = date(2026, 7, 15)
        start, end = date_utils.get_fiscal_year_dates(ref_date)
        
        self.assertEqual(start, date(2026, 7, 1), "FY should start July 1, 2026")
        self.assertEqual(end, date(2027, 6, 30), "FY should end June 30, 2027")

    def test_02_get_fiscal_year_dates_january(self):
        """Test fiscal year dates for January (middle of BD FY)."""
        ref_date = date(2026, 1, 15)
        start, end = date_utils.get_fiscal_year_dates(ref_date)
        
        self.assertEqual(start, date(2025, 7, 1), "FY should start July 1, 2025")
        self.assertEqual(end, date(2026, 6, 30), "FY should end June 30, 2026")

    def test_03_get_fiscal_year_dates_june(self):
        """Test fiscal year dates for June (end of BD FY)."""
        ref_date = date(2026, 6, 15)
        start, end = date_utils.get_fiscal_year_dates(ref_date)
        
        self.assertEqual(start, date(2025, 7, 1), "FY should start July 1, 2025")
        self.assertEqual(end, date(2026, 6, 30), "FY should end June 30, 2026")

    def test_04_get_fiscal_quarter_q1(self):
        """Test fiscal quarter for July-September (Q1)."""
        for month in [7, 8, 9]:
            ref_date = date(2026, month, 15)
            quarter = date_utils.get_fiscal_quarter(ref_date)
            self.assertEqual(quarter, 1, f"Month {month} should be Q1")

    def test_05_get_fiscal_quarter_q2(self):
        """Test fiscal quarter for October-December (Q2)."""
        for month in [10, 11, 12]:
            ref_date = date(2026, month, 15)
            quarter = date_utils.get_fiscal_quarter(ref_date)
            self.assertEqual(quarter, 2, f"Month {month} should be Q2")

    def test_06_get_fiscal_quarter_q3(self):
        """Test fiscal quarter for January-March (Q3)."""
        for month in [1, 2, 3]:
            ref_date = date(2026, month, 15)
            quarter = date_utils.get_fiscal_quarter(ref_date)
            self.assertEqual(quarter, 3, f"Month {month} should be Q3")

    def test_07_get_fiscal_quarter_q4(self):
        """Test fiscal quarter for April-June (Q4)."""
        for month in [4, 5, 6]:
            ref_date = date(2026, month, 15)
            quarter = date_utils.get_fiscal_quarter(ref_date)
            self.assertEqual(quarter, 4, f"Month {month} should be Q4")

    def test_08_format_date_bd(self):
        """Test BD date formatting."""
        ref_date = date(2026, 3, 15)
        formatted = date_utils.format_date_bd(ref_date)
        self.assertEqual(formatted, '15/03/2026', "Date should be DD/MM/YYYY format")

    def test_09_parse_date_bd(self):
        """Test BD date parsing."""
        date_string = '15/03/2026'
        parsed = date_utils.parse_date_bd(date_string)
        self.assertEqual(parsed, date(2026, 3, 15), "Should parse DD/MM/YYYY format")

    def test_10_add_business_days(self):
        """Test adding business days (excluding Friday/Saturday)."""
        # Monday
        start_date = date(2026, 3, 9)  # Monday
        result = date_utils.add_business_days(start_date, 5)
        # 5 business days from Monday = next Monday (skipping Fri/Sat)
        self.assertEqual(result, date(2026, 3, 16), "5 business days from Monday")

    def test_11_get_age_days(self):
        """Test age calculation in days."""
        today = date.today()
        past_date = today - timedelta(days=10)
        age = date_utils.get_age_days(past_date)
        self.assertEqual(age, 10, "Age should be 10 days")

    def test_12_is_weekend_bd(self):
        """Test Bangladesh weekend detection."""
        # Friday
        friday = date(2026, 3, 13)  # Friday
        self.assertTrue(date_utils.is_weekend_bd(friday), "Friday is weekend")
        
        # Saturday
        saturday = date(2026, 3, 14)  # Saturday
        self.assertTrue(date_utils.is_weekend_bd(saturday), "Saturday is weekend")
        
        # Sunday (not weekend in BD)
        sunday = date(2026, 3, 15)  # Sunday
        self.assertFalse(date_utils.is_weekend_bd(sunday), "Sunday is not weekend")


@tagged('post_install', '-at_install')
class TestNumberUtils(SDCoreTestBase):
    """Test cases for number_utils module."""

    def test_01_format_currency_bd_basic(self):
        """Test basic BD currency formatting."""
        formatted = number_utils.format_currency_bd(1234567.89, show_symbol=False)
        self.assertIn('12,34,567.89', formatted, "Should use Indian/Bangladesh numbering")

    def test_02_format_currency_bd_with_symbol(self):
        """Test BD currency formatting with symbol."""
        formatted = number_utils.format_currency_bd(1000, show_symbol=True)
        self.assertIn('৳', formatted, "Should contain BDT symbol")

    def test_03_round_bd_basic(self):
        """Test Bangladesh rounding."""
        result = number_utils.round_bd(123.456, precision=2)
        self.assertEqual(result, 123.46, "Should round to 2 decimal places")

    def test_04_round_bd_half_up(self):
        """Test banker's rounding."""
        result = number_utils.round_bd(123.455, precision=2)
        self.assertEqual(result, 123.46, "Should round half up")

    def test_05_amount_to_words_bd_basic(self):
        """Test amount to words conversion."""
        words = number_utils.amount_to_words_bd(12345, currency='BDT')
        self.assertIn('Taka', words, "Should contain 'Taka'")
        self.assertIn('Twelve', words, "Should contain number words")

    def test_06_amount_to_words_bd_with_paisa(self):
        """Test amount to words with decimal."""
        words = number_utils.amount_to_words_bd(12345.67, currency='BDT')
        self.assertIn('Paisa', words, "Should contain 'Paisa'")
        self.assertIn('Only', words, "Should end with 'Only'")

    def test_07_calculate_percentage_basic(self):
        """Test percentage calculation."""
        result = number_utils.calculate_percentage(25, 100)
        self.assertEqual(result, 25.0, "25/100 should be 25%")

    def test_08_calculate_percentage_zero_total(self):
        """Test percentage calculation with zero total."""
        result = number_utils.calculate_percentage(25, 0)
        self.assertEqual(result, 0.0, "Should return 0 for zero total")

    def test_09_calculate_vat_additional(self):
        """Test VAT calculation (additional)."""
        base, vat, total = number_utils.calculate_vat(100, rate=0.15, included=False)
        self.assertEqual(base, 100.0, "Base should be 100")
        self.assertEqual(vat, 15.0, "VAT should be 15")
        self.assertEqual(total, 115.0, "Total should be 115")

    def test_10_calculate_vat_included(self):
        """Test VAT calculation (included)."""
        base, vat, total = number_utils.calculate_vat(115, rate=0.15, included=True)
        self.assertAlmostEqual(base, 100.0, places=2, msg="Base should be ~100")
        self.assertAlmostEqual(vat, 15.0, places=2, msg="VAT should be ~15")
        self.assertEqual(total, 115.0, "Total should be 115")


@tagged('post_install', '-at_install')
class TestValidationUtils(SDCoreTestBase):
    """Test cases for validation_utils module."""

    def test_01_validate_tin_valid(self):
        """Test valid TIN validation."""
        is_valid, result = validation_utils.validate_tin('123456789012')
        self.assertTrue(is_valid, "12-digit TIN should be valid")
        self.assertEqual(result, '123456789012', "Should return cleaned TIN")

    def test_02_validate_tin_invalid_length(self):
        """Test invalid TIN length."""
        is_valid, result = validation_utils.validate_tin('123456')
        self.assertFalse(is_valid, "6-digit TIN should be invalid")
        self.assertIn('12 digits', result, "Error should mention 12 digits")

    def test_03_validate_tin_with_spaces(self):
        """Test TIN with spaces."""
        is_valid, result = validation_utils.validate_tin('1234 5678 9012')
        self.assertTrue(is_valid, "TIN with spaces should be valid after cleaning")
        self.assertEqual(result, '123456789012', "Should remove spaces")

    def test_04_validate_bin_valid_13digit(self):
        """Test valid 13-digit BIN validation."""
        is_valid, result = validation_utils.validate_bin('1234567890123')
        self.assertTrue(is_valid, "13-digit BIN should be valid")

    def test_05_validate_bin_valid_9digit(self):
        """Test valid 9-digit BIN validation."""
        is_valid, result = validation_utils.validate_bin('123456789')
        self.assertTrue(is_valid, "9-digit BIN should be valid")

    def test_06_validate_bin_invalid(self):
        """Test invalid BIN validation."""
        is_valid, result = validation_utils.validate_bin('12345')
        self.assertFalse(is_valid, "5-digit BIN should be invalid")

    def test_07_validate_phone_bd_mobile(self):
        """Test Bangladesh mobile number validation."""
        is_valid, result = validation_utils.validate_phone_bd('01712345678')
        self.assertTrue(is_valid, "Valid mobile number")
        self.assertIn('+880', result, "Should format with country code")

    def test_08_validate_phone_bd_with_country_code(self):
        """Test Bangladesh phone with country code."""
        is_valid, result = validation_utils.validate_phone_bd('+8801712345678')
        self.assertTrue(is_valid, "Valid mobile with country code")

    def test_09_validate_phone_bd_invalid(self):
        """Test invalid phone number."""
        is_valid, result = validation_utils.validate_phone_bd('12345')
        self.assertFalse(is_valid, "Invalid phone should fail")

    def test_10_validate_email_valid(self):
        """Test valid email validation."""
        is_valid, result = validation_utils.validate_email('test@example.com')
        self.assertTrue(is_valid, "Valid email should pass")
        self.assertEqual(result, 'test@example.com', "Should be lowercase")

    def test_11_validate_email_invalid(self):
        """Test invalid email validation."""
        is_valid, result = validation_utils.validate_email('invalid-email')
        self.assertFalse(is_valid, "Invalid email should fail")

    def test_12_validate_hs_code_valid(self):
        """Test valid HS code."""
        is_valid, result = validation_utils.validate_hs_code('8471.30')
        self.assertTrue(is_valid, "Valid HS code")
        self.assertEqual(result, '847130', "Should remove dots")

    def test_13_sanitize_filename(self):
        """Test filename sanitization."""
        result = validation_utils.sanitize_filename('../../../etc/passwd')
        self.assertNotIn('/', result, "Should remove path separators")
        self.assertNotIn('..', result, "Should remove parent directory references")


@tagged('post_install', '-at_install')
class TestSystemParams(SDCoreTransactionCase):
    """Test cases for system_params module."""

    def test_01_get_param_string(self):
        """Test getting string parameter."""
        from odoo.addons.sd_core.utils import system_params
        
        # Set a test parameter
        system_params.set_param(self.env, 'test.sd_core.param', 'test_value')
        
        # Get the parameter
        result = system_params.get_param(self.env, 'test.sd_core.param')
        self.assertEqual(result, 'test_value', "Should return set value")

    def test_02_get_param_int(self):
        """Test getting integer parameter."""
        from odoo.addons.sd_core.utils import system_params
        
        system_params.set_param(self.env, 'test.sd_core.int', '42')
        result = system_params.get_param(self.env, 'test.sd_core.int', param_type=int)
        self.assertEqual(result, 42, "Should return integer 42")

    def test_03_get_param_float(self):
        """Test getting float parameter."""
        from odoo.addons.sd_core.utils import system_params
        
        system_params.set_param(self.env, 'test.sd_core.float', '3.14')
        result = system_params.get_param(self.env, 'test.sd_core.float', param_type=float)
        self.assertAlmostEqual(result, 3.14, places=2, msg="Should return float 3.14")

    def test_04_get_param_bool(self):
        """Test getting boolean parameter."""
        from odoo.addons.sd_core.utils import system_params
        
        system_params.set_param(self.env, 'test.sd_core.bool', 'true')
        result = system_params.get_param(self.env, 'test.sd_core.bool', param_type=bool)
        self.assertTrue(result, "Should return True")

    def test_05_get_param_default(self):
        """Test getting parameter with default."""
        from odoo.addons.sd_core.utils import system_params
        
        result = system_params.get_param(self.env, 'nonexistent.param', default='default_value')
        self.assertEqual(result, 'default_value', "Should return default value")

    def test_06_get_vat_rate(self):
        """Test getting VAT rate."""
        from odoo.addons.sd_core.utils import system_params
        
        result = system_params.get_vat_rate(self.env, 'standard')
        self.assertIsNotNone(result, "Should return VAT rate")
        self.assertIsInstance(result, float, "Should be float")