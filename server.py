# server.py
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Сервер работает! 🚀"

@app.route("/message", methods=["POST"])
def message():
    payload = request.get_json(force=True, silent=True) or {}
    user_message = payload.get("message", "")
    # простая логика ответа
    response = {"response": f"Сервер получил: {user_message}"}
    return jsonify(response)

# IMPORTANT: Render предоставляет порт через переменную окружения $PORT
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
