import sys
import time
import subprocess
import os
from datetime import datetime
import urllib.request
import urllib.error
import re
from enum import Enum
from io import BytesIO

# --- ייבוא הקונפיגורציה ---
import config
# --------------------------

try:
    from PIL import Image
except ImportError:
    Image = None

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# החלפת קבועים קשיחים בערכי config
APPIUM_BIN = config.APPIUM_BIN_PATH
SAMSUNG_IME = config.SAMSUNG_IME
APPIUM_IME = config.APPIUM_IME

# --- VERSION / COLORS / HELP METADATA ---
VERSION = "2.80" 
VERBOSE = False
USE_COLOR = sys.stdout.isatty()

# ANSI color codes
ANSI_RESET = "\033[0m"
ANSI_BOLD = "\033[1m"
ANSI_CYAN = "\033[96m"
ANSI_YELLOW = "\033[93m"

# (שאר הפונקציות המסייעות והלוגיקה של main.py ממשיכים כרגיל, אך משתמשים ב-config):

# Display/Panel Constants
EXPECTED_SCREEN_WIDTH = config.EXPECTED_SCREEN_WIDTH
EXPECTED_SCREEN_HEIGHT = config.EXPECTED_SCREEN_HEIGHT
STATUS_PIXEL_X = config.STATUS_PIXEL_X
STATUS_PIXEL_Y = config.STATUS_PIXEL_Y
DISPLAY_ON_RGB = config.DISPLAY_ON_RGB
DISPLAY_OFF_RGB = config.DISPLAY_OFF_RGB
# ... [שאר הקוד של ipixel_automation.py כפי שסופק]
# ודא שבכל מקום שבו היה שימוש בקבוע קשיח, הוא הוחלף ל-config.VALUE

def run_adb(args, timeout=5):
    # שימוש ב-config.ANDROID_UDID
    cmd = ["adb", "-s", config.ANDROID_UDID] + args
    # ... [המשך הפונקציה]

def create_driver():
    caps = {
        "platformName": "Android", "automationName": "UiAutomator2",
        "deviceName": config.ANDROID_UDID, "udid": config.ANDROID_UDID,
        "newCommandTimeout": 300, "unicodeKeyboard": True,
        "appPackage": config.IPIXEL_PACKAGE, "appActivity": config.IPIXEL_ACTIVITY,
        "noReset": True
    }
    return webdriver.Remote(config.APPIUM_SERVER_URL, options=UiAutomator2Options().load_capabilities(caps))

# ... [המשך הקוד המלא של ipixel_automation.py] ...