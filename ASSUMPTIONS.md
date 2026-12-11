# Assumptions (declared before any code)

Row numbers are line numbers in `p4_pincodes.csv` (header = line 1).

| # | Open point | Evidence | Options | **My call and why** |
|---|---|---|---|---|
| 1 | Same pincode twice, rows disagree | **411001**: line 27 `Y,Y,10000`, line 28 `Y,N,0` | most restrictive / first / last | **Most restrictive.** File order proves nothing about which row is newer. A refused COD is recoverable; a wrongly accepted one can cost money. |
| 2 | COD allowed but limit is blank | **411045** (line 29) | block COD / no limit | **Block COD.** Blank means unknown, not unlimited. Prepaid delivery still works. |
| 3 | Not serviceable but COD = Y | **560023** (line 10), **560999** (line 30) | delivery flag wins / treat as data error | **Delivery flag wins.** COD cannot happen without delivery. Report both rows to the data owner. |
| 4 | COD = N but a limit exists | **560014** (line 2) `N,25000` | flag wins / limit wins | **Flag wins.** The flag is the explicit permission; the limit only matters when it is Y. |
| 5 | Amount exactly at the limit | **560020** (line 8), limit 5000 | allowed / blocked | **Allowed.** A maximum of 5000 includes 5000. |
| 6 | `cod_amount` not sent | **560067** | prepaid check / 400 error | **Prepaid check.** Answer serviceability and return `cod_allowed: null` (not asked). |
| 7 | Valid pincode not in file | e.g. 110001 | 200 with reason / 404 | **200 with `PINCODE_NOT_FOUND`.** The endpoint exists and answered the question: we cannot serve it. |
| 8 | Bad input (`56003`, `-1`, `0`, `abc`, `1,200`) | any row, e.g. **560067** | 400 error / clean it up | **400 error.** Guessing what the caller meant is risky with money. Spaces around a value are trimmed. |
