"""t11 S1: left panels of two existing figures, cropped for slides (pixel boxes checked by eye).

Run from the repo root: pixi run python tasks/t11-group-meeting-slides/S1/crops.py
"""
from PIL import Image

OUT = "tasks/t11-group-meeting-slides/S1"
JOBS = [("tasks/t04-gwtc-merger-incl/S4/hist_2026-09-27.png", (0, 0, 1312, 1100), "gwtc_hist_left_2026-12-02.png"),
        ("tasks/t10-sur-internal-tweaks/S2/iotaQ_maxL_2026-12-02.png", (0, 0, 1475, 1100), "iotaQ_maxL_left_2026-12-02.png")]
for src, box, name in JOBS:
    Image.open(src).crop(box).save(f"{OUT}/{name}")
    print(name, box)
