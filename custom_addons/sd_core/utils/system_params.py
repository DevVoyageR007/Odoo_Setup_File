# -*- coding: utf-8 -*-
"""
System parameter access helpers for Smart Distribution ERP.

This module provides convenient access to system parameters
with caching and type conversion.
"""


def get_param(env, key, default=None, param_type=str):
    """
    Get system parameter value with type conversion.

    Args:
        env: Odoo environment
        key: Parameter key
        default: Default value if not found
        param_type: Type to convert to (str, int, float, bool)

    Returns:
        Parameter value converted to specified type
    """
    value = env['ir.config_parameter'].sudo().get_param(key, default)

    if value is None:
        return default

    if param_type == bool:
        return value.lower() in ('true', '1', 'yes', 'on')
    elif param_type == int:
        try:
            return int(value)
        except (ValueError, TypeError):
            return default
    elif param_type == float:
        try:
            return float(value)
        except (ValueError, TypeError):
            return default

    return value


def set_param(env, key, value):
    """
    Set system parameter value.

    Args:
        env: Odoo environment
        key: Parameter key
        value: Value to set
    """
    env['ir.config_parameter'].sudo().set_param(key, str(value))


def get_vat_rate(env, vat_type='standard'):
    """
    Get VAT rate from system parameters.

    Args:
        env: Odoo environment
        vat_type: Type of VAT (standard, zero)

    Returns:
        float: VAT rate as decimal (e.g., 0.15 for 15%)
    """
    rates = {
        'standard': 'sd_vat.standard_rate',
        'zero': 'sd_vat.zero_rate',
    }
    key = rates.get(vat_type, rates['standard'])
    return get_param(env, key, 0.15, float)


def get_ait_rate(env, category='goods', has_tin=True):
    """
    Get AIT rate from system parameters.

    Args:
        env: Odoo environment
        category: Category (goods, services)
        has_tin: Whether supplier has TIN

    Returns:
        float: AIT rate as decimal
    """
    if category == 'goods':
        key = 'sd_ait.goods_with_tin' if has_tin else 'sd_ait.goods_without_tin'
    else:
        key = 'sd_ait.services_with_tin' if has_tin else 'sd_ait.services_without_tin'

    defaults = {
        'sd_ait.goods_with_tin': 0.05,
        'sd_ait.goods_without_tin': 0.075,
        'sd_ait.services_with_tin': 0.075,
        'sd_ait.services_without_tin': 0.10,
    }

    return get_param(env, key, defaults.get(key, 0.05), float)


def get_company_tin(env):
    """
    Get company TIN from system parameters.

    Args:
        env: Odoo environment

    Returns:
        str: Company TIN
    """
    return get_param(env, 'sd.company.tin', '')


def get_company_bin(env):
    """
    Get company BIN from system parameters.

    Args:
        env: Odoo environment

    Returns:
        str: Company BIN
    """
    return get_param(env, 'sd.company.bin', '')


def get_lc_default_margin(env):
    """
    Get default LC margin percentage.

    Args:
        env: Odoo environment

    Returns:
        float: LC margin percentage
    """
    return get_param(env, 'sd_lc.default_margin', 10.0, float)


def get_credit_check_enabled(env):
    """
    Check if credit control is enabled.

    v2.0: Credit control is now handled by OCA account_credit_control +
    partner_credit_limit. This helper checks if the OCA credit control
    module is installed and active.

    Args:
        env: Odoo environment

    Returns:
        bool: True if credit control enabled (OCA account_credit_control installed)
    """
    # v2.0: Check OCA account_credit_control module instead of sd_credit.enabled
    module = env['ir.module.module'].sudo().search([
        ('name', '=', 'account_credit_control'),
        ('state', '=', 'installed'),
    ], limit=1)
    return bool(module)