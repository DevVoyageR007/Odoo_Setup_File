# -*- coding: utf-8 -*-
"""
Validation utility functions for Smart Distribution ERP.

This module provides validation functions for Bangladesh
specific identifiers and common data types.
"""
import re


def validate_tin(tin):
    """
    Validate Bangladesh TIN (Tax Identification Number).

    TIN format: 12 digits

    Args:
        tin: TIN string to validate

    Returns:
        tuple: (is_valid, cleaned_tin or error_message)
    """
    if not tin:
        return (False, "TIN is required")

    # Remove spaces and dashes
    cleaned = re.sub(r'[\s\-]', '', tin)

    # Check length
    if len(cleaned) != 12:
        return (False, "TIN must be 12 digits")

    # Check if all digits
    if not cleaned.isdigit():
        return (False, "TIN must contain only digits")

    return (True, cleaned)


def validate_bin(bin_number):
    """
    Validate Bangladesh BIN (Business Identification Number).

    BIN format: 9 or 13 digits

    Args:
        bin_number: BIN string to validate

    Returns:
        tuple: (is_valid, cleaned_bin or error_message)
    """
    if not bin_number:
        return (False, "BIN is required")

    # Remove spaces and dashes
    cleaned = re.sub(r'[\s\-]', '', bin_number)

    # Check length (old 9-digit or new 13-digit)
    if len(cleaned) not in (9, 13):
        return (False, "BIN must be 9 or 13 digits")

    # Check if all digits
    if not cleaned.isdigit():
        return (False, "BIN must contain only digits")

    return (True, cleaned)


def validate_phone_bd(phone):
    """
    Validate Bangladesh phone number.

    Formats:
        Mobile: +880-1X-XXXXXXXX or 01X-XXXXXXXX
        Landline: +880-2-XXXXXXXX or 02-XXXXXXXX

    Args:
        phone: Phone number to validate

    Returns:
        tuple: (is_valid, formatted_phone or error_message)
    """
    if not phone:
        return (False, "Phone number is required")

    # Remove spaces, dashes, parentheses
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)

    # Mobile pattern
    mobile_pattern = r'^(?:\+880|880|0)?1[3-9]\d{8}$'

    # Landline pattern
    landline_pattern = r'^(?:\+880|880|0)?2\d{7,8}$'

    if re.match(mobile_pattern, cleaned):
        # Format as +880-1X-XXXXXXXX
        digits = re.sub(r'\D', '', cleaned)
        if digits.startswith('880'):
            digits = digits[3:]
        elif digits.startswith('0'):
            digits = digits[1:]
        formatted = f"+880-{digits[:2]}-{digits[2:]}"
        return (True, formatted)

    elif re.match(landline_pattern, cleaned):
        # Format as +880-2-XXXXXXXX
        digits = re.sub(r'\D', '', cleaned)
        if digits.startswith('880'):
            digits = digits[3:]
        elif digits.startswith('0'):
            digits = digits[1:]
        formatted = f"+880-{digits[0]}-{digits[1:]}"
        return (True, formatted)

    return (False, "Invalid Bangladesh phone number")


def validate_email(email):
    """
    Validate email address.

    Args:
        email: Email address to validate

    Returns:
        tuple: (is_valid, cleaned_email or error_message)
    """
    if not email:
        return (False, "Email is required")

    # Basic email pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    email = email.strip().lower()

    if re.match(pattern, email):
        return (True, email)

    return (False, "Invalid email address")


def validate_hs_code(hs_code):
    """
    Validate HS (Harmonized System) Code.

    HS Code format: 4-10 digits

    Args:
        hs_code: HS Code to validate

    Returns:
        tuple: (is_valid, cleaned_code or error_message)
    """
    if not hs_code:
        return (False, "HS Code is required")

    # Remove dots and spaces
    cleaned = re.sub(r'[\s\.]', '', hs_code)

    # Check length
    if len(cleaned) < 4 or len(cleaned) > 10:
        return (False, "HS Code must be 4-10 digits")

    # Check if all digits
    if not cleaned.isdigit():
        return (False, "HS Code must contain only digits")

    return (True, cleaned)


def sanitize_filename(filename):
    """
    Sanitize filename for safe storage.

    Args:
        filename: Original filename

    Returns:
        str: Sanitized filename
    """
    if not filename:
        return 'unnamed'

    # Remove path components
    filename = filename.split('/')[-1].split('\\')[-1]

    # Replace dangerous characters
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)

    # Remove leading/trailing spaces and dots
    filename = filename.strip(' .')

    # Limit length
    if len(filename) > 255:
        name, ext = filename.rsplit('.', 1) if '.' in filename else (filename, '')
        filename = name[:250] + '.' + ext if ext else name[:255]

    return filename or 'unnamed'