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
# 6. DRAWING PRIMITIVES
# ─────────────────────────────────────────────────────────────

def draw_background(c, color=None):
    """Fill the entire page with the background colour."""
    c.setFillColor(color or BG)
    c.rect(0, 0, W, H, fill=1, stroke=0)


# ── Decorative shapes ────────────────────────────────────────

def draw_heart(c, cx, cy, size=10, color=None):
    """Draw a filled heart centred on (cx, cy)."""
    color = color or PINK
    c.setFillColor(color)
    r = size * 0.28
    # two top circles + V-bottom via bezier
    p = c.beginPath()
    # bottom tip
    p.moveTo(cx, cy - size * 0.42)
    # left arc up
    p.curveTo(cx - size * 0.55, cy - size * 0.15,
              cx - size * 0.55, cy + size * 0.30,
              cx,               cy + size * 0.18)
    # right arc down
    p.curveTo(cx + size * 0.55, cy + size * 0.30,
              cx + size * 0.55, cy - size * 0.15,
              cx,               cy - size * 0.42)
    p.close()
    c.drawPath(p, fill=1, stroke=0)


def draw_cross(c, cx, cy, size=10, color=None):
    """Draw a filled medical cross centred on (cx, cy)."""
    color = color or MAUVE_D
    c.setFillColor(color)
    t = size / 3.2
    # horizontal bar
    c.rect(cx - size / 2, cy - t / 2, size, t, fill=1, stroke=0)
    # vertical bar
    c.rect(cx - t / 2, cy - size / 2, t, size, fill=1, stroke=0)


def draw_diamond(c, cx, cy, size=7, color=None):
    """Draw a small filled diamond centred on (cx, cy)."""
    color = color or MAUVE
    c.setFillColor(color)
    p = c.beginPath()
    h = size / 2
    p.moveTo(cx,     cy + h)
    p.lineTo(cx + h, cy)
    p.lineTo(cx,     cy - h)
    p.lineTo(cx - h, cy)
    p.close()
    c.drawPath(p, fill=1, stroke=0)


def draw_circle_dot(c, cx, cy, r=1.5, color=None):
    """Tiny filled circle — used for dot-grid pages."""
    c.setFillColor(color or LIGHT)
    c.circle(cx, cy, r, fill=1, stroke=0)


# ── Checkbox ─────────────────────────────────────────────────

def draw_checkbox(c, x, y, size=8):
    """Draw an empty checkbox square with its bottom-left at (x, y)."""
    c.setFillColor(white)
    c.setStrokeColor(PINK_D)
    c.setLineWidth(0.7)
    c.roundRect(x, y, size, size, 1.5, fill=1, stroke=1)


# ── Section / block headers ───────────────────────────────────

def draw_section_header(c, x, y, w, h, text,
                        bg=None, fg=None,
                        font=None, size=11,
                        icon_fn=None):
    """
    Rounded-rect header band.
    icon_fn(c, cx, cy) — optional callable that draws a small icon
    on the right side.
    """
    bg = bg or PINK
    fg = fg or DARK
    c.setFillColor(bg)
    c.setStrokeColor(color_darken(bg, 0.12))
    c.setLineWidth(0.5)
    c.roundRect(x, y, w, h, 5, fill=1, stroke=1)

    c.setFillColor(fg)
    c.setFont(font or SANS_B, size)
    # vertical centre
    ty = y + (h - size) / 2 + 1
    c.drawString(x + 0.14 * inch, ty, text)

    if icon_fn:
        icon_fn(c, x + w - 0.22 * inch, y + h / 2)


def draw_script_label(c, x, y, text, size=16, color=None):
    """Single decorative word in Pacifico/script font."""
    c.setFillColor(color or DARK)
    c.setFont(SCRIPT, size)
    c.drawString(x, y, text)


def draw_rule(c, x1, y, x2, color=None, width=0.5):
    """Horizontal rule line."""
    c.setStrokeColor(color or LIGHT)
    c.setLineWidth(width)
    c.line(x1, y, x2, y)


def draw_writing_line(c, x, y, w, color=None):
    """Single lined-paper rule for writing."""
    draw_rule(c, x, y, x + w, color=color or LIGHT, width=0.5)


# ── Table drawing ─────────────────────────────────────────────

