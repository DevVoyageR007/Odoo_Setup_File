# Copyright 2026 SPSL - Smart Printing Service Limited
# License LGPL-3 (https://www.gnu.org/licenses/lgpl-3.0.html)

import json
from datetime import date
from urllib.request import urlopen

from odoo import fields, models
from odoo.exceptions import UserError


class ResCurrencyRateProvider(models.Model):
    """Add the ExchangeRate-API provider for live BDT↔USD conversion.

    The free tier at open.er-api.com returns rates for ~160 currencies
    relative to USD — no API key needed.  We only care about BDT and USD,
    but the full list is returned so the provider works for other currencies
    the company may add later.
    """

    _inherit = "res.currency.rate.provider"

    service = fields.Selection(
        selection_add=[("ERAPI", "ExchangeRate-API")],
        ondelete={"ERAPI": "set default"},
    )

    def _get_supported_currencies(self):
        self.ensure_one()
        if self.service != "ERAPI":
            return super()._get_supported_currencies()
        # open.er-api.com covers ~160 currencies relative to USD.
        # We request only what the user configures — the API returns all.
        return ["USD", "BDT"]

    def _obtain_rates(self, base_currency, currencies, date_from, date_to):
        self.ensure_one()
        if self.service != "ERAPI":
            return super()._obtain_rates(
                base_currency, currencies, date_from, date_to
            )

        # Fetch rates from the free ExchangeRate-API.
        # All rates are quoted relative to USD (1 USD = X units).
        url = "https://open.er-api.com/v6/latest/USD"
        with urlopen(url, timeout=15) as response:
            data = json.loads(response.read())

        if data.get("result") != "success":
            raise UserError(
                "ExchangeRate-API returned an error: %s"
                % data.get("error-type", "unknown")
            )

        api_rates = data["rates"]  # {currency_code: rate_per_usd, ...}

        # Build the result dict in the format the base provider expects:
        # {date_iso: {currency_code: rate_string_per_base_currency, ...}}
        invert = base_currency != "USD"
        if invert and base_currency not in currencies:
            currencies = list(currencies) + [base_currency]

        today = date.today().isoformat()
        content = {today: {}}

        # Make sure we have USD and BDT from the API (at minimum).
        for cur in currencies:
            rate_value = api_rates.get(cur)
            if rate_value is not None:
                content[today][cur] = str(rate_value)

        # If the base currency is NOT USD, normalise all rates to
        # be per-base-currency, same approach as ECB provider.
        if invert:
            base_rate = float(
                content[today].get(base_currency, api_rates.get(base_currency, 1))
            )
            for cur in list(content[today].keys()):
                content[today][cur] = str(
                    float(content[today][cur]) / base_rate
                )
            # Ensure USD is always present when base != USD.
            content[today]["USD"] = str(1.0 / base_rate)

        return content
