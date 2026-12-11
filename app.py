"""HTTP layer: UI root and serviceability endpoint."""
from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import HTTPException

import policy
from repository import load_pincodes
from service import check
from validators import BadRequest, parse_amount, parse_pincode


def create_app():
    app = Flask(__name__)
    app.json.sort_keys = False
    pincodes = load_pincodes()  # in memory: O(1) lookup

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/serviceability")
    def serviceability():
        pincode = parse_pincode(request.args.get("pincode"))
        amount = parse_amount(request.args.get("cod_amount"))
        record = pincodes.get(pincode)
        status = 200 if record else policy.UNKNOWN_PINCODE_STATUS
        body = {"pincode": pincode,
                "cod_amount": None if amount is None else float(amount),
                **check(record, amount)}
        return jsonify(body), status

    @app.errorhandler(BadRequest)
    def bad_request(error):
        return jsonify(error=error.code, message=str(error)), 400

    @app.errorhandler(HTTPException)
    def http_error(error):
        return jsonify(error=error.name, message=error.description), error.code

    return app


if __name__ == "__main__":
    create_app().run(port=8000)
