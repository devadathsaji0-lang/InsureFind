from flask import Flask, request, jsonify, send_file
from chatbot import get_reply
import os

app = Flask(__name__)

@app.route("/")
def home():
    # index.html root il ninnu direct ayachu kodukkum, templates venda
    path = os.path.join(os.path.dirname(__file__), "index.html")
    return send_file(path)

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message", "")
    return jsonify({"reply": get_reply(msg)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
