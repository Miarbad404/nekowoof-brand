"""Build the circular emblem (favicon / social avatar) SVGs from the ChatGPT raster.

Outputs: emblem-circle.svg (full detail) and emblem-circle-small.svg (bolder, no eyes/whiskers, for 16-48 px).
"""
import os
import sys
import numpy as np
import cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "01-brand", "logo", "sources")
CUR = os.path.join(ROOT, "01-brand", "logo")
from trace import soft_masks, upscale_threshold, trace_mask, GOLD, GREEN

CX, CY, R_OUT, STROKE = 625.23, 627.64, 435.52, 36.0  # fitted on the raster
R_MID = R_OUT - STROKE / 2
S = 3


def remove_small(mask, min_area):
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    keep = np.zeros(n, bool)
    keep[1:] = stats[1:, cv2.CC_STAT_AREA] >= min_area
    return keep[lab]


def build(small):
    rgb = np.asarray(Image.open(os.path.join(SRC, "chatgpt-favicon-circle.png")).convert("RGB"))
    gold, green = soft_masks(rgb)
    h, w = gold.shape
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.hypot(xx - CX, yy - CY)
    # The hand-drawn ring is slightly oval: erase it along its fitted ellipse, then clip to the new circle.
    gm8 = (green > 0.5).astype(np.uint8)
    cs, _ = cv2.findContours(gm8, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    (ex, ey), (ea, eb), eang = cv2.fitEllipse(max(cs, key=cv2.contourArea))
    t = np.deg2rad(eang)
    u = ((xx - ex) * np.cos(t) + (yy - ey) * np.sin(t)) / (ea / 2)
    v = (-(xx - ex) * np.sin(t) + (yy - ey) * np.cos(t)) / (eb / 2)
    rho = np.hypot(u, v)                          # 1.0 on the outer edge of the old ring
    ring_band = rho > 1 - (STROKE + 8) / (min(ea, eb) / 2)
    green = np.where(ring_band, 0, green)
    inner = d < R_OUT - STROKE * (1.6 if small else 1.0) + 4
    green = np.where(inner, green, 0)
    gold = np.where(inner, gold, 0)
    if small:
        gm = remove_small(green > 0.5, 6000)      # keeps the cat outline, drops eyes and whiskers
        dm = remove_small(gold > 0.5, 6000)
        green = np.where(gm, green, 0)
        gold = np.where(dm, gold, 0)
    grow = 9 if small else 0                      # MaxFilter size at S x scale: thicker lines
    dg = trace_mask(upscale_threshold(gold, S, grow=grow), S)
    dn = trace_mask(upscale_threshold(green, S, grow=grow), S)
    stroke = STROKE * (1.6 if small else 1.0)
    r_mid = R_OUT - stroke / 2
    m = 6
    x0, y0, size = CX - R_OUT - m, CY - R_OUT - m, 2 * (R_OUT + m)
    clip_r = r_mid - stroke / 2
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {size:.1f} {size:.1f}">'
        f'<title>NekoWoof</title>'
        f'<defs><clipPath id="in"><circle cx="{CX}" cy="{CY}" r="{clip_r:.1f}"/></clipPath></defs>'
        f'<g clip-path="url(#in)"><path fill="{GOLD}" d="{dg}"/><path fill="{GREEN}" d="{dn}"/></g>'
        f'<circle cx="{CX}" cy="{CY}" r="{r_mid:.1f}" fill="none" stroke="{GREEN}" stroke-width="{stroke:.1f}"/>'
        f"</svg>"
    )


if __name__ == "__main__":
    open(os.path.join(CUR, "favicon.svg"), "w").write(build(False))
    open(os.path.join(CUR, "favicon-small.svg"), "w").write(build(True))
