"""One test per assumption. If you change policy.py, update the matching row."""
import pytest

from app import create_app

client = create_app().test_client()


@pytest.mark.parametrize("query, cod_allowed, reason_code", [
    ("pincode=560067&cod_amount=1200", True, None),
    ("pincode=411001&cod_amount=100", False, "COD_NOT_AVAILABLE"),     # 1
    ("pincode=411045&cod_amount=100", False, "COD_LIMIT_UNKNOWN"),     # 2
    ("pincode=560023&cod_amount=100", False, "NOT_SERVICEABLE"),       # 3
    ("pincode=560014&cod_amount=100", False, "COD_NOT_AVAILABLE"),     # 4
    ("pincode=560020&cod_amount=5000", True, None),                    # 5
    ("pincode=560020&cod_amount=5000.01", False, "COD_LIMIT_EXCEEDED"),
    ("pincode=560067", None, None),                                    # 6
    ("pincode=110001&cod_amount=100", False, "PINCODE_NOT_FOUND"),     # 7
])
def test_rules(query, cod_allowed, reason_code):
    body = client.get(f"/serviceability?{query}").get_json()
    assert (body["cod_allowed"], body["reason_code"]) == (cod_allowed, reason_code)


@pytest.mark.parametrize("query", [  # 8
    "", "pincode=56003", "pincode=abcdef", "pincode=560067&cod_amount=0",
    "pincode=560067&cod_amount=-1", "pincode=560067&cod_amount=nan",
    "pincode=560067&cod_amount=1,200", "pincode=560067&cod_amount=",
])
def test_bad_input(query):
    assert client.get(f"/serviceability?{query}").status_code == 400


def test_ui_root():
    resp = client.get("/")
    assert resp.status_code == 200
    assert "text/html" in resp.content_type
    assert b"/serviceability" in resp.data


def test_unknown_pincode_status():
    assert client.get("/serviceability?pincode=110001").status_code == 200


def test_http_errors_return_json():
    missing = client.get("/does-not-exist")
    assert missing.status_code == 404
    assert missing.get_json()["error"] == "Not Found"

    wrong_method = client.post("/serviceability?pincode=560067")
    assert wrong_method.status_code == 405
    assert wrong_method.get_json()["error"] == "Method Not Allowed"
