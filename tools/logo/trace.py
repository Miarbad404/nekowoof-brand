"""Trace two-color (gold / green) line art from a raster into SVG path data.

Usage (as a module): masks_from_image(), trace_mask().
"""
import numpy as np
from PIL import Image
import potrace

GOLD = "#B8915F"
GREEN = "#34573F"


def soft_masks(rgb):
    """Return (gold, green) ink maps in [0, 1] from an RGB array on a white background."""
    r, g, b = (rgb[..., i].astype(float) for i in range(3))
    is_gold = r > g + 8
    ink_gold = np.clip((255 - b) / (255 - 80), 0, 1)
    ink_green = np.clip((255 - r) / (255 - 48), 0, 1)
    gold = np.where(is_gold, ink_gold, 0.0)
    green = np.where(~is_gold, ink_green, 0.0)
    # near-white pixels carry no ink
    white = (r > 235) & (g > 235) & (b > 235)
    gold[white] = 0
    green[white] = 0
    return gold, green


def upscale_threshold(soft, scale, thresh=0.5, grow=0):
    img = Image.fromarray((soft * 255).astype(np.uint8))
    img = img.resize((img.width * scale, img.height * scale), Image.BICUBIC)
    if grow:
        from PIL import ImageFilter
        img = img.filter(ImageFilter.MaxFilter(grow))
    return np.asarray(img) >= thresh * 255


def trace_mask(mask, scale, turdsize=40, alphamax=1.0, opttolerance=0.3):
    """Trace a boolean mask; returns SVG path 'd' string in original pixel units (divided by scale)."""
    bm = potrace.Bitmap(~mask)
    plist = bm.trace(turdsize=turdsize, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                     alphamax=alphamax, opticurve=True, opttolerance=opttolerance)
    s = 1.0 / scale
    f = lambda p: f"{p.x * s:.2f} {p.y * s:.2f}"
    parts = []
    for curve in plist:
        parts.append(f"M{f(curve.start_point)}")
        for seg in curve.segments:
            if seg.is_corner:
                parts.append(f"L{f(seg.c)}L{f(seg.end_point)}")
            else:
                parts.append(f"C{f(seg.c1)} {f(seg.c2)} {f(seg.end_point)}")
        parts.append("Z")
    return "".join(parts)
