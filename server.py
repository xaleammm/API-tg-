from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

DB_FILE = "db.json"


def load_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump({}, f)
    with open(DB_FILE, "r") as f:
        return json.load(f)


def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f)


@app.route("/balance", methods=["GET"])
def get_balance():
    user_id = request.args.get("user_id")
    db = load_db()

    # если нет — создаём стартовый баланс
    if user_id not in db:
        db[user_id] = 1000
        save_db(db)

    return jsonify({"balance": db[user_id]})


@app.route("/change_balance", methods=["POST"])
def change_balance():
    data = request.json
    user_id = str(data["user_id"])
    delta = int(data["delta"])

    db = load_db()

    if user_id not in db:
        db[user_id] = 1000

    db[user_id] += delta
    save_db(db)

    return jsonify({"balance": db[user_id]})


@app.route("/")
def home():
    return "Roulette API is running!"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)