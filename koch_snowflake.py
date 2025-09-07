"""
Koch snowflake visualizer using recursion and matplotlib.
Usage:
    python koch_snowflake.py --level 4 --save koch_l4.png
"""
from __future__ import annotations

import argparse
from pathlib import Path
import math
import matplotlib.pyplot as plt

def koch_curve(p1, p2, level):
    """Return list of points approximating a Koch curve from p1 to p2 at a given recursion level."""
    if level == 0:
        return [p1, p2]
    x1, y1 = p1
    x2, y2 = p2
    dx = (x2 - x1) / 3.0
    dy = (y2 - y1) / 3.0

    pA = (x1, y1)
    pB = (x1 + dx, y1 + dy)
    pD = (x1 + 2*dx, y1 + 2*dy)
    pE = (x2, y2)

    angle = math.radians(60)
    vx, vy = (pD[0] - pB[0], pD[1] - pB[1])
    rx = vx * math.cos(angle) - vy * math.sin(angle)
    ry = vx * math.sin(angle) + vy * math.cos(angle)
    pC = (pB[0] + rx, pB[1] + ry)

    pts = []
    for a, b in [(pA, pB), (pB, pC), (pC, pD), (pD, pE)]:
        seg = koch_curve(a, b, level - 1)
        if pts:
            pts.extend(seg[1:])
        else:
            pts.extend(seg)
    return pts

def koch_snowflake(level: int):
    """Generate x, y arrays for the full snowflake boundary at a given level."""
    size = 1.0
    h = math.sqrt(3) / 2 * size
    p1 = (0.0, 0.0)
    p2 = (size, 0.0)
    p3 = (size / 2, h)

    edges = [koch_curve(p1, p2, level), koch_curve(p2, p3, level), koch_curve(p3, p1, level)]

    xs, ys = [], []
    for edge in edges:
        for x, y in edge[:-1]:
            xs.append(x)
            ys.append(y)
    xs.append(edges[0][0][0])
    ys.append(edges[0][0][1])
    return xs, ys

def main():
    parser = argparse.ArgumentParser(description="Render Koch snowflake")
    parser.add_argument("--level", "-l", type=int, default=3, help="Recursion level (0..8). Default: 3")
    parser.add_argument("--save", type=Path, default=None, help="Optional path to save the image (PNG)")
    args = parser.parse_args()

    if args.level < 0 or args.level > 8:
        parser.error("Please choose 0 <= level <= 8 (higher can be very slow).")

    xs, ys = koch_snowflake(args.level)

    plt.figure(figsize=(6,6))
    plt.plot(xs, ys, linewidth=1)
    plt.axis("equal")
    plt.axis("off")
    plt.title(f"Koch Snowflake (level {args.level})")

    if args.save:
        plt.savefig(args.save, bbox_inches="tight", dpi=200)
        print(f"[SAVED] {args.save}")
    else:
        print("[INFO] Close the window to finish.")
        plt.show()

if __name__ == "__main__":
    main()
