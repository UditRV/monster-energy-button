# Monster Energy Button ⚡

A physical ESP32 button that triggers desktop browser automation on a Windows laptop over Wi-Fi.

Press the ESP32 **BOOT** button and the laptop receives a local HTTP request, opens Swiggy Instamart in Chrome, searches for **Monster Energy Drink**, and double-clicks a configured screen position.

> **Current functionality:** this project performs a search and a coordinate-based double-click. It does not visually identify the Monster product, verify the selected item, or implement a verified add-to-cart or checkout flow. Always inspect the browser yourself.

## System overview

```text
ESP32 BOOT button
       |
       | Wi-Fi / HTTP GET
       v
Laptop: Flask listener (wifi_listener.py)
       |
       | starts automation thread
       v
PyAutoGUI (monster_finder.py)
       |
       v
Chrome -> Swiggy Instamart -> search -> configured result click
```

The ESP32 and laptop must be on the same local Wi-Fi network. USB is used to flash the ESP32 and optionally view serial diagnostics; it is not needed for normal button operation.

## Repository contents

| File | Description |
|---|---|
| `esp32_trigger.ino` | ESP32 firmware for Wi-Fi connection and BOOT-button HTTP trigger |
| `wifi_listener.py` | Flask server, health endpoint, cooldown and duplicate-trigger protection |
| `monster_finder.py` | Chrome launch, Instamart search and coordinate-based result click |
| `requirements.txt` | Python packages |
| `.gitignore` | Excludes Python cache and virtual-environment files |

## Requirements

- ESP32 development board with BOOT button connected to GPIO 0.
- Windows laptop with Google Chrome.
- Python 3.10 or newer.
- Arduino IDE with the Espressif ESP32 board package.
- ESP32 and laptop on the same Wi-Fi network. Many ESP32 boards require 2.4 GHz Wi-Fi.

## Initial configuration

### ESP32 Wi-Fi and laptop address

In `esp32_trigger.ino`, configure the Wi-Fi name and password locally:

```cpp
const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
```

Set `TRIGGER_URL` to the laptop's current IPv4 address:

```cpp
const char* TRIGGER_URL = "http://192.168.29.101:5000/trigger";
```

The address above is an example from the development setup. If the laptop's address changes, find the current Wi-Fi IPv4 address with `ipconfig` and update the firmware.

**Never commit real Wi-Fi credentials.** Keep the credential-filled sketch local and do not push it to the repository.

Select the correct ESP32 board and COM port in Arduino IDE, connect the board over USB, and upload the sketch. The Serial Monitor uses **115200 baud**.

### Browser coordinates

The automation uses screen coordinates defined near the top of `monster_finder.py`:

```python
SEARCH_BAR_X = 1213
SEARCH_BAR_Y = 203
RESULT_DOUBLE_CLICK_X = 1074
RESULT_DOUBLE_CLICK_Y = 825
```

These values are specific to the original development layout. They may need recalibration if the screen resolution, browser zoom, window size, page layout or scroll position changes. The script checks that the coordinates are within the current screen, but that cannot guarantee they point to the intended controls.

Keep Chrome maximized and use a consistent display setup when calibrating.

## Run the laptop listener

Open PowerShell in the cloned repository folder and install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Start the Flask listener:

```powershell
python wifi_listener.py
```

Leave this terminal running while using the button.

The listener exposes:
- `GET /health` — confirms the local service is online.
- `GET /trigger` — accepts an ESP32 trigger and starts automation.

You can check the health endpoint from the laptop at:

```text
http://127.0.0.1:5000/health
```

If Windows Firewall prompts you, allow Python on **Private networks only**. Do not expose port 5000 to the public internet or configure router port forwarding.

## Use the button

1. Start `wifi_listener.py` on the laptop.
2. Confirm the ESP32 connects to Wi-Fi. The Serial Monitor can show its connection status and assigned IP.
3. Press and release the ESP32 BOOT button.
4. The laptop accepts the request and starts the browser automation.
5. Inspect the search results and selected item manually.

The listener rejects triggers while an automation is running and applies a five-second cooldown between accepted triggers.

## Safety and limitations

- **Coordinate-based:** page changes can cause clicks on the wrong control or product.
- **No product verification:** the script does not inspect product names, images, prices or stock.
- **No automated checkout:** final cart review, purchase and payment must remain manual.
- **Local network only:** the Flask endpoint has no authentication. Use it only on a trusted private network.
- **Fail-safe:** PyAutoGUI's corner fail-safe is enabled. Move the mouse to a screen corner to abort an automation sequence.

## Troubleshooting

| Problem | What to check |
|---|---|
| ESP32 will not connect | Verify SSID/password and compatible 2.4 GHz Wi-Fi |
| Laptop does not receive trigger | Confirm both devices share the network, update the laptop IP in `TRIGGER_URL`, and check Windows Private-network firewall permissions |
| Listener will not start | Install `requirements.txt`; check whether another process is using port 5000 |
| Listener says busy/cooldown | Wait for the current automation to finish or for the cooldown to expire |
| Chrome does not open | Confirm Chrome is installed and available through the Windows Start/Run command |
| Clicks miss their targets | Recalibrate the coordinates in `monster_finder.py`; check resolution, zoom, window size and page state |
| ESP32 upload fails | Verify board and COM-port selection; close Serial Monitor before uploading |

## License

No license has been specified for this repository yet.