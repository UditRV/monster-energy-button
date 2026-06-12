# Monster Energy Button 🥤🔘

A physical button (ESP32 BOOT button) that automatically opens Swiggy Instamart,
searches for "monster energy drink", and adds the top result to cart.

## How it works

1. `esp32_trigger/esp32_trigger.ino` runs on an ESP32. Pressing the onboard BOOT
   button (GPIO0) sends `"TRIGGER"` over serial.
2. `monster_finder.py` listens on the serial port (default `COM12` @ 115200 baud).
   On receiving `TRIGGER`, it:
   - Opens Chrome to `https://www.swiggy.com/instamart`
   - Clicks the search bar and types "monster energy drink"
   - Presses Enter to search
   - Double-clicks the first product to add it to cart

## Setup

### Hardware / Firmware
1. Open `esp32_trigger/esp32_trigger.ino` in Arduino IDE.
2. Select Board: **ESP32 Dev Module**, Port: your ESP32's COM port.
3. Upload the sketch.

### Python Script
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Edit constants at the top of `monster_finder.py` if needed:
   - `COM_PORT` — serial port of your ESP32 (default `COM12`)
   - `SEARCH_BAR_X`, `SEARCH_BAR_Y` — screen coords of the Instamart search bar
   - `DOUBLE_CLICK_X`, `DOUBLE_CLICK_Y` — screen coords of the first product
3. Run:
   ```bash
   python monster_finder.py
   ```

> ⚠️ Screen coordinates are resolution/layout-dependent. Adjust them to match
> your display and browser window position.

## Usage

1. Run `monster_finder.py` (make sure Arduino IDE Serial Monitor is closed —
   it locks the COM port).
2. Press the BOOT button on the ESP32.
3. Watch Chrome open, search, and add Monster Energy to your cart.

There's a 5-second cooldown between triggers to prevent accidental double-presses.

## Disclaimer

This automates clicks/keystrokes on your own machine for personal convenience.
Use responsibly and at your own risk — UI automation can break if page layouts change.
