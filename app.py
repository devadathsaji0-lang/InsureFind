
@app.route("/", methods=["GET"])
def home():
    index_path = BASE_DIR / "index.html"

    if not index_path.exists():
        return jsonify({
            "error": "Frontend file not found"
        }), 404

    response = send_file(
        index_path,
        mimetype="text/html",
        max_age=0
    )

    response.headers["Cache-Control"] = (
        "no-store, no-cache, must-revalidate, max-age=0"
    )

    response.headers["Pragma"] = "no-cache"

    return response
