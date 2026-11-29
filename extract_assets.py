from collections import deque
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
SHEET_PATH = BASE_DIR / "game_asset_sheet.png"
OUTPUT_DIR = BASE_DIR / "assets"

# Crop coordinates are (left, top, right, bottom), measured on the
# 1536 x 1024 generated spritesheet.
CROPS = {
    "background.png": (12, 15, 644, 588),

    "basket.png": (655, 30, 1020, 255),
    "apple.png": (1020, 28, 1215, 240),
    "orange.png": (1210, 25, 1395, 235),
    "banana.png": (1380, 25, 1536, 235),    
    "grapes.png": (680, 235, 895, 475),
    "strawberry.png": (905, 235, 1110, 470),
    "cherry.png": (1135, 230, 1318, 470),
    "pineapple.png": (1350, 225, 1536, 485),

    "bomb.png": (680, 445, 875, 650),
    "star.png": (875, 470, 1065, 650),
    "heart.png": (1065, 475, 1230, 650),
    "coin.png": (1225, 470, 1380, 645),
    "diamond.png": (1370, 475, 1536, 650),

    "game_logo.png": (12, 610, 535, 790),
    "score_panel.png": (550, 640, 845, 815),
    "lives_panel.png": (870, 640, 1175, 815),

    "play_button.png": (1215, 630, 1515, 735),
    "restart_button.png": (1215, 735, 1515, 820),
    "menu_button.png": (1215, 815, 1515, 905),

    "game_over.png": (10, 790, 475, 1024),
    "trophy.png": (475, 815, 705, 1024),
    "you_win.png": (695, 825, 1055, 1024),
    "medal.png": (1060, 825, 1225, 1024),
    "left_arrow.png": (1225, 900, 1385, 1024),
    "right_arrow.png": (1380, 900, 1536, 1024),
}


def looks_like_checkerboard(pixel):
    """Return True for the pale, nearly neutral checkerboard pixels."""
    r, g, b = pixel
    return (
        min(r, g, b) >= 145
        and max(r, g, b) - min(r, g, b) <= 22
    )


def remove_connected_checkerboard(image):
    """
    Make checkerboard pixels transparent, but only when connected to the
    crop's outside edge. This helps preserve enclosed white details such
    as highlights and lettering.
    """
    image = image.convert("RGBA")
    pixels = image.load()
    width, height = image.size

    visited = bytearray(width * height)
    queue = deque()

    def add_if_background(x, y):
        index = y * width + x
        if not visited[index] and looks_like_checkerboard(pixels[x, y][:3]):
            visited[index] = 1
            queue.append((x, y))

    # Seed the flood fill from all four edges.
    for x in range(width):
        add_if_background(x, 0)
        add_if_background(x, height - 1)

    for y in range(height):
        add_if_background(0, y)
        add_if_background(width - 1, y)

    # Four-way flood fill through connected checkerboard-colored pixels.
    while queue:
        x, y = queue.popleft()
        pixels[x, y] = (0, 0, 0, 0)

        if x > 0:
            add_if_background(x - 1, y)
        if x + 1 < width:
            add_if_background(x + 1, y)
        if y > 0:
            add_if_background(x, y - 1)
        if y + 1 < height:
            add_if_background(x, y + 1)

    # Trim transparent margins around the extracted object.
    alpha = image.getchannel("A")
    bounds = alpha.getbbox()
    if bounds:
        image = image.crop(bounds)

    return image


def main():
    if not SHEET_PATH.exists():
        raise FileNotFoundError(
            f"Could not find {SHEET_PATH.name}.\n"
            "Place the spritesheet beside this script and name it "
            "'game_asset_sheet.png'."
        )

    sheet = Image.open(SHEET_PATH).convert("RGB")

    if sheet.size != (1536, 1024):
        print(
            f"Note: expected a 1536x1024 sheet, but found "
            f"{sheet.width}x{sheet.height}. The predefined crop "
            "coordinates may need adjustment."
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for filename, box in CROPS.items():
        cropped = sheet.crop(box)

        # The background is a complete rectangular scene, not a sprite.
        # Keep it intact; remove the checkerboard from the other assets.
        if filename != "background.png":
            cropped = remove_connected_checkerboard(cropped)
        else:
            cropped = cropped.convert("RGBA")

        destination = OUTPUT_DIR / filename
        cropped.save(destination, "PNG")
        print(f"Saved: {destination.relative_to(BASE_DIR)}")

    print(f"\nFinished. Extracted {len(CROPS)} PNG files into: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
