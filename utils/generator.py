# -*- coding: utf-8 -*-
"""
generator.py
Create 64x20 GIF images for LED display, using central config.
"""
import os
import argparse
import sys
from typing import Tuple, List
from PIL import Image, ImageDraw, ImageFont

# --- ייבוא הקונפיגורציה ---
# הוספת נתיב לספרייה האב
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
# --------------------------

VERSION = "1.0.3"

# קבועים גלובליים מתוך config
WIDTH = config.DISPLAY_WIDTH
HEIGHT = config.DISPLAY_HEIGHT

# מחק את כל הקבועים הקשיחים הקודמים: DEFAULT_LATIN_FONT_PATH, DEFAULT_TIMER_FONT_SIZE וכו'.

# ---------------------------- UTIL ----------------------------
# ... [הפונקציות load_font, save_as_gif, render_timer_frame_with_toggle, וכו' נשארות זהות] ...

def main():
    parser = build_arg_parser() # [הנחיה: הנח את פונקציית build_arg_parser כפי שהייתה ב-make_display_images_ttf.py]
    args = parser.parse_args()

    # ... [שאר הלוגיקה של ניתוח ארגומנטים] ...
    
    # ------------------ TIMER MODE ------------------
    if args.timer:
        # ... [לוגיקת הטיימר] ...
        out_dir = config.TIMER_OUT_DIR # שימוש ב-config

        # שימוש ב-config
        font = load_font(config.FONT_TIMER_PATH, config.FONT_SIZE_TIMER)
        fg = args.fg if args.fg else config.DEFAULT_FG
        bg = args.bg if args.bg else config.DEFAULT_BG
        offset_y = config.OFFSET_Y_TIMER
        
        # ... [המשך לולאת הטיימר] ...
        
    # ------------------ TEXT MODES ------------------
    # שימוש ב-config לנתיבי הפונטים
    if args.hebrew:
        font = load_font(config.FONT_HEBREW_PATH, config.FONT_SIZE_HEBREW)
        offset_y = config.OFFSET_Y_HEBREW
    else:
        font = load_font(config.FONT_LATIN_PATH, config.FONT_SIZE_LATIN)
        offset_y = config.OFFSET_Y_LATIN

    # ... [המשך לוגיקת הגלילה והסטטי] ...
    if args.scroll:
        os.makedirs(config.SCROLL_OUT_DIR, exist_ok=True) # שימוש ב-config
        # ... [שמירת הפריימים ב-config.SCROLL_OUT_DIR] ...
        
# ... [הקוד המלא של make_display_images_ttf.py ממשיך מכאן, עם החלפת הקבועים]