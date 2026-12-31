from flask import Flask, render_template, request, jsonify
from chatbot import get_reply

app = Flask(__name__, template_folder=".")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json or {}
    msg = data.get("message", "")
    lang = data.get("language", "en")
    session_id = data.get("session_id", "default")
    reply = get_reply(msg, lang, session_id)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
