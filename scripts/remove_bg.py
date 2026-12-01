#!/usr/bin/env python3
"""Remove solid light/white outer background from a generated chibi/portrait image using flood-fill."""
import argparse
from collections import deque
from pathlib import Path
from PIL import Image


def remove_outer_bg(input_path: Path, output_path: Path, tolerance: int = 30) -> None:
    im = Image.open(input_path).convert("RGBA")
    w, h = im.size
    px = im.load()

    # Sample 4 corners as reference background colors
    corners = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
    bg_r = sum(c[0] for c in corners) // 4
    bg_g = sum(c[1] for c in corners) // 4
    bg_b = sum(c[2] for c in corners) // 4

    def is_bg(r: int, g: int, b: int) -> bool:
        return abs(r - bg_r) <= tolerance and abs(g - bg_g) <= tolerance and abs(b - bg_b) <= tolerance

    visited = [[False] * w for _ in range(h)]
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            r, g, b, a = px[x, y]
            if is_bg(r, g, b):
                visited[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            if not visited[y][x]:
                r, g, b, a = px[x, y]
                if is_bg(r, g, b):
                    visited[y][x] = True
                    q.append((x, y))

    while q:
        x, y = q.popleft()
        px[x, y] = (0, 0, 0, 0)
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                r, g, b, a = px[nx, ny]
                if is_bg(r, g, b):
                    visited[ny][nx] = True
                    q.append((nx, ny))

    # Trim transparent margins cleanly with small padding
    bbox = im.getbbox()
    if bbox:
        im = im.crop(bbox)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(output_path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tolerance", type=int, default=30, help="Color tolerance (default 30)")
    args = parser.parse_args()
    remove_outer_bg(args.input, args.output, args.tolerance)
    print(f"[OK] Saved transparent PNG: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
