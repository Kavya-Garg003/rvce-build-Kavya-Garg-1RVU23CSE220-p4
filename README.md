# Pincode Serviceability API

Checks, before a shipment is booked, whether we deliver to a pincode and whether COD is allowed for the amount.

**Stack:** Python 3.10+, Flask, pytest

## Run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open the web UI at <http://127.0.0.1:8000/> or call the JSON endpoint directly at <http://127.0.0.1:8000/serviceability?pincode=560067&cod_amount=1200>

```json
{"pincode": "560067", "cod_amount": 1200.0, "city": "Bengaluru",
 "serviceable": true, "cod_allowed": true, "reason_code": null, "reason": null}
```

## Try these

| Query | Shows |
|---|---|
| `pincode=560023&cod_amount=100` | not serviceable |
| `pincode=560020&cod_amount=6000` | over the COD limit |
| `pincode=411001&cod_amount=100` | duplicate rows |
| `pincode=12` | 400 validation error |

## Layout

| File | Job |
|---|---|
| `app.py` | HTTP endpoint and errors |
| `templates/` | interactive web UI (`index.html`) |
| `validators.py` | input checks |
| `service.py` | business rules |
| `repository.py` | CSV loading |
| `policy.py` | assumption switches |

## Test

```bash
python -m pytest -q
```

Decisions are recorded in [ASSUMPTIONS.md](ASSUMPTIONS.md).
