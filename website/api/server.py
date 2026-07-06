"""
Local dev server for the Project Euler tracker site. Serves the generated
static site out of website/dist and exposes POST /fetch, which re-scrapes
the archives page, updates manifest.json, and rebuilds the site.

Run with: python website/api/server.py
Then open http://127.0.0.1:5050/
"""
import sys
from pathlib import Path

from flask import Flask, jsonify, send_from_directory

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_site import build  # noqa: E402
from fetch_archive import fetch_new_problems  # noqa: E402

DIST_DIR = REPO_ROOT / "website" / "dist"

app = Flask(__name__, static_folder=None)


@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "POST, GET, OPTIONS"
    return response


@app.route("/fetch", methods=["POST"])
def fetch():
    new_ids = fetch_new_problems()
    build()
    return jsonify({"new_ids": new_ids})


@app.route("/", defaults={"path": "index.html"})
@app.route("/<path:path>")
def serve(path):
    return send_from_directory(DIST_DIR, path)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
