"""Build the NekoWoof logo set (2026-11-27) from the traced emblem of ChatGPT proposal no. 10.

Wordmark: Cormorant Garamond 600 (SIL OFL), tagline: Jost 500 (SIL OFL), both converted to paths.
Outputs into 01-brand/logo/: logo-primary.svg, logo-horizontal.svg, logo-mobile.svg, logo-white.svg,
logo-horizontal-white.svg, emblem.svg (favicons: build_favicon.py).
"""
import os
import re
import sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "01-brand", "logo", "sources")
CUR = os.path.join(ROOT, "01-brand", "logo")
from trace import soft_masks, upscale_threshold, trace_mask, GOLD, GREEN
from textpath import text_path



WHITE = "#FFFFFF"
TAGLINE = "FINE PET ART & LIFESTYLE"


def emblem_paths():
    rgb = np.asarray(Image.open(os.path.join(SRC, "chatgpt-logo-10.png")).convert("RGB"))
    crop = rgb[90:680, 470:1060]
    gold, green = soft_masks(crop)
    ink = (gold + green) > 0.3
    ys, xs = np.where(ink)
    x0, y0, x1, y1 = xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3
    gold, green = gold[y0:y1, x0:x1], green[y0:y1, x0:x1]
    s = 4
    dg = trace_mask(upscale_threshold(gold, s), s, opttolerance=0.4)
    dn = trace_mask(upscale_threshold(green, s), s, opttolerance=0.4)
    return dg, dn, float(x1 - x0), float(y1 - y0)


def shift(d, dx, dy, k=1.0):
    """Scale by k then translate path data made of absolute M/L/C/Z commands with numeric pairs."""
    nums = iter(re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", d))
    out, i = [], 0
    tokens = re.findall(r"[MLCZQ]|-?\d+\.?\d*(?:e-?\d+)?", d)
    for t in tokens:
        if t.isalpha():
            out.append(t)
            i = 0
        else:
            v = float(t) * k + (dx if i % 2 == 0 else dy)
            out.append(f"{v:.2f}")
            i += 1
    s = ""
    for t in out:
        s += t if t.isalpha() else (" " + t if s and not s[-1].isalpha() else t)
    return s


def g(fill, d, stroke=0.0, dx=0.0, dy=0.0, k=1.0):
    st = f' stroke="{fill}" stroke-width="{stroke / k:.3f}" stroke-linejoin="round"' if stroke else ""
    tr = f' transform="translate({dx:.2f} {dy:.2f}) scale({k:.5f})"' if (dx or dy or k != 1.0) else ""
    return f'<path fill="{fill}"{st}{tr} d="{d}"/>'


def svg(w, h, body, title="NekoWoof — Fine Pet Art & Lifestyle"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" '
            f'role="img" aria-label="{title.replace("&", "&amp;")}"><title>{title.replace("&", "&amp;")}</title>{body}</svg>')


def wordmark(size):
    d, b = text_path("cormorant-garamond-latin-600-normal.woff2", "NekoWoof", size, tracking=0.005)
    return d, b


def tagline(size, tracking=0.32):
    d, b = text_path("jost-latin-500-normal.woff2", TAGLINE, size, tracking=tracking)
    return d, b


def build():
    dg, dn, ew, eh = emblem_paths()

    def emblem_at(x, y, k, mono=None):
        return g(mono or GOLD, dg, dx=x, dy=y, k=k) + g(mono or GREEN, dn, dx=x, dy=y, k=k)

    # --- emblem alone
    open(f"{CUR}/emblem.svg", "w").write(svg(ew, eh, emblem_at(0, 0, 1)))

    # --- primary (stacked), width driven by the wordmark
    def primary(mono=None):
        W = 1100.0
        wsize = 250
        wd, wb = wordmark(wsize)
        ww = wb[2] - wb[0]
        k = W / ww
        wsize *= k
        wd, wb = wordmark(wsize)
        ww, wtop, wbot = wb[2] - wb[0], wb[1], wb[3]
        ek = (W * 0.52) / ew
        e_w, e_h = ew * ek, eh * ek
        gap1 = W * 0.035
        y_word = e_h + gap1 - wtop
        td, tb = tagline(W * 0.032)
        tw = tb[2] - tb[0]
        gap2 = W * 0.05
        y_tag = y_word + wbot + gap2 - tb[1]
        tag_h = tb[3] - tb[1]
        H = y_tag + tb[3] + 4
        body = emblem_at((W - e_w) / 2, 0, ek, mono)
        body += g(mono or GREEN, wd, stroke=wsize * 0.012, dx=-wb[0], dy=y_word)
        tx = (W - tw) / 2
        body += g(mono or GOLD, td, dx=tx - tb[0], dy=y_tag)
        ry = y_tag + tb[1] + tag_h / 2
        rl = W * 0.075
        rg = W * 0.025
        rule = lambda x1, x2: f'<rect x="{x1:.1f}" y="{ry - 1.6:.1f}" width="{x2 - x1:.1f}" height="3.2" fill="{mono or GOLD}"/>'
        body += rule(tx - rg - rl, tx - rg) + rule(tx + tw + rg, tx + tw + rg + rl)
        return svg(W, H, body)

    open(f"{CUR}/logo-primary.svg", "w").write(primary())
    open(f"{CUR}/logo-white.svg", "w").write(primary(WHITE))

    # --- horizontal (header): emblem left, wordmark + tagline right
    def horizontal(mono=None, with_tag=True):
        H = 300.0
        ek = H / eh
        e_w = ew * ek
        gap = H * 0.14
        wd, wb = wordmark(H * 0.62)
        wh = wb[3] - wb[1]
        td, tb = tagline(H * 0.10, tracking=0.24)
        ww, tw = wb[2] - wb[0], tb[2] - tb[0]
        if with_tag:
            block_h = wh + H * 0.08 + (tb[3] - tb[1])
            y0 = (H - block_h) / 2
            y_word = y0 - wb[1]
            y_tag = y0 + wh + H * 0.08 - tb[1]
        else:
            y_word = (H - wh) / 2 - wb[1]
        x_text = e_w + gap
        body = emblem_at(0, 0, ek, mono)
        body += g(mono or GREEN, wd, stroke=H * 0.62 * 0.012, dx=x_text - wb[0], dy=y_word)
        W = x_text + ww
        if with_tag:
            # center the tagline under the wordmark
            body += g(mono or GOLD, td, dx=x_text + (ww - tw) / 2 - tb[0], dy=y_tag)
            W = max(W, x_text + tw)
        return svg(W + 4, H, body)

    open(f"{CUR}/logo-horizontal.svg", "w").write(horizontal())
    open(f"{CUR}/logo-horizontal-white.svg", "w").write(horizontal(WHITE))
    open(f"{CUR}/logo-mobile.svg", "w").write(horizontal(with_tag=False))


if __name__ == "__main__":
    build()
    print("ok")
