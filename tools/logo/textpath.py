"""Convert a text string to SVG path data with a real font (HarfBuzz shaping, kerning included)."""
import io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = os.path.join(ROOT, "01-brand", "fonts", "files") + os.sep


def load(name):
    font = TTFont(FONTS + name)
    buf = io.BytesIO()
    font.flavor = None
    font.save(buf)
    return font, buf.getvalue()


def text_path(fontfile, text, size, tracking=0.0):
    """Return (d, width, ascent_box) with baseline at y=0, text starting at x=0. tracking in em."""
    font, data = load(fontfile)
    face = hb.Face(data)
    hbfont = hb.Font(face)
    upem = face.upem
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": False})
    gs = font.getGlyphSet()
    order = font.getGlyphOrder()
    scale = size / upem
    pen = SVGPathPen(gs)
    bounds = BoundsPen(gs)
    x = 0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        name = order[info.codepoint]
        t = (scale, 0, 0, -scale, (x + pos.x_offset) * scale, -pos.y_offset * scale)
        gs[name].draw(TransformPen(pen, t))
        gs[name].draw(TransformPen(bounds, t))
        x += pos.x_advance + (tracking * upem if i < n - 1 else 0)
    return pen.getCommands(), bounds.bounds  # bounds: (xmin, ymin, xmax, ymax) in SVG coords
