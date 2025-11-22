# -*- coding: utf-8 -*-
"""
uploader.py
Automation for pushing GIF frames and running the tap sequence in the iPixel app.
"""
import os
import time
import subprocess
import sys
import argparse

# --- ייבוא הקונפיגורציה ---
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
# --------------------------

from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.common.actions.action_builder import ActionBuilder

# מחק את כל הקבועים הקשיחים הקודמים: DEVICE_ID, DEFAULT_LOCAL_FRAMES_DIR וכו'.

# --------------------------------------------------------------------
# UTIL
# --------------------------------------------------------------------

def log(message: str) -> None:
    print(f"[UPLOADER] {message}")

def run_adb(args: List[str], device_id: str):
    # שימוש ב-config.ANDROID_UDID
    cmd = ["adb", "-s", config.ANDROID_UDID] + args
    subprocess.run(cmd, check=True)

def ensure_device_online(device_id: str) -> None:
    # ... [לוגיקה של בדיקת חיבור ADB] ...
    pass

def push_timer_frames(local_dir: str, remote_dir: str, device_id: str) -> None:
    # שימוש ב-config.DEVICE_REMOTE_DIR
    if not os.path.isdir(local_dir): 
        log(f"Local directory not found: {local_dir}. Skipping push.", "WARN")
        return

    # ... [המשך לוגיקת ה-push] ...

def create_driver(device_id: str) -> webdriver.Remote:
    # שימוש ב-config.IPIXEL_PACKAGE, config.IPIXEL_ACTIVITY, config.APPIUM_SERVER_URL
    opts = UiAutomator2Options()
    opts.device_name = device_id
    opts.udid = device_id
    opts.app_package = config.IPIXEL_PACKAGE
    opts.app_activity = config.IPIXEL_ACTIVITY
    opts.no_reset = True
    return webdriver.Remote(config.APPIUM_SERVER_URL, options=opts)


# ... [המשך הפונקציות tap, run_upload_flow] ...

# --------------------------------------------------------------------
# Main
# --------------------------------------------------------------------

def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Uploads GIF frames to Android and automates the loading sequence in the iPixel app.",
    )
    parser.add_argument(
        "--local-dir",
        type=str,
        default=config.SCROLL_OUT_DIR,  # שימוש ב-config
        help="Local directory with GIF frames (e.g., output_text/scroll).",
    )
    # ... [שאר הארגומנטים] ...
    return parser

def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()

    local_dir = args.local_dir
    remote_dir = config.DEVICE_REMOTE_DIR # שימוש ב-config
    device_id = config.ANDROID_UDID # שימוש ב-config
    
    # ... [המשך הפונקציה] ...