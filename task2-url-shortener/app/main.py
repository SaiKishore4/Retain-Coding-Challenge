from flask import Flask, request, jsonify, redirect
from .storage import url_store
from .utils import generate_code, validate_url
from datetime import datetime

app = Flask(__name__)

@app.route("/api/shorten", methods=["POST"])
def shorten_url():
    data = request.get_json()
    long_url = data.get("url")
    if not validate_url(long_url):
        return jsonify({"error": "Invalid URL"}), 400
    code = generate_code()
    url_store[code] = {"url": long_url, "clicks": 0, "created_at": str(datetime.now())}
    return jsonify({"short_code": code, "short_url": f"http://localhost:5000/{code}"})

@app.route("/<code>", methods=["GET"])
def redirect_url(code):
    if code in url_store:
        url_store[code]["clicks"] += 1
        return redirect(url_store[code]["url"])
    return jsonify({"error": "Not found"}), 404

@app.route("/api/stats/<code>", methods=["GET"])
def stats(code):
    if code in url_store:
        return jsonify(url_store[code])
    return jsonify({"error": "Not found"}), 404