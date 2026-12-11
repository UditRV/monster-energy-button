# Monster Energy Button ⚡🥤

A physical ESP32 button that triggers a Python automation on your Windows laptop over Wi-Fi. Press BOOT on the ESP32 and the laptop opens Swiggy Instamart, searches for **Monster Energy Drink**, and performs a configured double-click on the results page.

> **Current scope:** the checked-in automation opens Instamart, searches, and double-clicks the configured result coordinates. It does not reliably identify a product, add it to the cart, or complete checkout. Review the browser yourself before taking any further action.

## How it works

1. The ESP32 connects to your 2.4 GHz Wi-Fi network.
2. Pressing its BOOT button sends an HTTP GET request to your laptop's Flask endpoint: `/trigger`.
3. `wifi_listener.py` receives the request and starts `search_swiggy_instamart()`.
4. `monster_finder.py` opens Chrome, loads Instamart, clicks the configured search location, enters `monster energy drink`, presses Enter, waits, and double-clicks the configured result location.

The ESP32 communicates with the laptop over Wi-Fi during normal use. USB is only needed to upload firmware and view serial debugging output.

## Project files

| File | Purpose |
|---|---|
| `esp32_trigger.ino` | ESP32 firmware: Wi-Fi connection, BOOT-button debounce, and HTTP trigger |
| `wifi_listener.py` | Flask server listening for the ESP32 trigger on port 5000 |
| `monster_finder.py` | Browser automation for opening Instamart and searching |
| `requirements.txt` | Python dependencies |

## Requirements

- ESP32 development board with a BOOT button on GPIO 0.
- Windows laptop with Google Chrome installed.
- Python 3.10+ recommended.
- Arduino IDE with the ESP32 board package installed.
- ESP32 and laptop connected to the same Wi-Fi network. Use 2.4 GHz Wi-Fi if required by your ESP32 board.

## Setup

### 1. Configure and upload the ESP32 firmware

Open `esp32_trigger.ino` in Arduino IDE. Set your local Wi-Fi credentials:

```cpp
const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
```

Set `TRIGGER_URL` to your laptop's current IPv4 address:

```cpp
const char* TRIGGER_URL = "http://192.168.29.101:5000/trigger";
```

Replace the example IP if your laptop's address has changed. On Windows, run `ipconfig` and find the IPv4 address under the connected Wi-Fi adapter.

**Keep credentials private.** Enter them only in your local Arduino sketch. Do not commit a sketch containing your real Wi-Fi password.

Select the correct ESP32 board and COM port, connect the board over USB, and upload the sketch.

### 2. Install Python dependencies

Open PowerShell or Command Prompt in the project folder:

```powershell
python -m pip install -r requirements.txt
```

### 3. Configure browser coordinates

Open `monster_finder.py` and adjust these constants for your screen and browser layout:

```python
SEARCH_BAR_X = 1213
SEARCH_BAR_Y = 203
DOUBLE_CLICK_X = 1074
DOUBLE_CLICK_Y = 825
```

These are example coordinates from one setup, not universal positions. Keep Chrome maximized at a consistent display resolution and re-check the coordinates whenever the page layout changes.

### 4. Start the Wi-Fi listener

In the project folder, run:

```powershell
python wifi_listener.py
```

Keep this terminal running. If Windows Firewall prompts you, allow Python on **Private networks only**. The listener binds to `0.0.0.0:5000` so the ESP32 on the same trusted local network can reach it.

## Use it

1. Start `wifi_listener.py` on the laptop.
2. Confirm the ESP32 has connected to Wi-Fi. For setup/debugging, open Arduino Serial Monitor at **115200 baud**.
3. Press and release the ESP32 BOOT button.
4. The listener should report the trigger, and Chrome automation should begin.

The Flask listener ignores additional triggers during its five-second cooldown.

## Troubleshooting

- **ESP32 does not connect to Wi-Fi:** check the SSID/password and use a compatible 2.4 GHz network.
- **ESP32 cannot reach the laptop:** check that both devices are on the same network, update `TRIGGER_URL` with the laptop's current IPv4 address, and allow Python through Windows Firewall on the Private profile.
- **Port 5000 is already in use:** stop the other process using that port or change the Flask port and the firmware URL to the same new port.
- **No automation starts:** make sure `wifi_listener.py` is running and that the terminal shows no Python import or dependency errors.
- **Clicks land in the wrong place:** recalibrate the coordinates in `monster_finder.py`; browser zoom, window size, scrolling, and page layout all affect them.
- **Arduino upload fails:** check the selected board and COM port, and close Serial Monitor before uploading.

## Safety and limitations

- This is coordinate-based browser automation; it can click the wrong item if the page changes.
- Verify the product and cart manually. The current code does not implement product recognition or a verified add-to-cart/checkout flow.
- Do not expose the Flask listener to the public internet. It has no authentication and is intended only for a trusted local network.
- Keep final purchase and payment confirmation manual.
