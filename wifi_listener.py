from flask import Flask, jsonify
from threading import Thread
import time

from monster_finder import search_swiggy_instamart

app = Flask(__name__)

_last_trigger = 0
_COOLDOWN_SECONDS = 5


@app.route("/trigger", methods=["GET", "POST"])
def trigger():
    global _last_trigger

    now = time.time()
    if now - _last_trigger < _COOLDOWN_SECONDS:
        return jsonify({"status": "ignored", "reason": "cooldown"}), 429

    _last_trigger = now
    Thread(target=search_swiggy_instamart, daemon=True).start()
    return jsonify({"status": "trigger received"}), 200


if __name__ == "__main__":
    print("Monster Energy Wi-Fi listener")
    print("Waiting for ESP32 at http://0.0.0.0:5000/trigger")
    app.run(host="0.0.0.0", port=5000, debug=False)
