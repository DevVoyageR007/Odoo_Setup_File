# -*- coding: utf-8 -*-
"""
Number utility functions for Smart Distribution ERP.

This module provides common number formatting and calculation
functions specific to Bangladesh business requirements.
"""
from decimal import Decimal, ROUND_HALF_UP


def format_currency_bd(amount, currency='BDT', show_symbol=True):
    """
    Format amount with Bangladesh locale.

    Args:
        amount: Amount to format
        currency: Currency code
        show_symbol: Whether to show currency symbol

    Returns:
        str: Formatted amount string

    Example:
        >>> format_currency_bd(1234567.89)
        '৳ 12,34,567.89'
    """
    if amount is None:
        return ''

    # Bangladesh uses Indian numbering system
    # 12,34,567.89 (not 1,234,567.89)
    amount = float(amount)
    is_negative = amount < 0
    amount = abs(amount)

    # Split integer and decimal parts
    integer_part = int(amount)
    decimal_part = round((amount - integer_part) * 100)

    # Format integer part with Indian/Bangladesh grouping
    str_int = str(integer_part)
    if len(str_int) > 3:
        # First group of 3, then groups of 2
        result = str_int[-3:]
        str_int = str_int[:-3]
        while str_int:
            result = str_int[-2:] + ',' + result
            str_int = str_int[:-2]
    else:
        result = str_int

    # Add decimal
    formatted = f"{result}.{decimal_part:02d}"

    # Add sign
    if is_negative:
        formatted = '-' + formatted

    # Add currency symbol
    if show_symbol:
        symbols = {
            'BDT': '৳',
            'USD': '$',
            'EUR': '€',
        }
        symbol = symbols.get(currency, currency + ' ')
        formatted = f"{symbol} {formatted}"

    return formatted


def round_bd(amount, precision=2):
    """
    Round amount for Bangladesh accounting (banker's rounding).

    Args:
        amount: Amount to round
        precision: Decimal places

    Returns:
        float: Rounded amount
    """
    if amount is None:
        return 0.0
    d = Decimal(str(amount))
    return float(d.quantize(
        Decimal(10) ** -precision,
        rounding=ROUND_HALF_UP
    ))


def amount_to_words_bd(amount, currency='BDT'):
    """
    Convert amount to words in Bangladesh style.

    Args:
        amount: Amount to convert
        currency: Currency code

    Returns:
        str: Amount in words

    Example:
        >>> amount_to_words_bd(12345.67)
        'Taka Twelve Thousand Three Hundred Forty Five and Paisa Sixty Seven Only'
    """
    if amount is None or amount == 0:
        return 'Zero'

    # Define words
    ones = [
        '', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven',
        'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen',
        'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen',
        'Nineteen'
    ]
    tens = [
        '', '', 'Twenty', 'Thirty', 'Forty', 'Fifty', 'Sixty',
        'Seventy', 'Eighty', 'Ninety'
    ]

    def number_to_words(n):
        if n < 20:
            return ones[n]
        elif n < 100:
            return tens[n // 10] + ('' if n % 10 == 0 else ' ' + ones[n % 10])
        elif n < 1000:
            return ones[n // 100] + ' Hundred' + (
                '' if n % 100 == 0 else ' ' + number_to_words(n % 100)
            )
        elif n < 100000:
            return number_to_words(n // 1000) + ' Thousand' + (
                '' if n % 1000 == 0 else ' ' + number_to_words(n % 1000)
            )
        elif n < 10000000:
            return number_to_words(n // 100000) + ' Lakh' + (
                '' if n % 100000 == 0 else ' ' + number_to_words(n % 100000)
            )
        else:
            return number_to_words(n // 10000000) + ' Crore' + (
                '' if n % 10000000 == 0 else ' ' + number_to_words(n % 10000000)
            )

    # Split integer and decimal
    amount = float(amount)
    is_negative = amount < 0
    amount = abs(amount)
    integer_part = int(amount)
    decimal_part = round((amount - integer_part) * 100)

    # Currency names
    currency_names = {
        'BDT': ('Taka', 'Paisa'),
        'USD': ('Dollar', 'Cent'),
        'EUR': ('Euro', 'Cent'),
    }
    main_unit, sub_unit = currency_names.get(currency, (currency, 'units'))

    # Build result
    result = ''
    if is_negative:
        result = 'Minus '

    if integer_part > 0:
        result += f"{main_unit} {number_to_words(integer_part)}"

    if decimal_part > 0:
        result += f" and {sub_unit} {number_to_words(decimal_part)}"

    result += ' Only'

    return result


def calculate_percentage(part, total, precision=2):
    """
    Calculate percentage safely.

    Args:
        part: Part value
        total: Total value
        precision: Decimal places

    Returns:
        float: Percentage value
    """
    if not total:
        return 0.0
    return round_bd((part / total) * 100, precision)


def calculate_vat(amount, rate=0.15, included=False):
    """
    Calculate VAT amount.

    Args:
        amount: Base amount
        rate: VAT rate (default 15%)
        included: If True, VAT is included in amount

    Returns:
        tuple: (base_amount, vat_amount, total_amount)
    """
    if included:
        # VAT is included, extract it
        base = amount / (1 + rate)
        vat = amount - base
    else:
        # VAT is additional
        base = amount
        vat = amount * rate

    return (
        round_bd(base),
        round_bd(vat),
        round_bd(base + vat)
    )