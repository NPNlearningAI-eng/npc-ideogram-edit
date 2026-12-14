"""Đo độ trôi màu qua chuỗi sửa ảnh: PSNR của một vùng KHÔNG sửa so với ảnh gốc.

PSNR càng cao càng giống ảnh gốc; "inf" = giống y hệt từng điểm ảnh (Snapback đang làm việc).
Dưới khoảng 30 dB là mắt bắt đầu thấy trôi màu, sạn.

Dùng:
    python drift_psnr.py goc.png x0 y0 x1 y1 luot01.png luot02.png ...

Ảnh khác cỡ ảnh gốc (model cloud hay trả ảnh nhỏ hơn) sẽ được co về cỡ ảnh gốc trước khi đo.
Chọn vùng mà không lượt nào sửa (ví dụ bầu trời, tòa nhà xa).
Cần: pip install pillow numpy
"""
import math
import sys

import numpy as np
from PIL import Image


def load(path, size=None):
    im = Image.open(path).convert("RGB")
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im).astype(np.float64)


def main():
    if len(sys.argv) < 7:
        print(__doc__)
        sys.exit(1)
    src = sys.argv[1]
    x0, y0, x1, y1 = map(int, sys.argv[2:6])
    ref_img = Image.open(src)
    ref = load(src)[y0:y1, x0:x1]
    for path in sys.argv[6:]:
        cur = load(path, ref_img.size)[y0:y1, x0:x1]
        mse = np.mean((ref - cur) ** 2)
        psnr = math.inf if mse == 0 else 10 * math.log10(255 ** 2 / mse)
        print(f"{path}\t{'inf' if psnr == math.inf else f'{psnr:.1f} dB'}")


if __name__ == "__main__":
    main()
