"""Local Flask bridge between the ESP32 button and desktop automation."""

import logging
import threading
import time

from flask import Flask, jsonify

from monster_finder import search_swiggy_instamart

HOST = "0.0.0.0"
PORT = 5000
COOLDOWN_SECONDS = 5

app = Flask(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger("monster-button")

_state_lock = threading.Lock()
_last_trigger_at = 0.0
_automation_running = False


def _run_automation():
    """Run desktop automation and always release the busy state."""
    global _automation_running

    try:
        logger.info("Starting Instamart automation.")
        search_swiggy_instamart()
        logger.info("Automation finished. Verify the browser manually.")
    except Exception:
        logger.exception("Automation failed.")
    finally:
        with _state_lock:
            _automation_running = False


@app.get("/health")
def health():
    """Simple endpoint for checking whether the laptop listener is online."""
    return jsonify({"status": "online", "service": "monster-energy-button"})


@app.get("/trigger")
def trigger():
    """Accept one ESP32 trigger and reject duplicate/busy requests."""
    global _last_trigger_at, _automation_running

    now = time.monotonic()
    with _state_lock:
        if _automation_running:
            return jsonify({"status": "busy"}), 409

        remaining = COOLDOWN_SECONDS - (now - _last_trigger_at)
        if remaining > 0:
            return jsonify({
                "status": "cooldown",
                "retry_after_seconds": round(remaining, 1),
            }), 429

        _last_trigger_at = now
        _automation_running = True

    threading.Thread(
        target=_run_automation,
        name="instamart-automation",
        daemon=True,
    ).start()

    logger.info("ESP32 trigger accepted.")
    return jsonify({"status": "accepted"}), 202


if __name__ == "__main__":
    logger.info("Monster Energy Button listener starting.")
    logger.info("Health check: http://127.0.0.1:%s/health", PORT)
    logger.info("Waiting for ESP32 requests on port %s.", PORT)
    app.run(host=HOST, port=PORT, debug=False, threaded=True)
