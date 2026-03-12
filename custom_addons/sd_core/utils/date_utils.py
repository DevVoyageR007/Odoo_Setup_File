# -*- coding: utf-8 -*-
"""
Date utility functions for Smart Distribution ERP.

This module provides common date manipulation functions
specific to Bangladesh business requirements.
"""
from datetime import date, datetime, timedelta
from dateutil.relativedelta import relativedelta


def get_fiscal_year_dates(ref_date=None, company=None):
    """
    Get fiscal year start and end dates for Bangladesh (July-June).

    Args:
        ref_date: Reference date. Defaults to today.
        company: Company record. Uses company fiscal settings if available.

    Returns:
        tuple: (start_date, end_date)

    Example:
        >>> get_fiscal_year_dates(date(2026, 9, 15))
        (date(2026, 7, 1), date(2027, 6, 30))
    """
    ref_date = ref_date or date.today()

    # Bangladesh fiscal year: July 1 - June 30
    if ref_date.month >= 7:
        start = date(ref_date.year, 7, 1)
        end = date(ref_date.year + 1, 6, 30)
    else:
        start = date(ref_date.year - 1, 7, 1)
        end = date(ref_date.year, 6, 30)

    return (start, end)


def get_fiscal_quarter(ref_date=None):
    """
    Get fiscal quarter for given date.

    Bangladesh fiscal quarters:
        Q1: July - September
        Q2: October - December
        Q3: January - March
        Q4: April - June

    Args:
        ref_date: Reference date. Defaults to today.

    Returns:
        int: Quarter number (1-4)
    """
    ref_date = ref_date or date.today()
    month = ref_date.month

    if month in (7, 8, 9):
        return 1
    elif month in (10, 11, 12):
        return 2
    elif month in (1, 2, 3):
        return 3
    else:
        return 4


def format_date_bd(ref_date):
    """
    Format date in Bangladesh format (DD/MM/YYYY).

    Args:
        ref_date: Date to format

    Returns:
        str: Formatted date string
    """
    if not ref_date:
        return ''
    if isinstance(ref_date, str):
        try:
            ref_date = datetime.strptime(ref_date, '%Y-%m-%d').date()
        except ValueError:
            return ref_date
    return ref_date.strftime('%d/%m/%Y')


def parse_date_bd(date_string):
    """
    Parse Bangladesh format date string (DD/MM/YYYY).

    Args:
        date_string: Date string in DD/MM/YYYY format

    Returns:
        date: Parsed date object

    Raises:
        ValueError: If date string is invalid
    """
    if not date_string:
        return None
    return datetime.strptime(date_string, '%d/%m/%Y').date()


def add_business_days(start_date, days, holidays=None):
    """
    Add business days to a date, excluding weekends and holidays.

    Bangladesh weekend: Friday, Saturday

    Args:
        start_date: Starting date
        days: Number of business days to add
        holidays: List of holiday dates to exclude

    Returns:
        date: Resulting date
    """
    holidays = holidays or []
    current = start_date
    remaining = days

    while remaining > 0:
        current += timedelta(days=1)
        # Friday = 4, Saturday = 5 (Bangladesh weekend)
        if current.weekday() not in (4, 5) and current not in holidays:
            remaining -= 1

    return current


def get_age_days(ref_date):
    """
    Get number of days from date to today.

    Args:
        ref_date: Reference date

    Returns:
        int: Number of days (positive if in past)
    """
    if not ref_date:
        return 0
    if isinstance(ref_date, str):
        ref_date = datetime.strptime(ref_date.split(' ')[0], '%Y-%m-%d').date()
    return (date.today() - ref_date).days


def get_month_range(ref_date=None):
    """
    Get first and last day of month.

    Args:
        ref_date: Reference date. Defaults to today.

    Returns:
        tuple: (first_day, last_day)
    """
    ref_date = ref_date or date.today()
    first_day = ref_date.replace(day=1)
    last_day = (first_day + relativedelta(months=1)) - timedelta(days=1)
    return (first_day, last_day)


def is_weekend_bd(ref_date):
    """
    Check if date is a weekend in Bangladesh.

    Args:
        ref_date: Date to check

    Returns:
        bool: True if Friday or Saturday
    """
    return ref_date.weekday() in (4, 5)


def get_quarter_dates(ref_date=None):
    """
    Get start and end dates of the fiscal quarter.

    Args:
        ref_date: Reference date. Defaults to today.

    Returns:
        tuple: (quarter_start, quarter_end)
    """
    ref_date = ref_date or date.today()
    quarter = get_fiscal_quarter(ref_date)
    fiscal_year_start, _ = get_fiscal_year_dates(ref_date)

    if quarter == 1:
        quarter_start = fiscal_year_start
        quarter_end = fiscal_year_start + relativedelta(months=3) - timedelta(days=1)
    elif quarter == 2:
        quarter_start = fiscal_year_start + relativedelta(months=3)
        quarter_end = fiscal_year_start + relativedelta(months=6) - timedelta(days=1)
    elif quarter == 3:
        quarter_start = fiscal_year_start + relativedelta(months=6)
        quarter_end = fiscal_year_start + relativedelta(months=9) - timedelta(days=1)
    else:
        quarter_start = fiscal_year_start + relativedelta(months=9)
        quarter_end = fiscal_year_start + relativedelta(months=12) - timedelta(days=1)

    return (quarter_start, quarter_end)