#!/usr/bin/env python3
"""icon.svg 와 같은 모양의 홈 화면 아이콘 PNG 를 만든다.

    python3 tools/make_icons.py

512 아이콘을 2배(1024)로 그린 뒤 LANCZOS 로 줄여 계단 현상을 없앤다.
iOS 는 apple-touch-icon 에 PNG 만 쓰므로 icon-180.png 가 필수다.
"""
import os

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

S = 512
SS = 1024  # 슈퍼샘플링 크기
K = SS / S

STOPS = [
    (0.00, (0xE5, 0x25, 0x28)),
    (0.55, (0xF4, 0x58, 0x2F)),
    (1.00, (0xFF, 0x8A, 0x45)),
]


def gradient() -> Image.Image:
    ys, xs = np.mgrid[0:SS, 0:SS]
    t = (xs + ys) / (2.0 * (SS - 1))  # 좌상 → 우하 대각선
    arr = np.zeros((SS, SS, 3), dtype=np.float32)
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        m = (t >= t0) & (t <= t1)
        f = ((t[m] - t0) / (t1 - t0))[:, None]
        arr[m] = np.array(c0, dtype=np.float32) * (1 - f) + np.array(c1, dtype=np.float32) * f

    # 좌상단 부드러운 하이라이트
    cx, cy, r = 150 * K, 90 * K, 230 * K
    d = np.sqrt((xs - cx) ** 2 + (ys - cy) ** 2) / r
    a = np.clip(0.22 * (1 - d), 0, 1)[..., None]
    arr = arr * (1 - a) + 255.0 * a
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def draw_icon() -> Image.Image:
    img = gradient()
    d = ImageDraw.Draw(img)

    white = (255, 255, 255)

    # 손잡이 M74 132h58l44 176
    pts = [(74 * K, 132 * K), (132 * K, 132 * K), (176 * K, 308 * K)]
    d.line(pts, fill=white, width=int(26 * K), joint="curve")
    for p in pts:  # 둥근 캡
        d.ellipse([p[0] - 13 * K, p[1] - 13 * K, p[0] + 13 * K, p[1] + 13 * K], fill=white)

    # 바구니
    d.polygon(
        [(158 * K, 214 * K), (448 * K, 214 * K), (396 * K, 332 * K), (210 * K, 332 * K)],
        fill=(255, 255, 255),
    )
    # 윗 테두리
    d.line(
        [(148 * K, 196 * K), (448 * K, 196 * K)],
        fill=white,
        width=int(26 * K),
    )
    for x in (148 * K, 448 * K):
        d.ellipse([x - 13 * K, 196 * K - 13 * K, x + 13 * K, 196 * K + 13 * K], fill=white)

    # 바퀴
    for cx in (228 * K, 372 * K):
        d.ellipse([cx - 28 * K, 392 * K - 28 * K, cx + 28 * K, 392 * K + 28 * K], fill=white)

    return img


def main() -> None:
    icon = draw_icon()
    for size in (512, 192, 180):
        out = icon.resize((size, size), Image.LANCZOS)
        path = os.path.join(ROOT, f"icon-{size}.png")
        out.save(path, "PNG", optimize=True)
        print("saved", path, out.size)


if __name__ == "__main__":
    main()
