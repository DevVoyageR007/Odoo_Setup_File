import json
import logging

import requests

from odoo import models

_logger = logging.getLogger(__name__)

BULKSMSBD_SINGLE_URL = "https://bulksmsbd.net/api/smsapi"
BULKSMSBD_MANY_URL = "https://bulksmsbd.net/api/smsapimany"
BULKSMSBD_BALANCE_URL = "https://bulksmsbd.net/api/getBalanceApi"

# Response/error codes per bulksmsbd.net official docs, plus extended codes
# reported by maintained community integrations (nanopkg/laravel-bulk-sms-bd)
BULKSMSBD_CODES = {
    "202": "SMS Submitted Successfully",
    "1001": "Invalid Number",
    "1002": "Sender id not correct / sender id is disabled",
    "1003": "Please provide all required fields / contact your system administrator",
    "1004": "SPAM Detected",
    "1005": "Internal Error",
    "1006": "Balance Validity Not Available",
    "1007": "Balance Insufficient",
    "1008": "Message is empty",
    "1009": "Message type not set (text/unicode)",
    "1010": "Invalid user & password",
    "1011": "User Id not found",
    "1012": "Masking SMS must be sent in Bengali",
    "1013": "Sender Id has not found Gateway by api key",
    "1014": "Sender Type Name not found using this sender by api key",
    "1015": "Sender Id has not found Any Valid Gateway by api key",
    "1016": "Sender Type Name Active Price Info not found by this sender id",
    "1017": "Sender Type Name Price Info not found by this sender id",
    "1018": "The Owner of this (username) Account is disabled",
    "1019": "The (sender type name) Price of this (username) Account is disabled",
    "1020": "The parent of this account is not found",
    "1021": "The parent active (sender type name) price of this account is not found",
    "1031": "Account not verified — contact administrator",
    "1032": "IP not whitelisted",
}


def _sms_type(*messages):
    """Return the BulkSMS BD ``type`` form value for the given bodies.

    The API expects ``type=unicode`` for non-ASCII content (e.g. Bangla) and
    ``type=text`` otherwise; without it non-ASCII messages can be garbled.
    """
    return "unicode" if any(any(ord(ch) > 127 for ch in m) for m in messages) else "text"


def _normalize_number(number):
    """Normalise a phone number to BulkSMS BD's expected 8801XXXXXXXXX form.

    Accepts what Odoo record fields hold in the wild: ``+8801797447720``,
    ``8801797447720``, ``01797447220`` or ``1797447720`` — all map to
    ``8801797447720``. Non-BD international numbers pass through digits-only.
    """
    digits = "".join(ch for ch in (number or "") if ch.isdigit())
    if digits.startswith("880"):
        return digits
    if digits.startswith("0"):          # local format 01XXXXXXXXX -> 8801...
        return "88" + digits
    if digits.startswith("1"):          # missing leading 0 -> 8801...
        return "880" + digits
    return digits


