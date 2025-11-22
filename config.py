import os
from typing import Final

# --- זיהוי נתיב משתמש אוטומטי ---
# זה מחליף את ה-C:\Users\XXXX ויהפוך את נתיבי הפונטים לניידים.
USER_HOME: Final[str] = os.path.expanduser("~") 
PROJECT_ROOT: Final[str] = os.path.dirname(os.path.abspath(__file__))

# --- SYSTEM CONFIGURATION ---

# 🛑 חובה לעדכן: Appium Binary Path 🛑
# נתיב זה עשוי להשתנות בין התקנות. אנא החלף את הנתיב המלא לנתיב הנכון במחשב שלך.
# דוגמה: r"C:\Users\YourName\AppData\Roaming\npm\appium.cmd"
APPIUM_BIN_PATH: Final[str] = r"C:\Users\YOUR_USERNAME\AppData\Roaming\npm\appium.cmd"

# --- DEVICE & APPIUM CONNECTION CONFIG ---

# מזהה ADB של מכשיר האנדרואיד (למשל, כתובת IP ופורט או UDID פיזי)
ANDROID_UDID: Final[str] = "192.168.68.50:5555"
APPIUM_SERVER_URL: Final[str] = "http://127.0.0.1:4723/wd/hub"

# פרטי האפליקציה בטלפון
IPIXEL_PACKAGE: Final[str] = "com.wifiled.ipixels"
IPIXEL_ACTIVITY: Final[str] = "com.wifiled.ipixels.MainActivity"

# שמות ה-IME (Input Method Editor)
SAMSUNG_IME: Final[str] = "com.samsung.android.honeyboard/.service.HoneyBoardService"
APPIUM_IME: Final[str] = "io.appium.settings/.AppiumIME" 


# --- FONT & GENERATION CONFIG ---

# נתיב בסיס לפונטים: משתמש ב-USER_HOME שזוהה אוטומטית.
FONT_BASE_DIR: Final[str] = os.path.join(USER_HOME, r"AppData\Local\Microsoft\Windows\Fonts")

# נתיבים לפונטים - נתיבים אלו מניחים שהפונטים מותקנים במיקום ברירת המחדל של Windows
FONT_LATIN_PATH: Final[str] = os.path.join(FONT_BASE_DIR, "NotoSans-Regular.ttf")
FONT_HEBREW_PATH: Final[str] = os.path.join(FONT_BASE_DIR, "NotoSansHebrew-Regular.ttf")
FONT_TIMER_PATH: Final[str] = os.path.join(FONT_BASE_DIR, "fs-sevegment.ttf")

# גדלים והיסטים אנכיים (Vertical Offsets) - נלקח מ-make_display_images_ttf.py
FONT_SIZE_LATIN: Final[int] = 16
FONT_SIZE_HEBREW: Final[int] = 18
FONT_SIZE_TIMER: Final[int] = 16

OFFSET_Y_LATIN: Final[int] = 0
OFFSET_Y_HEBREW: Final[int] = -5
OFFSET_Y_TIMER: Final[int] = 0

# צבעי ברירת מחדל
DEFAULT_FG_COLOR: Final[str] = "#FFFFFF" # צבע חזית
DEFAULT_BG_COLOR: Final[str] = "#000000" # צבע רקע


# --- DISPLAY HARDWARE CONSTANTS ---

# רזולוציית הפאנל הפיזית
DISPLAY_WIDTH: Final[int] = 64
DISPLAY_HEIGHT: Final[int] = 20

# רזולוציית הייחוס של מכשיר האנדרואיד (משמשת לחישוב קואורדינטות יחסיות)
EXPECTED_SCREEN_WIDTH: Final[int] = 1080 
EXPECTED_SCREEN_HEIGHT: Final[int] = 2280

# קואורדינטות פיקסל (ב-1080p) לבדיקת סטטוס פאנל (ON/OFF)
STATUS_PIXEL_X: Final[int] = 489
STATUS_PIXEL_Y: Final[int] = 416
DISPLAY_ON_RGB: Final[tuple[int, int, int]] = (255, 204, 0)
DISPLAY_OFF_RGB: Final[tuple[int, int, int]] = (153, 153, 153)


# --- DIRECTORY CONFIG ---

# תיקיות פלט מקומיות (נתיבים יחסיים לתיקיית הפרויקט - ניידים)
OUTPUT_DIR: Final[str] = os.path.join(PROJECT_ROOT, "output_text")
DEBUG_DIR: Final[str] = os.path.join(PROJECT_ROOT, "debug_output")

# תיקיות פלט ספציפיות
SCROLL_OUT_DIR: Final[str] = os.path.join(OUTPUT_DIR, "scroll")
TIMER_OUT_DIR: Final[str] = os.path.join(OUTPUT_DIR, "timer")

# נתיב יעד בתוך מכשיר האנדרואיד להעלאת קבצים
DEVICE_REMOTE_DIR: Final[str] = "/sdcard/test"