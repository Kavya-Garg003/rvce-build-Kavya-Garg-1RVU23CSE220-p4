"""Every business decision lives here. Match these to ASSUMPTIONS.md."""

DUPLICATE_ROWS = "most_restrictive"  # #1: "most_restrictive" | "first" | "last"
BLANK_MAX_COD = "block"              # #2: "block" | "no_limit"
LIMIT_IS_INCLUSIVE = True            # #5: is amount == max_cod allowed?
MISSING_AMOUNT = "prepaid"           # #6: "prepaid" | "error"
UNKNOWN_PINCODE_STATUS = 200         # #7: 200 | 404
