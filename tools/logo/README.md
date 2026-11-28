# tools/logo

Rebuilds `01-brand/logo/` from the source images in `01-brand/logo/sources/`.

- [trace.py](trace.py): separates gold and green ink and traces each color to SVG paths (potrace).
- [textpath.py](textpath.py): turns text into SVG paths with the brand fonts (HarfBuzz shaping, kerning).
- [build_favicon.py](build_favicon.py): circle emblem; replaces the hand-drawn oval ring with a perfect circle.
- [build_logos.py](build_logos.py): emblem, wordmark and tagline layouts.

```
pip install potracer fonttools brotli uharfbuzz opencv-python pillow numpy
python3 -I tools/logo/build_favicon.py
python3 -I tools/logo/build_logos.py
```
PNG exports: `rsvg-convert -w 1400 01-brand/logo/logo-horizontal.svg -o ...`.
