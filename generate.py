import math
import polars as pl
from PIL import Image, ImageDraw
from pathlib import Path


SAMPLES = [
    {"radius": 150, "offset_x": 0, "offset_y": 0, "score":1},
    {"radius": 60, "offset_x": 80, "offset_y": -50, "score":2},
    {"radius": 140, "offset_x": 0, "offset_y": 0, "score": 3},
    {"radius": 130, "offset_x": 40, "offset_y": 0, "score": 4},
    {"radius": 120, "offset_x": 0, "offset_y": -45, "score": 5},
    {"radius": 110, "offset_x": -50, "offset_y": 30, "score": 1},
    {"radius": 100, "offset_x": 60, "offset_y": 60, "score": 2},
    {"radius": 85, "offset_x": -80, "offset_y": 0, "score": 3},
    {"radius": 70, "offset_x": 0, "offset_y": 100, "score": 4},
    {"radius": 45, "offset_x": -110, "offset_y": 90, "score": 5},
]

def angle_to_pos(center, angle, distance) -> tuple:
    rad_angle = math.radians(angle)
    x = center[0] + distance * math.sin(rad_angle)
    y = center[1] - distance * math.cos(rad_angle)
    return x, y

def draw_clock(size=400, radius=150, offset=(0, 0), hour=11, minute=10):    
    center = ((size/2) + offset[0], (size/2) + offset[1])
    p1 = (center[0] - radius, center[1] - radius)
    p2 = (center[0] + radius, center[1] + radius)
    distance = radius * 0.85
    
    clock = Image.new("L", size=(size, size), color = 255)
    draw = ImageDraw.Draw(clock)
    draw.ellipse((p1, p2), outline=0, width=4)
    for n in range(1, 13):
        num_angle = 30 * n
        num_pos = angle_to_pos(center, num_angle, distance)
        draw.text(num_pos, str(n), anchor="mm", font_size=radius * 0.16, fill=0)
    hour_angle = 30 * hour + 0.5 * minute
    hour_length = radius * 0.45
    draw.line((center, angle_to_pos(center, hour_angle, hour_length)), fill=0, width=4)
    minute_angle = 6 * minute
    minute_length = radius * 0.7
    draw.line((center, angle_to_pos(center, minute_angle, minute_length)), fill=0, width=4)
    return clock

def make_samples():
    Path("samples").mkdir(exist_ok=True)

    rows = []
    for i, sample in enumerate(SAMPLES, start=1):
        filename = f"clock_{i:02d}.png"
        img = draw_clock(radius=sample["radius"], offset=(sample["offset_x"], sample["offset_y"]))
        img.save(f"samples/{filename}")
        rows.append({"filename": filename, **sample})
    pl.DataFrame(rows).write_csv("samples/samples.csv")

if __name__ == "__main__":
    make_samples()