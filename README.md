# Monster Energy Button 🥤🔘

A physical ESP32 BOOT button that sends a Wi-Fi request to a Python listener on your laptop. The laptop then opens Swiggy Instamart, searches for Monster Energy, and performs the configured product click.

## How it works

1. The ESP32 connects to the same Wi-Fi network as the laptop.
2. Pressing the ESP32 BOOT button sends an HTTP GET request to the laptop at `http://192.168.29.101:5000/trigger`.
3. `wifi_listener.py` receives the request and starts `search_swiggy_instamart()` from `monster_finder.py`.
4. The Python automation opens Instamart and uses the configured screen coordinates.

The ESP32 does not need to be connected to the laptop by USB during normal use. USB is still needed to upload firmware and can be used for serial debugging.

## Setup

### 1. Configure the ESP32 Wi-Fi firmware

Open `esp32_trigger.ino` in Arduino IDE and set:

- `WIFI_SSID` to your Wi-Fi network name.
- `WIFI_PASSWORD` to that network's password.
- `TRIGGER_URL` to your laptop's current IPv4 address and port 5000.

Example:

```cpp
const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";
const char* TRIGGER_URL = "http://192.168.29.101:5000/trigger";
```

Do not commit real Wi-Fi credentials to a public repository. Enter them locally in Arduino IDE and do not push the credential-filled sketch.

Select the correct ESP32 board and upload the sketch over USB.

### 2. Set up the laptop

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the listener:

```bash
python wifi_listener.py
```

Keep the listener terminal open. If Windows Firewall asks, allow Python on your Private network. The laptop and ESP32 must be on the same Wi-Fi network, and the laptop IP in `TRIGGER_URL` must be current.

### 3. Check the automation coordinates

Open `monster_finder.py` and adjust the search/product coordinates for the laptop's screen and browser layout. UI coordinates can change with window size, page layout, and scrolling.

## Usage

1. Start `wifi_listener.py` on the laptop.
2. Confirm the ESP32 connects to Wi-Fi (optional: view Arduino Serial Monitor at 115200 baud during setup).
3. Press the ESP32 BOOT button.
4. The laptop should receive the trigger and start the browser automation.

The listener has a five-second cooldown. Review the cart and complete any checkout/payment steps yourself.

## Troubleshooting

- **ESP32 cannot connect:** Check the Wi-Fi name/password and confirm the network is 2.4 GHz if your ESP32 board does not support 5 GHz.
- **Laptop not reached:** Confirm the laptop IP, that both devices are on the same network, and that Windows Firewall permits Python on the Private network.
- **No browser action:** Confirm `wifi_listener.py` is running and that `monster_finder.py` and its dependencies are in the same project folder.
- **Wrong clicks:** Re-record coordinates with the same browser window size and page state used during automation.

## Safety

This project automates browser interactions. Page changes can cause incorrect clicks. Check the selected product and cart before proceeding. Do not automate final purchase/payment confirmation.
