import numpy as np
import polars as pl
from PIL import Image
from pathlib import Path


IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".tif", ".tiff")

def load_ink(path):
    img = Image.open(path).convert("L")
    img_array = np.array(img)
    return img_array < 128

def measure(ink):
    if not ink.any():
        return {
            "ink_fraction": 0.0,
            "width": None,
            "height": None,
            "offset_x": None,
            "offset_y": None,
        }
    
    img_height, img_width = ink.shape
    ys, xs = np.nonzero(ink)

    left_edge = xs.min()
    right_edge = xs.max()
    top_edge = ys.max()
    bottom_edge = ys.min()

    box_height = top_edge - bottom_edge + 1
    box_width = right_edge - left_edge + 1

    box_y_mid = (top_edge + bottom_edge) / 2
    img_y_mid = img_height / 2
    offset_y = box_y_mid - img_y_mid

    box_x_mid = (right_edge + left_edge) / 2
    img_x_mid = img_width / 2
    offset_x = box_x_mid - img_x_mid

    return {
        "ink_fraction": ink.mean(),
        "width": box_width,
        "height": box_height,
        "offset_x": offset_x,
        "offset_y": offset_y,
    }

def measure_folder(folder):
    rows = []
    for path in sorted(Path(folder).iterdir()):
        if path.suffix.lower() in IMAGE_TYPES:
            ink = load_ink(path)
            measured = measure(ink)
            rows.append({"filename": path.name, **measured})
    return pl.DataFrame(rows)

if __name__ == "__main__":
    measure_folder("samples").write_csv("measurements.csv")