class BdBulkSmsGateway(models.AbstractModel):
    """Thin, standalone wrapper around the BulkSMS BD (bulksmsbd.net) HTTP API.

    This intentionally does NOT hook into Odoo's native `sms.api` / IAP
    framework (that internal class has changed shape across recent Odoo
    versions, which makes it a fragile place to depend on). Instead, call
    this service directly from any custom code, e.g.:

        self.env["bd.bulk.sms.gateway"].send_sms("8801XXXXXXXXX", "Hello!")

    All credentials are read from System Parameters (`bd_bulk_sms.*`, edited
    via Settings) — nothing is hardcoded, so the module is portable across
    databases/projects as-is.
    """

    _name = "bd.bulk.sms.gateway"
    _description = "BD Bulk SMS Gateway (BulkSMS BD)"

    # ---------------------------------------------------------------
    # Configuration (stored as System Parameters, editable from Settings)
    # ---------------------------------------------------------------
    def _get_config(self):
        icp = self.env["ir.config_parameter"].sudo()
        return {
            "enabled": icp.get_param("bd_bulk_sms.enabled", "False") == "True",
            "provider": icp.get_param("bd_bulk_sms.provider", "bulk"),
            "from_number": icp.get_param("bd_bulk_sms.from_number", ""),
            "api_key": icp.get_param("bd_bulk_sms.bulksms_api_key", ""),
            "sender_id": icp.get_param("bd_bulk_sms.bulksms_sender_id", ""),
        }

    # ---------------------------------------------------------------
    # Response parsing
    # ---------------------------------------------------------------
    def _parse_provider_response(self, raw):
        """Normalise a BulkSMS BD response body into (code, detail, data).

        The provider answers JSON on some endpoints/versions, e.g.
        ``{"response_code": 202, "balance": 2091.17}``, and plain text on
        others, e.g. ``202,SMS Submitted Successfully``. Both are handled:

        :return: tuple (code, detail, data) where ``code`` is the string
            response code ("" when absent), ``detail`` its human meaning and
            ``data`` the parsed JSON dict when the body was JSON, else None.
        """
        raw = (raw or "").strip()
        if not raw:
            return "", "Empty response from provider", None

        # JSON body (getBalanceApi confirmed live; other endpoints may follow)
        if raw[0] in "{[":
            try:
                data = json.loads(raw)
            except ValueError:
                data = None
            if isinstance(data, dict):
                code = str(data.get("response_code", ""))
                detail = (
                    BULKSMSBD_CODES.get(code)
                    or str(data.get("error_message") or "")
                    or str(data.get("success_message") or "")
                )
                return code, detail, data
            if isinstance(data, list):
                data = data[0] if data else {}
                code = str(data.get("response_code", ""))
                detail = (
                    BULKSMSBD_CODES.get(code)
                    or str(data.get("error_message") or "")
                    or str(data.get("success_message") or "")
                )
                return code, detail, data
            # started with {/[ but unparseable — fall through to text handling

        # HTML error page (proxy/gateway trouble) — never try to parse further
        if raw[0] == "<":
            return "html_response", "Provider returned an HTML page instead of an API response", None

        # Plain-text body: "202,SMS Submitted Successfully" / "1011" / bare float
        code = raw.split(",")[0].strip()
        code = code.split(":")[0].strip()
        detail = BULKSMSBD_CODES.get(code, "")
        return code, detail, None

    # ---------------------------------------------------------------
    # Public API
    # ---------------------------------------------------------------
    def send_sms(self, numbers, message):
        """Send one message to one or more numbers (same content to all).

        :param numbers: str "8801XXXXXXXXX" / "num1,num2" or a list of numbers
        :param message: str message body
        :return: dict {success, code, detail, raw}
        """
        config = self._get_config()

        if not config["enabled"]:
            _logger.info("bd_bulk_sms.gateway: SMS sending disabled in Settings, skipping send to %s", numbers)
            return {"success": False, "code": "disabled", "detail": "SMS disabled in Settings", "raw": ""}

        if isinstance(numbers, (list, tuple)):
            numbers = ",".join(numbers)
        numbers = ",".join(
            _normalize_number(part) for part in numbers.split(",") if part.strip()
        )

        if not config["api_key"] or not config["sender_id"]:
            _logger.error("bd_bulk_sms.gateway: missing BulkSMS BD api_key/sender_id in System Parameters")
            return {"success": False, "code": "config_error", "detail": "Missing API key or sender id", "raw": ""}

        payload = {
            "api_key": config["api_key"],
            "senderid": config["sender_id"],
            "number": numbers,
            "message": message,
            "type": _sms_type(message),
        }

        try:
            resp = requests.post(BULKSMSBD_SINGLE_URL, data=payload, timeout=15)
            raw = resp.text.strip()
        except requests.RequestException as exc:
            _logger.exception("bd_bulk_sms.gateway: HTTP error calling BulkSMS BD")
            return {"success": False, "code": "http_error", "detail": str(exc), "raw": ""}

        code, detail, _data = self._parse_provider_response(raw)
        success = code == "202"

        log_fn = _logger.info if success else _logger.warning
        log_fn(
            "bd_bulk_sms.gateway: BulkSMS BD response for %s -> code=%s (%s) raw=%s",
            numbers, code, detail, raw,
        )
        return {"success": success, "code": code, "detail": detail, "raw": raw}

    def send_sms_batch(self, items):
        """Send different messages to different numbers in one call.

        :param items: list of dicts like {"to": "8801XXXXXXXXX", "message": "..."}
        :return: dict {success, code, detail, raw}
        """
        config = self._get_config()
        if not config["enabled"]:
            return {"success": False, "code": "disabled", "detail": "SMS disabled in Settings", "raw": ""}

        if not config["api_key"] or not config["sender_id"]:
            return {"success": False, "code": "config_error", "detail": "Missing API key or sender id", "raw": ""}

        payload = {
            "api_key": config["api_key"],
            "senderid": config["sender_id"],
            "messages": json.dumps(items),
            "type": _sms_type(*[i.get("message", "") for i in items]),
        }
        try:
            resp = requests.post(BULKSMSBD_MANY_URL, data=payload, timeout=20)
            raw = resp.text.strip()
        except requests.RequestException as exc:
            _logger.exception("bd_bulk_sms.gateway: HTTP error calling BulkSMS BD (batch)")
            return {"success": False, "code": "http_error", "detail": str(exc), "raw": ""}

        code, detail, _data = self._parse_provider_response(raw)
        return {"success": code == "202", "code": code, "detail": detail, "raw": raw}

    def get_balance(self):
        """Return the account balance from BulkSMS BD as a readable string.

        Falls back to the raw response body when it cannot be interpreted.
        """
        config = self._get_config()
        if not config["api_key"]:
            return "config_error: missing API key"
        try:
            resp = requests.post(BULKSMSBD_BALANCE_URL, data={"api_key": config["api_key"]}, timeout=10)
        except requests.RequestException as exc:
            _logger.exception("bd_bulk_sms.gateway: HTTP error checking BulkSMS BD balance")
            return str(exc)

        raw = resp.text.strip()
        code, detail, data = self._parse_provider_response(raw)
        if code == "202":
            balance = data.get("balance") if data else None
            if balance is None:
                try:
                    balance = float(raw)
                except (TypeError, ValueError):
                    balance = None
            if balance is not None:
                return f"{float(balance):.2f} (raw: {raw})"
        if code and detail:
            return f"error {code}: {detail} (raw: {raw})"
        try:
            return f"{float(raw):.2f} (raw: {raw})"
        except (TypeError, ValueError):
            return raw

    def test_connection(self):
        """Probe BulkSMS BD credentials by calling the free getBalanceApi.

        Costs no SMS credit. Returns dict {success, code, detail, balance, raw}
        — same shape as send_sms plus the balance figure. Never raises; all
        errors are folded into the dict.
        """
        config = self._get_config()
        if not config["api_key"]:
            return {"success": False, "code": "config_error", "detail": "API key not configured", "balance": "", "raw": ""}
        if not config["sender_id"]:
            return {"success": False, "code": "config_error", "detail": "Sender ID not configured", "balance": "", "raw": ""}

        try:
            resp = requests.post(BULKSMSBD_BALANCE_URL, data={"api_key": config["api_key"]}, timeout=10)
        except requests.RequestException as exc:
            _logger.exception("bd_bulk_sms.gateway: HTTP error probing BulkSMS BD connection")
            return {"success": False, "code": "http_error", "detail": str(exc), "balance": "", "raw": ""}

        raw = resp.text.strip()
        code, detail, data = self._parse_provider_response(raw)

        if code == "202":
            balance = data.get("balance") if data else None
            if balance is None:
                # legacy plain-text body: the response IS the balance figure
                try:
                    balance = float(raw)
                except (TypeError, ValueError):
                    balance = None
            if balance is not None:
                _logger.info("bd_bulk_sms.gateway: connection test successful, balance=%s", balance)
                return {
                    "success": True,
                    "code": code,
                    "detail": "Account balance",
                    "balance": f"{float(balance):.2f}",
                    "raw": raw,
                }
            _logger.warning("bd_bulk_sms.gateway: code 202 but no balance in response raw=%s", raw)
            return {"success": False, "code": "unknown", "detail": "Provider confirmed auth but returned no balance", "balance": "", "raw": raw}

        if code and code in BULKSMSBD_CODES:
            _logger.warning("bd_bulk_sms.gateway: connection test failed -> code=%s (%s) raw=%s", code, BULKSMSBD_CODES[code], raw)
            return {"success": False, "code": code, "detail": BULKSMSBD_CODES[code], "balance": "", "raw": raw}

        # legacy plain-text body: the whole response is the balance figure
        try:
            balance = float(raw)
        except (TypeError, ValueError):
            balance = None
        if balance is not None:
            _logger.info("bd_bulk_sms.gateway: connection test successful (plain-text balance), balance=%s", balance)
            return {
                "success": True,
                "code": "ok",
                "detail": "Account balance",
                "balance": f"{balance:.2f}",
                "raw": raw,
            }

        _logger.warning("bd_bulk_sms.gateway: unrecognised balance response raw=%s", raw)
        return {"success": False, "code": code or "unknown", "detail": detail or "Unrecognised response from provider", "balance": "", "raw": raw}
