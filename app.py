
# app.py - InsureFind Flask Backend

from flask import Flask, request, jsonify, send_file
from chatbot import get_reply
from pathlib import Path
import os
import logging

# Application setup
app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent

# Maximum request size: 10 KB
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Home page
@app.route("/", methods=["GET"])
def home():
    index_path = BASE_DIR / "index.html"

    if not index_path.exists():
        return jsonify({
            "error": "Frontend file not found"
        }), 404

    return send_file(index_path)


# Health check
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "message": "InsureFind backend is running",
        "service": "InsureFind Chatbot"
    }), 200


# Chat API
@app.route("/chat", methods=["POST"])
def chat():

    # Check JSON request
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request. JSON required."
        }), 400

    # Get user message
    message = data.get("message", "")

    if not isinstance(message, str):
        return jsonify({
            "error": "Message must be text."
        }), 400

    message = message.strip()

    if not message:
        return jsonify({
            "error": "Please enter a message."
        }), 400

    # Prevent excessively long messages
    if len(message) > 1000:
        return jsonify({
            "error": "Message is too long. Maximum 1000 characters."
        }), 400

    # Generate chatbot response
    try:
        reply = get_reply(message)

        if not isinstance(reply, str) or not reply.strip():
            raise ValueError("Empty chatbot response")

        return jsonify({
            "status": "success",
            "reply": reply
        }), 200

    except Exception:
        logger.exception("Chatbot processing failed")

        return jsonify({
            "status": "error",
            "reply": "Sorry, something went wrong. Please try again."
        }), 500


# Handle unknown pages
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Page not found"
    }), 404


# Handle server errors
@app.errorhandler(500)
def server_error(error):
    return jsonify({
        "error": "Internal server error"
    }), 500


# Local development
if __name__ == "__main__":

    port = int(os.environ.get("PORT", 8080))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
