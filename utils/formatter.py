import sys
import os
from PIL import Image

def make_single_gif(img: Image.Image, out_path: str) -> None:
    """
    יוצר GIF רגיל (תמונה בודדת) ללא Dithering וללא Alpha.
    """
    # לוודא שאין Alpha
    rgb = img.convert("RGB")
    # המרה לפלטת 256 צבעים בלי Dithering
    pal = rgb.convert("P", palette=Image.ADAPTIVE, colors=256, dither=Image.NONE)
    pal.save(out_path, format="GIF", optimize=False)


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python formatter.py <frames_dir>")
        sys.exit(1)

    frames_dir = sys.argv[1]
    if not os.path.isdir(frames_dir):
        print(f"Directory not found: {frames_dir}")
        sys.exit(1)

    frame_files = sorted(
        f for f in os.listdir(frames_dir)
        if f.lower().endswith(".png")
    )

    if not frame_files:
        print("No PNG frames found in directory.")
        sys.exit(0)

    # ... [לולאת ההמרה ל-GIF ו-JPG כפי שסופקה בקובץ] ...
    for name in frame_files:
        png_path = os.path.join(frames_dir, name)
        base = os.path.splitext(png_path)[0]

        img = Image.open(png_path).convert("RGB")

        # --- GIF ---
        gif_path = base + ".gif"
        make_single_gif(img, gif_path)
        print(f"Converted {name} to GIF.")

        # --- JPG ---
        # קוד המרת JPG כפי שהיה בקובץ המקורי...
        # jpg_path = base + ".jpg"
        # img.save(jpg_path, format="JPEG", quality=95)
        # print(f"Converted {name} to JPG.")

if __name__ == "__main__":
    main()