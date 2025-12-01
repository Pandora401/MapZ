import os
from PIL import Image

# -------------------------------------------------------
# CONFIG — CHANGE THIS
# -------------------------------------------------------
TILE_DIR = r"C:\Users\macca\OneDrive\Documents\Projects\MapZ\tiles"
ZOOM_LEVEL = 5                    # only build from this folder
TILE_SIZE = 256                   # your tiles are 256x256
OUTPUT_FILE = "full_map_z5.png"   # final compiled PNG

# -------------------------------------------------------
# Load tiles from z index 5
# -------------------------------------------------------
zoom_path = os.path.join(TILE_DIR, str(ZOOM_LEVEL))

if not os.path.exists(zoom_path):
    print(f"❌ ERROR: Zoom directory not found: {zoom_path}")
    exit(1)

tiles = []

for x_name in os.listdir(zoom_path):
    x_path = os.path.join(zoom_path, x_name)
    if not os.path.isdir(x_path):
        continue

    # ensure folder name is int
    try:
        x_index = int(x_name)
    except:
        continue

    for y_name in os.listdir(x_path):
        if not y_name.endswith(".webp"):
            continue

        try:
            y_index = int(y_name.replace(".webp", ""))
        except:
            continue

        full_path = os.path.join(x_path, y_name)
        tiles.append((x_index, y_index, full_path))

if not tiles:
    print("❌ No tiles found at zoom 5.")
    exit(1)

print(f"Found {len(tiles)} tiles at zoom {ZOOM_LEVEL}…")

# -------------------------------------------------------
# Determine map bounds
# -------------------------------------------------------
xs = [x for x, y, p in tiles]
ys = [y for x, y, p in tiles]

min_x, max_x = min(xs), max(xs)
min_y, max_y = min(ys), max(ys)

width = (max_x - min_x + 1) * TILE_SIZE
height = (max_y - min_y + 1) * TILE_SIZE

print(f"Building map of size {width} x {height}")

# -------------------------------------------------------
# Build output image
# -------------------------------------------------------
full_map = Image.new("RGBA", (width, height))

for x, y, path in tiles:
    try:
        tile = Image.open(path).convert("RGBA")
    except Exception as e:
        print(f"❌ Failed to load tile {path}: {e}")
        continue

    px = (x - min_x) * TILE_SIZE
    py = (y - min_y) * TILE_SIZE

    full_map.paste(tile, (px, py))

# -------------------------------------------------------
# Save final big PNG
# -------------------------------------------------------
full_map.save(OUTPUT_FILE)
print(f"\n✅ SAVED: {OUTPUT_FILE}")
