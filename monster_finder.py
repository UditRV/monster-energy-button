import time

import pyautogui

# Adjust these coordinates for your display and the current Instamart layout.
SEARCH_BAR_X = 1213
SEARCH_BAR_Y = 203
RESULT_DOUBLE_CLICK_X = 1074
RESULT_DOUBLE_CLICK_Y = 825


def search_swiggy_instamart():
    """Open Instamart, search for Monster Energy Drink, and click configured result coordinates."""
    print("\n[ACTION] Opening Swiggy Instamart...")

    pyautogui.hotkey("win", "r")
    time.sleep(0.5)
    pyautogui.write("chrome https://www.swiggy.com/instamart")
    pyautogui.press("enter")
    time.sleep(8)

    print(
        f"[CLICK] Search bar at ({SEARCH_BAR_X}, {SEARCH_BAR_Y}) "
        "- 3 clicks with 1.5-second gaps"
    )
    for click_number in range(1, 4):
        print(f"  Click {click_number}...")
        pyautogui.click(SEARCH_BAR_X, SEARCH_BAR_Y)
        if click_number < 3:
            time.sleep(1.5)

    pyautogui.hotkey("ctrl", "a")
    pyautogui.press("delete")
    time.sleep(0.3)

    query = "monster energy drink"
    print(f"[TYPING] {query}")
    pyautogui.write(query, interval=0.05)
    time.sleep(0.5)
    pyautogui.press("enter")

    print("[WAIT] Waiting 4 seconds for search results...")
    time.sleep(4)

    print(
        f"[DOUBLE-CLICK] Result coordinates "
        f"({RESULT_DOUBLE_CLICK_X}, {RESULT_DOUBLE_CLICK_Y})"
    )
    pyautogui.doubleClick(RESULT_DOUBLE_CLICK_X, RESULT_DOUBLE_CLICK_Y)

    print("[DONE] Search and configured result double-click completed.")
    print("[MANUAL CHECK] Verify the selected item and cart in the browser.")
