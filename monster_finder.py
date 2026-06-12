import serial
import pyautogui
import time
import sys

COM_PORT = 'COM12'
BAUD_RATE = 115200
COOLDOWN_SECONDS = 5
SEARCH_BAR_X = 1213
SEARCH_BAR_Y = 203
DOUBLE_CLICK_X = 1074
DOUBLE_CLICK_Y = 825
last_trigger_time = 0


def search_swiggy_instamart():
    print("\n[ACTION] Opening Swiggy Instamart...")

    # Open Chrome directly to Instamart
    pyautogui.hotkey('win', 'r')
    time.sleep(0.5)
    pyautogui.write('chrome https://www.swiggy.com/instamart')
    pyautogui.press('enter')
    time.sleep(8)  # Wait for page load

    # Click the search bar 3 times with 1.5-second intervals
    print(f"[CLICK] Clicking search bar at ({SEARCH_BAR_X}, {SEARCH_BAR_Y}) - 3 times with 1.5 sec gaps")
    for i in range(1, 4):
        print(f"  Click {i}...")
        pyautogui.click(SEARCH_BAR_X, SEARCH_BAR_Y)
        if i < 3:  # Don't wait after the last click
            time.sleep(1.5)

    # Clear any existing text
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('delete')
    time.sleep(0.3)

    # Type the search query
    print("[TYPING] monster energy drink")
    pyautogui.write('monster energy drink', interval=0.05)
    time.sleep(0.5)
    pyautogui.press('enter')

    # Wait 4 seconds after pressing Enter
    print("[WAIT] Waiting 4 seconds before double-click...")
    time.sleep(4)

    # Double-click at specified coordinates
    print(f"[DOUBLE-CLICK] At ({DOUBLE_CLICK_X}, {DOUBLE_CLICK_Y})")
    pyautogui.doubleClick(DOUBLE_CLICK_X, DOUBLE_CLICK_Y)

    print("[SUCCESS] Monster Energy search + double-click executed!")


def main():
    global last_trigger_time
    print("=" * 50)
    print("MONSTER ENERGY DRINK FINDER")
    print("=" * 50)
    print("\n[READY] Press BOOT button on ESP32")
    print("Press Ctrl+C to stop\n")

    try:
        ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)
        print(f"[CONNECTED] ESP32 on {COM_PORT}")

        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()
                print(f"[ESP32 SAYS]: {line}")
                if line == "TRIGGER":
                    current_time = time.time()
                    if current_time - last_trigger_time > COOLDOWN_SECONDS:
                        print("\n[TRIGGERED] Button pressed!")
                        search_swiggy_instamart()
                        last_trigger_time = current_time
                    else:
                        print("[IGNORED] Cooldown active")

    except serial.SerialException:
        print(f"\n[ERROR] Cannot open {COM_PORT}")
        print("Close Arduino IDE Serial Monitor first!")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[STOPPED]")
        ser.close()
        sys.exit(0)


if __name__ == "__main__":
    main()