def draw_table(c, x, top_y, col_widths, row_height,
               headers, n_rows,
               head_bg=None, alt_bg=None,
               border_color=None,
               head_size=7.5, body_size=8,
               head_height=None,
               weekend_rows=None):
    """
    Draw a table with a header row + n_rows empty data rows.

    Returns the y coordinate of the bottom edge of the table.
    """
    head_bg      = head_bg      or HEAD_BG
    alt_bg       = alt_bg       or ROW_ALT
    border_color = border_color or PINK_D
    head_height  = head_height  or (row_height * 0.85)
    weekend_rows = weekend_rows or []

    total_w = sum(col_widths)

    # ── header row ──────────────────────────────────────────
    hy = top_y - head_height
    c.setFillColor(head_bg)
    c.rect(x, hy, total_w, head_height, fill=1, stroke=0)

    # top outer border
    c.setStrokeColor(border_color)
    c.setLineWidth(0.8)
    c.line(x, top_y, x + total_w, top_y)

    cx = x
    for col_i, (hdr, cw) in enumerate(zip(headers, col_widths)):
        c.setFillColor(DARK)
        c.setFont(SANS_B, head_size)
        lines = hdr.split('\n')
        if len(lines) == 1:
            ty = hy + (head_height - head_size) / 2 + 1
            c.drawCentredString(cx + cw / 2, ty, hdr)
        else:
            # two-line header
            ty = hy + head_height * 0.62
            c.drawCentredString(cx + cw / 2, ty, lines[0])
            c.drawCentredString(cx + cw / 2, ty - head_size - 1, lines[1])
        # vertical separator after each column (except last)
        if col_i < len(col_widths) - 1:
            c.setStrokeColor(border_color)
            c.setLineWidth(0.3)
            c.line(cx + cw, top_y, cx + cw, hy)
        cx += cw

    # bottom of header
    c.setStrokeColor(border_color)
    c.setLineWidth(0.8)
    c.line(x, hy, x + total_w, hy)

    # ── data rows ────────────────────────────────────────────
    cur_y = hy
    for ri in range(n_rows):
        row_top = cur_y
        row_bot = cur_y - row_height

        if ri in weekend_rows:
            row_bg = WEEKEND
        elif ri % 2 == 0:
            row_bg = alt_bg
        else:
            row_bg = BG

        c.setFillColor(row_bg)
        c.rect(x, row_bot, total_w, row_height, fill=1, stroke=0)

        # column separators inside row
        cx = x
        for col_i, cw in enumerate(col_widths):
            if col_i < len(col_widths) - 1:
                c.setStrokeColor(LIGHT)
                c.setLineWidth(0.3)
                c.line(cx + cw, row_top, cx + cw, row_bot)
            cx += cw

        # bottom rule
        c.setStrokeColor(border_color)
        c.setLineWidth(0.3)
        c.line(x, row_bot, x + total_w, row_bot)

        cur_y = row_bot

    # outer vertical borders
    c.setStrokeColor(border_color)
    c.setLineWidth(0.8)
    c.line(x,           top_y, x,           cur_y)
    c.line(x + total_w, top_y, x + total_w, cur_y)

    return cur_y   # bottom y of the entire table


# ── Colour utility ────────────────────────────────────────────

def color_darken(hex_color, amount=0.1):
    """Return a slightly darkened version of a HexColor."""
    r = hex_color.red   - amount
    g = hex_color.green - amount
    b = hex_color.blue  - amount
    return HexColor(
        '#%02x%02x%02x' % (
            max(0, int(r * 255)),
            max(0, int(g * 255)),
            max(0, int(b * 255)),
        )
    )


# ─────────────────────────────────────────────────────────────
# QUICK SELF-TEST
# ─────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print('=' * 60)
    print('Pflege Planer — KDP Generator  (primitives test)')
    print('=' * 60)
    setup_fonts()

    # ── render a one-page test PDF ────────────────────────────
    out = 'output/test_primitives.pdf'
    os.makedirs('output', exist_ok=True)
    c = rl_canvas.Canvas(out, pagesize=(W, H))

    draw_background(c)

    lm, rm = margins(1)
    cw = W - lm - rm

    # section header
    draw_section_header(c, lm, H - M_TOP - 0.42*inch, cw, 0.42*inch,
                        'Patientenliste dieser Woche',
                        bg=MAUVE, size=11,
                        icon_fn=lambda c2, cx2, cy2: draw_heart(c2, cx2, cy2, 10, PINK_D))

    # table
    col_w = [1.0*inch, 0.55*inch, 1.35*inch, cw - 2.9*inch]
    hdrs  = ['Patient', 'Zi.', 'Diagnose /\nSchwerpunkt', 'Bes. Hinweise']
    bot = draw_table(c, lm, H - M_TOP - 0.50*inch,
                     col_w, 0.31*inch, hdrs, 8,
                     head_bg=HEAD_BG_M, border_color=MAUVE_D)

    # checkboxes strip
    y = bot - 0.4*inch
    draw_section_header(c, lm, y, cw, 0.36*inch, 'Wichtige Aufgaben', bg=PINK, size=10)
    y -= 0.44*inch
    for i in range(5):
        draw_checkbox(c, lm + 0.05*inch, y - 8)
        draw_writing_line(c, lm + 0.28*inch, y, cw - 0.28*inch)
        y -= 0.26*inch

    # icons row
    y -= 0.2*inch
    draw_heart   (c, lm + 0.3*inch,  y, 12, PINK)
    draw_cross   (c, lm + 0.8*inch,  y, 11, MAUVE_D)
    draw_diamond (c, lm + 1.3*inch,  y,  9, BEIGE)
    draw_circle_dot(c, lm + 1.7*inch, y, 3, PINK_D)

    # script label
    draw_script_label(c, lm, y - 0.55*inch, 'Notizen', size=20, color=DARK)

    # writing lines
    y -= 0.9*inch
    for _ in range(8):
        draw_writing_line(c, lm, y, cw)
        y -= 0.28*inch

    c.showPage()
    c.save()
    print(f'\nTest PDF saved → {out}')
    print('Primitives OK ✓')
