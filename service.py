"""Business rules only. No Flask here, so it is easy to test and change."""
import policy


def _answer(serviceable, cod_allowed, code=None, reason=None, city=None):
    return {"city": city, "serviceable": serviceable, "cod_allowed": cod_allowed,
            "reason_code": code, "reason": reason}


def check(record, amount):
    """record: Pincode or None. amount: Decimal or None (prepaid)."""
    no_cod = None if amount is None else False

    if record is None:
        return _answer(False, no_cod, "PINCODE_NOT_FOUND", "We do not have this pincode")

    def deny(serviceable, code, reason):
        return _answer(serviceable, no_cod, code, reason, record.city)

    if not record.serviceable:  # checked first: assumption #3
        return deny(False, "NOT_SERVICEABLE", "We do not deliver to this pincode")
    if amount is None:
        return _answer(True, None, city=record.city)
    if not record.cod_allowed:  # assumption #4
        return deny(True, "COD_NOT_AVAILABLE", "COD is not available for this pincode")

    limit = record.max_cod
    if limit is None:
        if policy.BLANK_MAX_COD == "block":  # assumption #2
            return deny(True, "COD_LIMIT_UNKNOWN", "COD limit is not set for this pincode")
    elif amount > limit or (amount == limit and not policy.LIMIT_IS_INCLUSIVE):
        return deny(True, "COD_LIMIT_EXCEEDED", f"COD limit for this pincode is {limit}")

    return _answer(True, True, city=record.city)
