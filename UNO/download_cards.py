import urllib.request
import os

BASE_URL = "https://raw.githubusercontent.com/bennuttall/uno/master/images"
CARDS_DIR = os.path.join(os.path.dirname(__file__), "assets", "cards")

os.makedirs(CARDS_DIR, exist_ok=True)

files = [
    # Red
    "red_0.png", "red_1.png", "red_2.png", "red_3.png", "red_4.png",
    "red_5.png", "red_6.png", "red_7.png", "red_8.png", "red_9.png",
    "red_skip.png", "red_reverse.png", "red_%2B2.png",
    # Green
    "green_0.png", "green_1.png", "green_2.png", "green_3.png", "green_4.png",
    "green_5.png", "green_6.png", "green_7.png", "green_8.png", "green_9.png",
    "green_skip.png", "green_reverse.png", "green_%2B2.png",
    # Blue
    "blue_0.png", "blue_1.png", "blue_2.png", "blue_3.png", "blue_4.png",
    "blue_5.png", "blue_6.png", "blue_7.png", "blue_8.png", "blue_9.png",
    "blue_skip.png", "blue_reverse.png", "blue_%2B2.png",
    # Yellow
    "yellow_0.png", "yellow_1.png", "yellow_2.png", "yellow_3.png", "yellow_4.png",
    "yellow_5.png", "yellow_6.png", "yellow_7.png", "yellow_8.png", "yellow_9.png",
    "yellow_skip.png", "yellow_reverse.png", "yellow_%2B2.png",
    # Wild
    "black_wildcard.png", "black_%2B4.png",
    # Back
    "back.png",
]

for f in files:
    dest = os.path.join(CARDS_DIR, f)
    if os.path.exists(dest):
        print(f"  SKIP (exists): {f}")
        continue
    url = f"{BASE_URL}/{f}"
    print(f"  Downloading: {f}...", end=" ")
    try:
        urllib.request.urlretrieve(url, dest)
        size_kb = os.path.getsize(dest) / 1024
        print(f"OK ({size_kb:.1f} KB)")
    except Exception as e:
        print(f"FAILED: {e}")

print("\nDone!")
