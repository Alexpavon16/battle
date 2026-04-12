#!/usr/bin/env python3
"""
Pflege Planer — Amazon KDP Low-Content Book Generator
German Nursing Planner (Undated) | 6x9" | 140 pages | Color interior
"""

import os
import sys
import math
import urllib.request
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ─────────────────────────────────────────────────────────────
# 1. PAGE & BOOK CONSTANTS
# ─────────────────────────────────────────────────────────────

W = 6.0 * inch          # Page width  (432 pt)
H = 9.0 * inch          # Page height (648 pt)
TOTAL_PAGES = 140       # Must be even; KDP max

# KDP recommended margins for 6×9, 100–150 pages
M_INNER = 0.625 * inch  # Gutter / spine side
M_OUTER = 0.500 * inch  # Outer edge
M_TOP   = 0.750 * inch
M_BOT   = 0.750 * inch

# ─────────────────────────────────────────────────────────────
# 2. COVER CONSTANTS  (white paper, color interior)
# ─────────────────────────────────────────────────────────────

SPINE_PER_PAGE = 0.002347   # inches per page (KDP white/color)
SPINE_W  = SPINE_PER_PAGE * TOTAL_PAGES   # ≈ 0.3286"
BLEED    = 0.125            # inches bleed on every side

# Full wrap dimensions (inches)
COVER_W_IN = BLEED + 6.0 + SPINE_W + 6.0 + BLEED   # ≈ 12.579"
COVER_H_IN = BLEED + 9.0 + BLEED                    # ≈  9.250"

COVER_W = COVER_W_IN * inch
COVER_H = COVER_H_IN * inch

# ─────────────────────────────────────────────────────────────
# 3. COLOR PALETTE — Nude / Pastel Feminine
# ─────────────────────────────────────────────────────────────

BG        = HexColor('#FAF6F2')  # Warm-white page background
PINK      = HexColor('#EACBCA')  # Dusty rose / powder pink
BEIGE     = HexColor('#F2E6D4')  # Warm beige
MAUVE     = HexColor('#DCC8DE')  # Soft mauve / lilac
GRAY_W    = HexColor('#DEDAD8')  # Warm light gray

PINK_D    = HexColor('#C9A8A8')  # Darker pink  — borders / accents
MAUVE_D   = HexColor('#B8A0BF')  # Darker mauve — borders / accents

DARK      = HexColor('#2D2A28')  # Near-black  — main text
MED       = HexColor('#5C5350')  # Mid gray    — secondary text
LIGHT     = HexColor('#EDE5E2')  # Very light  — rule lines

HEAD_BG   = HexColor('#E3CCCC')  # Table header fill (pink tables)
HEAD_BG_M = HexColor('#DCC8E8')  # Table header fill (mauve tables)
ROW_ALT   = HexColor('#FAF2F0')  # Alternating row tint
WEEKEND   = HexColor('#F5EEFA')  # Weekend row tint (light mauve)

# ─────────────────────────────────────────────────────────────
# 4. FONT SETUP
# ─────────────────────────────────────────────────────────────

FONTS_DIR = os.path.join(os.path.dirname(__file__), 'fonts')

# Logical font names used throughout (resolved after setup_fonts())
SANS   = 'Helvetica'
SANS_B = 'Helvetica-Bold'
SANS_I = 'Helvetica-Oblique'
SCRIPT = 'Helvetica-Bold'   # fallback; replaced by Pacifico if available

_GOOGLE_FONTS = {
    # Montserrat — elegant sans-serif (original author's repo)
    'Montserrat-Regular':
        'https://raw.githubusercontent.com/JulietaUla/Montserrat/master/fonts/ttf/Montserrat-Regular.ttf',
    'Montserrat-Bold':
        'https://raw.githubusercontent.com/JulietaUla/Montserrat/master/fonts/ttf/Montserrat-Bold.ttf',
    'Montserrat-Italic':
        'https://raw.githubusercontent.com/JulietaUla/Montserrat/master/fonts/ttf/Montserrat-Italic.ttf',
    # Pacifico — decorative script for headings (already downloaded)
    'Pacifico-Regular':
        'https://github.com/google/fonts/raw/main/ofl/pacifico/Pacifico-Regular.ttf',
}


def _download_font(name: str, url: str) -> str | None:
    path = os.path.join(FONTS_DIR, f'{name}.ttf')
    if os.path.exists(path):
        return path
    try:
        print(f'  Downloading {name} …', end=' ', flush=True)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = r.read()
        with open(path, 'wb') as f:
            f.write(data)
        print('✓')
        return path
    except Exception as e:
        print(f'✗  ({e})')
        return None


def setup_fonts():
    """Download & register custom fonts; falls back to Helvetica silently."""
    global SANS, SANS_B, SANS_I, SCRIPT
    os.makedirs(FONTS_DIR, exist_ok=True)
    print('Setting up fonts…')

    registered = {}
    for name, url in _GOOGLE_FONTS.items():
        path = _download_font(name, url)
        if path:
            try:
                pdfmetrics.registerFont(TTFont(name, path))
                registered[name] = True
            except Exception as e:
                print(f'  Could not register {name}: {e}')
                registered[name] = False
        else:
            registered[name] = False

    if registered.get('Montserrat-Regular'):
        SANS = 'Montserrat-Regular'
    if registered.get('Montserrat-Bold'):
        SANS_B = 'Montserrat-Bold'
    if registered.get('Montserrat-Italic'):
        SANS_I = 'Montserrat-Italic'
    if registered.get('Pacifico-Regular'):
        SCRIPT = 'Pacifico-Regular'

    print(f'  SANS={SANS}  SANS_B={SANS_B}  SCRIPT={SCRIPT}')


# ─────────────────────────────────────────────────────────────
# 5. MARGIN HELPER
# ─────────────────────────────────────────────────────────────

def margins(page_num: int) -> tuple[float, float]:
    """Return (left_margin, right_margin) respecting gutter side.

    Odd  pages → recto (right side of spread): spine on the LEFT  → left=inner
    Even pages → verso (left  side of spread): spine on the RIGHT → right=inner
    """
    if page_num % 2 == 1:          # recto
        return M_INNER, M_OUTER
    else:                           # verso
        return M_OUTER, M_INNER


# ─────────────────────────────────────────────────────────────
# QUICK SELF-TEST
# ─────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print('=' * 60)
    print('Pflege Planer — KDP Generator  (config test)')
    print('=' * 60)
    print(f'Page size   : {W/inch:.2f}" × {H/inch:.2f}"')
    print(f'Total pages : {TOTAL_PAGES}')
    print(f'Spine width : {SPINE_W:.4f}" ({SPINE_W*25.4:.2f} mm)')
    print(f'Cover size  : {COVER_W_IN:.4f}" × {COVER_H_IN:.4f}"')
    print(f'             ({COVER_W_IN*25.4:.2f} mm × {COVER_H_IN*25.4:.2f} mm)')
    print()
    setup_fonts()
    print()
    print('Margin test:')
    for pn in [1, 2, 3, 4]:
        l, r = margins(pn)
        side = 'recto (right)' if pn % 2 else 'verso  (left)'
        print(f'  Page {pn} {side}  →  left={l/inch:.3f}"  right={r/inch:.3f}"')
    print()
    print('Config OK ✓')
