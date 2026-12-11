# Submission

## How to run
`pip install -r requirements.txt && python app.py`

URL: http://127.0.0.1:8000/serviceability?pincode=560067&cod_amount=1200

## My first prompt
Tool: Claude (JD, problem file, and p4_pincodes.csv attached).

> Read the attached problem statement, JD, and p4_pincodes.csv carefully. Before writing any code, check the CSV and list any duplicate rows, missing values, or edge cases you find with their row numbers so I can decide the assumptions in ASSUMPTIONS.md first. Do not assume any business rules on your own. After I confirm the rules, help me build a Python and Flask API that loads the CSV using a relative path, keeps validation, rules, and data loading separate, and includes pytest tests.

## Assumptions I made
Full table in [ASSUMPTIONS.md](ASSUMPTIONS.md). The top three:
- **411001** (lines 27, 28) conflicts, so the stricter row applies: no COD.
- **411045** has a blank limit, so COD is blocked while delivery stays on.
- **560023** and **560999** say COD = Y but are not serviceable, so delivery wins.

## One thing the AI got wrong and how I caught it
A common shortcut is `float(cod_amount)` with a `<= 0` check. It accepts `nan`, and because `nan > limit` is false, COD gets approved. Testing `cod_amount=nan` exposes it; a strict pattern plus `Decimal` fixes it.

## One bug I hit and how I fixed it
Keying a dict directly by pincode lets the last duplicate silently overwrite the first. Querying 411001 reveals it; the fix is to group rows, then merge them by an explicit rule.

## What I would do with more time
1. Move the data to PostgreSQL with `pincode` as primary key, rejecting duplicates at import.
2. Add structured request logging and a dedicated health check.
3. Serve with gunicorn in Docker, run tests in CI, then add auth and rate limits.
