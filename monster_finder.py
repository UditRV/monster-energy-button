"""Coordinate-based Swiggy Instamart browser automation."""

import logging
import time

import pyautogui

# Calibrated for one screen/browser layout. Adjust if your display changes.
SEARCH_BAR_X = 1213
SEARCH_BAR_Y = 203
RESULT_DOUBLE_CLICK_X = 1074
RESULT_DOUBLE_CLICK_Y = 825

INSTAMART_URL = "https://www.swiggy.com/instamart"
SEARCH_QUERY = "monster energy drink"

# Keep PyAutoGUI's corner fail-safe enabled: move the mouse to a screen
# corner to abort automation if something goes wrong.
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.15

logger = logging.getLogger("monster-button.automation")


def _validate_coordinates():
    """Fail early if saved coordinates are outside the current screen."""
    width, height = pyautogui.size()
    points = {
        "search bar": (SEARCH_BAR_X, SEARCH_BAR_Y),
        "result": (RESULT_DOUBLE_CLICK_X, RESULT_DOUBLE_CLICK_Y),
    }

    for label, (x, y) in points.items():
        if not (0 <= x < width and 0 <= y < height):
            raise ValueError(
                f"{label} coordinate ({x}, {y}) is outside "
                f"the current screen ({width}x{height})."
            )


def search_swiggy_instamart():
    """Open Instamart, search, then double-click the configured result position.

    This is coordinate-based automation. It does not identify a product or
    verify that the result clicked is Monster Energy.
    """
    _validate_coordinates()
    logger.info("Opening Swiggy Instamart.")

    pyautogui.hotkey("win", "r")
    time.sleep(0.5)
    pyautogui.write(f"chrome {INSTAMART_URL}")
    pyautogui.press("enter")
    time.sleep(8)

    logger.info(
        "Focusing search field at (%s, %s).",
        SEARCH_BAR_X,
        SEARCH_BAR_Y,
    )
    for click_number in range(3):
        pyautogui.click(SEARCH_BAR_X, SEARCH_BAR_Y)
        if click_number < 2:
            time.sleep(1.5)

    pyautogui.hotkey("ctrl", "a")
    pyautogui.press("backspace")
    pyautogui.write(SEARCH_QUERY, interval=0.05)
    pyautogui.press("enter")

    logger.info("Searching for: %s", SEARCH_QUERY)
    time.sleep(4)

    logger.info(
        "Double-clicking configured result position (%s, %s).",
        RESULT_DOUBLE_CLICK_X,
        RESULT_DOUBLE_CLICK_Y,
    )
    pyautogui.doubleClick(RESULT_DOUBLE_CLICK_X, RESULT_DOUBLE_CLICK_Y)

    logger.info(
        "Search sequence completed. Inspect the browser and cart manually."
    )
