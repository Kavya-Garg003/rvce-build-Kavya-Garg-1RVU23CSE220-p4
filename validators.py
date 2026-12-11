"""Input checks (assumption #8)."""
import re
from decimal import Decimal

import policy

PINCODE = re.compile(r"[1-9][0-9]{5}")
AMOUNT = re.compile(r"[0-9]{1,9}(\.[0-9]{1,2})?")


class BadRequest(ValueError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def parse_pincode(raw):
    value = (raw or "").strip()
    if not PINCODE.fullmatch(value):
        raise BadRequest("INVALID_PINCODE", "pincode must be a 6-digit number")
    return value


def parse_amount(raw):
    if raw is None:
        if policy.MISSING_AMOUNT == "error":
            raise BadRequest("MISSING_AMOUNT", "cod_amount is required")
        return None
    value = raw.strip()
    if not AMOUNT.fullmatch(value) or Decimal(value) <= 0:
        raise BadRequest("INVALID_AMOUNT", "cod_amount must be above 0, with at most 9 digits and 2 decimals")
    return Decimal(value)
