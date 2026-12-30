from flask import Flask, request, jsonify, render_template
from chatbot import get_reply

app = Flask(__name__, template_folder='.')

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    msg = request.json.get("message", "")
    return jsonify({"reply": get_reply(msg)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
