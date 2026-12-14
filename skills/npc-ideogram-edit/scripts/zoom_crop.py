"""Cắt và phóng to một vùng ảnh để soát chữ, dấu tiếng Việt.

Dùng:
    python zoom_crop.py anh.png x0 y0 x1 y1 [--scale 4] [--out zoom.png]

Tọa độ tính theo điểm ảnh của ảnh gốc (x0,y0 = góc trên trái; x1,y1 = góc dưới phải).
Cần: pip install pillow
"""
import argparse
from pathlib import Path

from PIL import Image


def main():
    p = argparse.ArgumentParser(description="Crop and enlarge an image region to check text.")
    p.add_argument("image")
    p.add_argument("box", nargs=4, type=int, metavar=("X0", "Y0", "X1", "Y1"))
    p.add_argument("--scale", type=int, default=4)
    p.add_argument("--out")
    a = p.parse_args()

    im = Image.open(a.image).convert("RGB")
    x0, y0, x1, y1 = a.box
    crop = im.crop((x0, y0, x1, y1))
    crop = crop.resize((crop.width * a.scale, crop.height * a.scale), Image.LANCZOS)
    out = a.out or str(Path(a.image).with_name(Path(a.image).stem + f"_zoom_{x0}_{y0}.png"))
    crop.save(out)
    print(out)


if __name__ == "__main__":
    main()
