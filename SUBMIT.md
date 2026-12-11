# Submission

## How to run
`pip install -r requirements.txt && python app.py`

URL: http://127.0.0.1:8000/serviceability?pincode=560067&cod_amount=1200

## My first prompt
Tool: Claude (JD, problem file and CSV attached). Opening words:

> i need u to deeply analyse this problem statement based on its requirement  and the problem statment follow the company tech stack and its rules n proncilples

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
2. Return JSON for every error, add request logging and a health check.
3. Serve with gunicorn in Docker, run tests in CI, then add auth and rate limits.
