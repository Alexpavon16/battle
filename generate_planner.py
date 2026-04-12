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
# 7. FRONT-MATTER PAGES
# ─────────────────────────────────────────────────────────────

def page_title(c):
    """
    Page 1 — Portadilla (Title Page)   odd / recto
    Layout: top pink band · decorative icons · big script title ·
            ornamental divider · subtitle · feature box · bottom mauve band
    """
    draw_background(c)
    lm, rm = margins(1)
    cw = W - lm - rm

    # ── top band ─────────────────────────────────────────────
    band_h = 1.55 * inch
    c.setFillColor(PINK)
    c.rect(0, H - band_h, W, band_h, fill=1, stroke=0)

    # scattered icons inside band
    icons_top = [
        (0.55 * inch,  H - 0.65 * inch, 'heart',   11, HexColor('#F0D8D8')),
        (1.55 * inch,  H - 1.05 * inch, 'cross',    9, HexColor('#E8CCCC')),
        (2.70 * inch,  H - 0.55 * inch, 'diamond',  7, HexColor('#F5E0E0')),
        (3.85 * inch,  H - 0.90 * inch, 'cross',    9, HexColor('#E8CCCC')),
        (4.90 * inch,  H - 0.55 * inch, 'heart',   10, HexColor('#F0D8D8')),
        (5.50 * inch,  H - 1.10 * inch, 'diamond',  7, HexColor('#F5E0E0')),
    ]
    for ix, iy, kind, sz, col in icons_top:
        if kind == 'heart':
            draw_heart(c, ix, iy, sz, col)
        elif kind == 'cross':
            draw_cross(c, ix, iy, sz, col)
        else:
            draw_diamond(c, ix, iy, sz, col)

    # ── bottom band ──────────────────────────────────────────
    bot_h = 0.75 * inch
    c.setFillColor(MAUVE)
    c.rect(0, 0, W, bot_h, fill=1, stroke=0)
    # tiny hearts in bottom band
    for bx in [0.6, 1.6, 2.6, 3.6, 4.6, 5.4]:
        draw_heart(c, bx * inch, 0.28 * inch, 8, HexColor('#C8B0CC'))

    # ── main title ───────────────────────────────────────────
    title_y = H * 0.595
    c.setFillColor(DARK)
    c.setFont(SCRIPT, 46)
    c.drawCentredString(W / 2, title_y, 'Pflege Planer')

    # ornamental rule + heart
    rule_y = title_y - 0.32 * inch
    c.setStrokeColor(PINK_D)
    c.setLineWidth(1.2)
    gap = 0.22 * inch
    c.line(lm + 0.4 * inch, rule_y, W / 2 - gap, rule_y)
    c.line(W / 2 + gap,     rule_y, W - rm - 0.4 * inch, rule_y)
    draw_heart(c, W / 2, rule_y, 11, PINK_D)

    # ── subtitle (two lines) ─────────────────────────────────
    sub_y = rule_y - 0.42 * inch
    c.setFillColor(MED)
    c.setFont(SANS, 8.5)
    c.drawCentredString(W / 2, sub_y,
                        'Schichtplaner und Notizbuch für Krankenpflegerinnen und Pfleger')
    c.drawCentredString(W / 2, sub_y - 0.21 * inch,
                        'übersichtliche Planung, Patientenlisten und Notizen für den Pflegealltag')

    # ── feature box ─────────────────────────────────────────
    box_x = lm + 0.25 * inch
    box_y = bot_h + 0.30 * inch
    box_w = cw - 0.50 * inch
    box_h = sub_y - 0.21 * inch - bot_h - 0.60 * inch

    c.setFillColor(BEIGE)
    c.setStrokeColor(PINK_D)
    c.setLineWidth(0.8)
    c.roundRect(box_x, box_y, box_w, box_h, 8, fill=1, stroke=1)

    features = [
        'Ohne Datum – flexibel einsetzbar das ganze Jahr über',
        'Schichten, Patienten und Aufgaben immer im Blick',
        'Praxisnaher Planer für den Pflegeberuf',
    ]
    fy = box_y + box_h - 0.28 * inch
    for feat in features:
        draw_diamond(c, box_x + 0.18 * inch, fy - 0.02 * inch, 5, MAUVE_D)
        c.setFillColor(MED)
        c.setFont(SANS, 8.5)
        c.drawString(box_x + 0.34 * inch, fy, feat)
        fy -= 0.27 * inch


def page_personal_data(c, page_num):
    """
    Page 2 — Persönliche Daten   even / verso
    """
    draw_background(c)
    lm, rm = margins(page_num)
    cw = W - lm - rm

    # header band
    hdr_y = H - M_TOP - 0.42 * inch
    draw_section_header(c, lm, hdr_y, cw, 0.42 * inch,
                        'Persönliche Daten',
                        bg=PINK, size=13,
                        icon_fn=lambda c2, cx2, cy2: draw_heart(c2, cx2, cy2, 11, PINK_D))

    # decorative sub-rule
    ry = hdr_y - 0.18 * inch
    draw_rule(c, lm, ry, lm + cw, color=LIGHT, width=0.4)

    # fields
    fields = [
        ('Name:', 1),
        ('Station / Bereich:', 1),
        ('Krankenhaus / Einrichtung:', 1),
        ('Telefon / E-Mail:', 1),
        ('Notfallkontakte:', 2),      # 2 writing lines
    ]

    fy = ry - 0.35 * inch
    line_gap = 0.27 * inch

    for label, n_lines in fields:
        # label
        c.setFillColor(MAUVE_D)
        c.setFont(SANS_B, 9.5)
        c.drawString(lm, fy, label)
        fy -= 0.22 * inch

        # writing line(s)
        for _ in range(n_lines):
            draw_writing_line(c, lm, fy, cw, color=PINK_D)
            fy -= line_gap
        fy -= 0.12 * inch   # spacing between fields

    # decorative bottom strip
    c.setFillColor(BEIGE)
    c.rect(0, 0, W, M_BOT * 0.8, fill=1, stroke=0)
    for bx in range(6):
        draw_diamond(c, lm + bx * 0.9 * inch + 0.1 * inch,
                     M_BOT * 0.3, 5, PINK_D)


def page_instructions(c, page_num):
    """
    Page 3 — Wie du diesen Planer nutzen kannst   odd / recto
    """
    draw_background(c)
    lm, rm = margins(page_num)
    cw = W - lm - rm

    # header
    hdr_y = H - M_TOP - 0.42 * inch
    draw_section_header(c, lm, hdr_y, cw, 0.42 * inch,
                        'Wie du diesen Planer nutzen kannst',
                        bg=MAUVE, size=12,
                        icon_fn=lambda c2, cx2, cy2: draw_cross(c2, cx2, cy2, 10, MAUVE_D))

    y = hdr_y - 0.40 * inch

    # intro paragraph
    intro = [
        'Dieser Planer ist dein täglicher Begleiter im Pflegealltag –',
        'praktisch, übersichtlich und ganz nach deinem Tempo.',
        'Da er ohne feste Datumsangaben auskommt, kannst du ihn',
        'jederzeit beginnen und flexibel das ganze Jahr über nutzen.',
    ]
    c.setFillColor(DARK)
    c.setFont(SANS, 9)
    for line in intro:
        c.drawString(lm, y, line)
        y -= 0.215 * inch
    y -= 0.15 * inch

    # sub-title
    c.setFillColor(MAUVE_D)
    c.setFont(SANS_B, 10)
    c.drawString(lm, y, 'So nutzt du deinen Planer:')
    y -= 0.32 * inch

    # tip list
    tips = [
        ('Wochenübersicht:',
         ['Trage Schichten für die aktuelle Woche ein: Früh-,',
          'Spät- und Nachtdienste sowie die geplanten Stunden.']),
        ('Patientenliste:',
         ['Halte die wichtigsten Infos zu deinen Patienten fest –',
          'Zimmernummer, Diagnose und besondere Hinweise.']),
        ('Aufgaben:',
         ['Nutze die Checkbox-Listen für Aufgaben, die du im',
          'Laufe der Woche erledigen möchtest.']),
        ('Notizen:',
         ['Platz für Anmerkungen, Beobachtungen oder Ideen –',
          'ganz nach deinen Bedürfnissen.']),
        ('Fortbildungen:',
         ['Am Ende findest du Seiten für Fortbildungen,',
          'Telefonnummern und freie Notizseiten.']),
    ]

    for bold, lines in tips:
        # bullet diamond
        draw_diamond(c, lm + 0.05 * inch, y - 0.01 * inch, 5, PINK_D)
        # bold keyword
        c.setFillColor(PINK_D)
        c.setFont(SANS_B, 9)
        kw_w = c.stringWidth(bold + '  ', SANS_B, 9)
        c.drawString(lm + 0.20 * inch, y, bold)
        # rest of first line
        c.setFillColor(DARK)
        c.setFont(SANS, 9)
        c.drawString(lm + 0.20 * inch + kw_w, y, lines[0])
        y -= 0.215 * inch
        # continuation lines indented
        for cont in lines[1:]:
            c.drawString(lm + 0.20 * inch + kw_w, y, cont)
            y -= 0.215 * inch
        y -= 0.08 * inch

    y -= 0.10 * inch
    # closing note in italic style
    c.setFillColor(MED)
    c.setFont(SANS_I, 8.5)
    c.drawString(lm, y, 'Viel Erfolg und Freude bei deiner täglichen Pflegearbeit!  ♡')

    # bottom decoration
    c.setFillColor(BEIGE)
    c.rect(0, 0, W, M_BOT * 0.8, fill=1, stroke=0)
    for bx in range(6):
        draw_heart(c, lm + bx * 0.9 * inch + 0.1 * inch,
                   M_BOT * 0.28, 8, PINK)


# ─────────────────────────────────────────────────────────────
# 8. WEEKLY MODULE  (2-page spread)
# ─────────────────────────────────────────────────────────────

_DAYS = ['Montag', 'Dienstag', 'Mittwoch', 'Donnerstag',
         'Freitag', 'Samstag', 'Sonntag']


def page_weekly_left(c, page_num):
    """
    Verso / even page — Schichtplan (shift planning).

    Columns: Tag | Frühdienst | Spätdienst | Nachtdienst | Stunden | Bemerkungen
    Rows:    Montag … Sonntag  (Sat+Sun tinted WEEKEND)
    Bottom:  Stunden-Gesamt & Wochenziel fields
    """
    draw_background(c)
    lm, rm = margins(page_num)
    cw = W - lm - rm

    # ── decorative "Woche:" header ────────────────────────────
    hdr_h = 0.44 * inch
    hdr_y = H - M_TOP - hdr_h

    c.setFillColor(PINK)
    c.roundRect(lm, hdr_y, cw, hdr_h, 5, fill=1, stroke=0)

    # cross icons inside band
    draw_cross(c, lm + 0.18 * inch,  hdr_y + hdr_h / 2, 10, HexColor('#F0D8D8'))
    draw_cross(c, lm + cw - 0.30 * inch, hdr_y + hdr_h / 2, 10, HexColor('#F0D8D8'))

    # "Woche:" in Pacifico
    c.setFillColor(DARK)
    c.setFont(SCRIPT, 17)
    woche_w = c.stringWidth('Woche: ', SCRIPT, 17)
    c.drawString(lm + 0.38 * inch, hdr_y + 0.11 * inch, 'Woche:')

    # underline for filling in
    c.setStrokeColor(HexColor('#D4A8A8'))
    c.setLineWidth(1.0)
    line_x0 = lm + 0.38 * inch + woche_w
    c.line(line_x0, hdr_y + 0.13 * inch,
           lm + cw - 0.42 * inch, hdr_y + 0.13 * inch)

    # ── section label ─────────────────────────────────────────
    lbl_y = hdr_y - 0.21 * inch
    c.setFillColor(MAUVE_D)
    c.setFont(SANS_B, 8)
    c.drawString(lm, lbl_y, 'SCHICHTPLAN')
    lbl_w = c.stringWidth('SCHICHTPLAN', SANS_B, 8)
    draw_rule(c, lm + lbl_w + 4, lbl_y + 3,
              lm + cw, color=MAUVE_D, width=0.4)

    # ── shift table ───────────────────────────────────────────
    # col widths must sum to cw exactly
    fixed = 0.68 + 0.74 + 0.74 + 0.82 + 0.52   # inches
    rem   = cw / inch - fixed                    # remainder → Bemerkungen
    col_w = [x * inch for x in
             [0.68, 0.74, 0.74, 0.82, 0.52, rem]]

    headers = ['Tag',
               'Früh-\ndienst',
               'Spät-\ndienst',
               'Nacht-\ndienst',
               'Std.',
               'Bemerkungen']

    table_top = lbl_y - 0.10 * inch
    row_h     = 0.445 * inch

    # draw header manually (need day labels in first column)
    hh = row_h * 0.75
    hy = table_top - hh
    c.setFillColor(HEAD_BG)
    c.rect(lm, hy, sum(col_w), hh, fill=1, stroke=0)

    # header text
    cx = lm
    for ci, (hdr, cw_) in enumerate(zip(headers, col_w)):
        c.setFillColor(DARK)
        c.setFont(SANS_B, 7)
        parts = hdr.split('\n')
        if len(parts) == 2:
            c.drawCentredString(cx + cw_ / 2, hy + hh * 0.60, parts[0])
            c.drawCentredString(cx + cw_ / 2, hy + hh * 0.15, parts[1])
        else:
            c.drawCentredString(cx + cw_ / 2, hy + (hh - 7) / 2, hdr)
        if ci < len(col_w) - 1:
            c.setStrokeColor(PINK_D)
            c.setLineWidth(0.3)
            c.line(cx + cw_, table_top, cx + cw_, hy)
        cx += cw_

    # outer top + header bottom borders
    c.setStrokeColor(PINK_D)
    c.setLineWidth(0.8)
    c.line(lm, table_top, lm + sum(col_w), table_top)
    c.setLineWidth(0.8)
    c.line(lm, hy, lm + sum(col_w), hy)

    # ── day rows ─────────────────────────────────────────────
    cur_y = hy
    for ri, day in enumerate(_DAYS):
        row_top = cur_y
        row_bot = cur_y - row_h
        is_weekend = ri >= 5

        c.setFillColor(WEEKEND if is_weekend else (ROW_ALT if ri % 2 == 0 else BG))
        c.rect(lm, row_bot, sum(col_w), row_h, fill=1, stroke=0)

        # day name in first column
        c.setFillColor(MAUVE_D if is_weekend else DARK)
        c.setFont(SANS_B if is_weekend else SANS, 8)
        c.drawString(lm + 3, row_bot + (row_h - 8) / 2, day)

        # vertical separators
        cx = lm
        for ci, cw_ in enumerate(col_w):
            if ci > 0:
                c.setStrokeColor(LIGHT)
                c.setLineWidth(0.3)
                c.line(cx, row_top, cx, row_bot)
            cx += cw_

        # horizontal bottom rule
        c.setStrokeColor(PINK_D)
        c.setLineWidth(0.3 if not is_weekend else 0.5)
        c.line(lm, row_bot, lm + sum(col_w), row_bot)

        cur_y = row_bot

    # outer side borders
    c.setStrokeColor(PINK_D)
    c.setLineWidth(0.8)
    c.line(lm,              table_top, lm,              cur_y)
    c.line(lm + sum(col_w), table_top, lm + sum(col_w), cur_y)

    # ── summary strip ─────────────────────────────────────────
    sy = cur_y - 0.18 * inch
    c.setFillColor(MAUVE_D)
    c.setFont(SANS_B, 8)
    c.drawString(lm, sy, 'Stunden-Gesamt:')
    sw = c.stringWidth('Stunden-Gesamt:', SANS_B, 8)
    # small box
    bx = lm + sw + 4
    c.setFillColor(white)
    c.setStrokeColor(PINK_D)
    c.setLineWidth(0.5)
    c.roundRect(bx, sy - 2, 0.65 * inch, 0.20 * inch, 2, fill=1, stroke=1)

    c.drawString(lm + 2.1 * inch, sy, 'Wochenziel:')
    ww = c.stringWidth('Wochenziel:', SANS_B, 8)
    c.roundRect(lm + 2.1 * inch + ww + 4, sy - 2,
                0.65 * inch, 0.20 * inch, 2, fill=1, stroke=1)


def page_weekly_right(c, page_num):
    """
    Recto / odd page — Patientenliste + Wichtige Aufgaben + Notizen.
    """
    draw_background(c)
    lm, rm = margins(page_num)
    cw = W - lm - rm

    cur_y = H - M_TOP

    # ════════════════════════════════════════════════════════
    # BLOCK 1 — Patientenliste
    # ════════════════════════════════════════════════════════
    hdr_h = 0.36 * inch
    draw_section_header(c, lm, cur_y - hdr_h, cw, hdr_h,
                        'Patientenliste dieser Woche',
                        bg=MAUVE, size=10.5,
                        icon_fn=lambda c2, cx2, cy2: draw_heart(c2, cx2, cy2, 10, MAUVE_D))
    cur_y -= hdr_h + 0.04 * inch

    # patient table
    pat_col_w = [
        1.00 * inch,   # Patient
        0.52 * inch,   # Zi.
        1.38 * inch,   # Diagnose / Schwerpunkt
        cw - (1.00 + 0.52 + 1.38) * inch,   # Bes. Hinweise
    ]
    pat_hdrs = ['Patient', 'Zi.', 'Diagnose /\nSchwerpunkt', 'Bes. Hinweise']

    cur_y = draw_table(c, lm, cur_y,
                       pat_col_w, 0.30 * inch,
                       pat_hdrs, 8,
                       head_bg=HEAD_BG_M,
                       border_color=MAUVE_D,
                       head_size=7.5, body_size=8,
                       head_height=0.37 * inch)

    cur_y -= 0.14 * inch

    # ════════════════════════════════════════════════════════
    # BLOCK 2 — Wichtige Aufgaben
    # ════════════════════════════════════════════════════════
    hdr_h = 0.34 * inch
    draw_section_header(c, lm, cur_y - hdr_h, cw, hdr_h,
                        'Wichtige Aufgaben',
                        bg=PINK, size=10.5,
                        icon_fn=lambda c2, cx2, cy2: draw_diamond(c2, cx2, cy2, 7, PINK_D))
    cur_y -= hdr_h + 0.10 * inch

    # 7 checkboxes with writing lines
    cb_size = 8
    for _ in range(7):
        draw_checkbox(c, lm + 0.04 * inch, cur_y - cb_size)
        draw_writing_line(c, lm + 0.26 * inch, cur_y - cb_size / 2,
                          cw - 0.26 * inch)
        cur_y -= 0.245 * inch

    cur_y -= 0.10 * inch

    # ════════════════════════════════════════════════════════
    # BLOCK 3 — Notizen
    # ════════════════════════════════════════════════════════
    hdr_h = 0.34 * inch
    # beige box header with script font
    c.setFillColor(BEIGE)
    c.setStrokeColor(PINK_D)
    c.setLineWidth(0.6)
    c.roundRect(lm, cur_y - hdr_h, cw, hdr_h, 5, fill=1, stroke=1)
    c.setFillColor(DARK)
    c.setFont(SCRIPT, 15)
    c.drawString(lm + 0.14 * inch, cur_y - hdr_h + 0.07 * inch, 'Notizen')

    cur_y -= hdr_h + 0.14 * inch

    # writing lines until bottom margin
    line_sp = 0.265 * inch
    while cur_y - line_sp > M_BOT + 0.05 * inch:
        draw_writing_line(c, lm, cur_y, cw)
        cur_y -= line_sp


# ─────────────────────────────────────────────────────────────
# 9. BACK-MATTER PAGES
# ─────────────────────────────────────────────────────────────

def page_training(c, page_num):
    """
    Fortbildungen & Kurse  — table:
    Datum | Thema | Ort | Std./Punkte | Anmerkungen
    Fills all available rows down to the bottom margin.
    """
    draw_background(c)
    lm, rm = margins(page_num)
    cw = W - lm - rm

    # header
    hdr_h = 0.42 * inch
    hdr_y = H - M_TOP - hdr_h
    draw_section_header(c, lm, hdr_y, cw, hdr_h,
                        'Fortbildungen & Kurse',
                        bg=MAUVE, size=12,
                        icon_fn=lambda c2, cx2, cy2:
                            draw_cross(c2, cx2, cy2, 10, MAUVE_D))

    # decorative sub-rule
    ry = hdr_y - 0.14 * inch
    draw_rule(c, lm, ry, lm + cw, color=LIGHT, width=0.4)

    # column widths (must sum to cw)
    fixed = 0.74 + 1.22 + 0.82 + 0.70   # Datum + Thema + Ort + Std./Punkte
    rem   = cw / inch - fixed            # Anmerkungen gets the rest
    col_w = [x * inch for x in [0.74, 1.22, 0.82, 0.70, rem]]
    hdrs  = ['Datum', 'Thema', 'Ort', 'Std. /\nPunkte', 'Anmerkungen']

    table_top = ry - 0.06 * inch
    row_h     = 0.395 * inch

    # how many data rows fit?
    avail     = table_top - 0.37 * inch - M_BOT   # 0.37" = approx head height
    n_rows    = max(1, int(avail / row_h))

    draw_table(c, lm, table_top,
               col_w, row_h, hdrs, n_rows,
               head_bg=HEAD_BG_M, border_color=MAUVE_D,
               head_size=7.5, body_size=8,
               head_height=0.37 * inch)

    # bottom decoration strip
    c.setFillColor(BEIGE)
    c.rect(0, 0, W, M_BOT * 0.7, fill=1, stroke=0)
    for bx in range(6):
        draw_diamond(c, lm + bx * 0.9 * inch + 0.1 * inch,
                     M_BOT * 0.24, 5, MAUVE_D)


def page_phone(c, page_num):
    """
    Wichtige Telefonnummern
    Two-column layout: left label | Name field · Tel. field
    Fixed contacts: Station, Arzt, Notdienst, Apotheke, Verwaltung,
                    + 6 blank "Sonstige" rows.
    """
    draw_background(c)
    lm, rm = margins(page_num)
    cw = W - lm - rm

    # header
    hdr_h = 0.42 * inch
    hdr_y = H - M_TOP - hdr_h
    draw_section_header(c, lm, hdr_y, cw, hdr_h,
                        'Wichtige Telefonnummern',
                        bg=PINK, size=12,
                        icon_fn=lambda c2, cx2, cy2:
                            draw_heart(c2, cx2, cy2, 10, PINK_D))

    ry = hdr_y - 0.14 * inch
    draw_rule(c, lm, ry, lm + cw, color=LIGHT, width=0.4)

    contacts = [
        'Station', 'Arzt', 'Notdienst',
        'Apotheke', 'Verwaltung',
        'Sonstige', 'Sonstige', 'Sonstige',
        'Sonstige', 'Sonstige', 'Sonstige',
    ]

    entry_h   = 0.62 * inch   # height per contact block
    name_frac = 0.54           # fraction of cw for name sub-field

    cur_y = ry - 0.18 * inch

    for label in contacts:
        if cur_y - entry_h < M_BOT + 0.1 * inch:
            break

        # category label pill
        pill_w = c.stringWidth(label, SANS_B, 8.5) + 12
        c.setFillColor(PINK if label != 'Sonstige' else BEIGE)
        c.setStrokeColor(PINK_D)
        c.setLineWidth(0.4)
        c.roundRect(lm, cur_y - 0.20 * inch, pill_w, 0.20 * inch,
                    3, fill=1, stroke=1)
        c.setFillColor(DARK)
        c.setFont(SANS_B, 8.5)
        c.drawString(lm + 6, cur_y - 0.16 * inch, label)

        line_y = cur_y - 0.42 * inch

        # Name sub-field
        c.setFillColor(MED)
        c.setFont(SANS, 7.5)
        c.drawString(lm, line_y, 'Name:')
        nw = c.stringWidth('Name:', SANS, 7.5)
        draw_writing_line(c, lm + nw + 4, line_y,
                          cw * name_frac - nw - 8,
                          color=PINK_D)

        # Tel. sub-field (right half)
        tel_x = lm + cw * name_frac + 0.08 * inch
        c.drawString(tel_x, line_y, 'Tel.:')
        tw = c.stringWidth('Tel.:', SANS, 7.5)
        draw_writing_line(c, tel_x + tw + 4, line_y,
                          lm + cw - tel_x - tw - 4,
                          color=PINK_D)

        cur_y -= entry_h

    # bottom decoration
    c.setFillColor(BEIGE)
    c.rect(0, 0, W, M_BOT * 0.7, fill=1, stroke=0)
    for bx in range(6):
        draw_heart(c, lm + bx * 0.9 * inch + 0.1 * inch,
                   M_BOT * 0.24, 8, PINK)


def page_notes(c, page_num, style='lines'):
    """
    Notizen page — lined (style='lines') or dot-grid (style='dots').
    Script 'Notizen' heading + decorative rule, then ruled area.
    """
    draw_background(c)
    lm, rm = margins(page_num)
    cw = W - lm - rm

    # script heading
    c.setFillColor(DARK)
    c.setFont(SCRIPT, 22)
    hdr_y = H - M_TOP - 0.05 * inch
    c.drawString(lm, hdr_y, 'Notizen')

    # ornamental rule
    rule_y = hdr_y - 0.17 * inch
    c.setStrokeColor(PINK_D)
    c.setLineWidth(1.0)
    nw = c.stringWidth('Notizen', SCRIPT, 22)
    gap = 0.16 * inch
    c.line(lm + nw + gap, rule_y + 5, lm + cw, rule_y + 5)
    draw_rule(c, lm, rule_y, lm + cw, color=LIGHT, width=0.4)

    # small decorative diamonds on rule
    for dx in range(5):
        draw_diamond(c, lm + dx * 1.0 * inch + 0.15 * inch,
                     rule_y - 0.02 * inch, 4, MAUVE)

    start_y = rule_y - 0.28 * inch

    if style == 'lines':
        sp = 0.28 * inch
        y  = start_y
        while y > M_BOT + 0.05 * inch:
            draw_writing_line(c, lm, y, cw)
            y -= sp

    else:   # dot grid
        sp_x = 0.235 * inch
        sp_y = 0.280 * inch
        y = start_y
        while y > M_BOT + 0.05 * inch:
            x = lm
            while x <= lm + cw + 0.01 * inch:
                draw_circle_dot(c, x, y, r=1.2, color=LIGHT)
                x += sp_x
            y -= sp_y


# ─────────────────────────────────────────────────────────────
# 10. INTERIOR PDF ASSEMBLY
# ─────────────────────────────────────────────────────────────
#
# Final page map (140 pages total):
#
#  pg  1        — Title page                     (recto / odd)
#  pg  2        — Persönliche Daten              (verso / even)
#  pg  3        — Instructions                   (recto / odd)
#  pg  4–123    — 60 weekly spreads × 2 pages
#                  even pg = Schichtplan (left)
#                  odd  pg = Patienten+Aufgaben+Notizen (right)
#  pg 124–129   — Fortbildungen & Kurse (6 pages)
#  pg 130–131   — Wichtige Telefonnummern (2 pages)
#  pg 132–140   — Notizen (9 pages, alternating lines/dots)
#
#  Total: 3 + 120 + 6 + 2 + 9 = 140  ✓
# ─────────────────────────────────────────────────────────────

_WEEKLY_SPREADS = 60      # 60 × 2 = 120 pages
_TRAINING_PAGES = 6
_PHONE_PAGES    = 2
_NOTES_PAGES    = 9       # 132–140


def generate_interior(output_path: str = 'output/pflege_planer_interior.pdf') -> str:
    """
    Render all 140 interior pages and save to *output_path*.
    Returns the path.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    print(f'\nGenerating interior PDF → {output_path}')

    c = rl_canvas.Canvas(output_path, pagesize=(W, H))
    c.setTitle('Pflege Planer – Interior')
    c.setAuthor('KDP Nursing Planner')
    c.setSubject('Undated German Nursing Planner | 6×9 | 140 pages')

    pg = 1   # running page counter

    # ── FRONT MATTER (pages 1–3) ──────────────────────────────
    print(f'  pg {pg:3d}        Title page')
    page_title(c);           c.showPage(); pg += 1

    print(f'  pg {pg:3d}        Persönliche Daten')
    page_personal_data(c, pg); c.showPage(); pg += 1

    print(f'  pg {pg:3d}        Instructions')
    page_instructions(c, pg);  c.showPage(); pg += 1

    # ── WEEKLY SPREADS (pages 4–123) ─────────────────────────
    first_weekly = pg
    last_weekly  = pg + _WEEKLY_SPREADS * 2 - 1
    print(f'  pg {first_weekly:3d}–{last_weekly:3d}    '
          f'Weekly spreads (×{_WEEKLY_SPREADS})')

    for week in range(1, _WEEKLY_SPREADS + 1):
        # pg is even → verso → left page (Schichtplan)
        page_weekly_left(c, pg);  c.showPage(); pg += 1
        # pg is now odd → recto → right page
        page_weekly_right(c, pg); c.showPage(); pg += 1

        if week % 15 == 0:
            print(f'    … week {week}/{_WEEKLY_SPREADS} done (pg {pg - 1})')

    # ── FORTBILDUNGEN (pages 124–129) ─────────────────────────
    print(f'  pg {pg:3d}–{pg + _TRAINING_PAGES - 1:3d}    Fortbildungen & Kurse')
    for _ in range(_TRAINING_PAGES):
        page_training(c, pg); c.showPage(); pg += 1

    # ── TELEFONNUMMERN (pages 130–131) ────────────────────────
    print(f'  pg {pg:3d}–{pg + _PHONE_PAGES - 1:3d}    Wichtige Telefonnummern')
    for _ in range(_PHONE_PAGES):
        page_phone(c, pg); c.showPage(); pg += 1

    # ── NOTIZEN (pages 132–140) ───────────────────────────────
    print(f'  pg {pg:3d}–{pg + _NOTES_PAGES - 1:3d}    Notizen')
    for i in range(_NOTES_PAGES):
        style = 'dots' if i % 2 == 0 else 'lines'
        page_notes(c, pg, style); c.showPage(); pg += 1

    # sanity check
    rendered = pg - 1
    assert rendered == TOTAL_PAGES, \
        f'Page count mismatch: rendered {rendered}, expected {TOTAL_PAGES}'

    c.save()
    size_mb = os.path.getsize(output_path) / 1_048_576
    print(f'  ✓  Saved  ({rendered} pages, {size_mb:.1f} MB)')
    return output_path


# ─────────────────────────────────────────────────────────────
# 11. COVER  (full-wrap: back + spine + front)
# ─────────────────────────────────────────────────────────────
#
# Coordinate system (ReportLab, origin = bottom-left of PDF):
#
#  |← 0.125 bleed →|←── back 6" ──→|← spine →|←── front 6" ──→|← 0.125 bleed →|
#  x=0             bx              sx          fx               fx+6"
#
# All y values: 0 = bottom of PDF,  COVER_H = top of PDF
# Trim area y:  BLEED … BLEED+9"
# ─────────────────────────────────────────────────────────────

def _cover_zones():
    """Return (bx, sx, fx, spine_w, bl) all in points."""
    bl      = BLEED * inch
    spine_w = SPINE_W * inch
    bx      = bl                        # back content left edge (after bleed)
    sx      = bl + 6 * inch             # spine left edge
    fx      = sx + spine_w              # front content left edge
    return bx, sx, fx, spine_w, bl


# ── shared band helper ────────────────────────────────────────

def _band(c, x, y, w, h, color):
    c.setFillColor(color)
    c.rect(x, y, w, h, fill=1, stroke=0)


# ── medical icon cluster (purely decorative, vector) ─────────

def _icon_cluster(c, cx, cy, spread=0.55 * inch):
    """Draw a decorative cluster of 5 icons around (cx, cy)."""
    configs = [
        (-spread,       0,           'heart',   14, PINK),
        (-spread * 0.3, spread * 0.7,'cross',   11, HexColor('#C0A8C4')),
        (0,             0,           'heart',   18, PINK_D),
        ( spread * 0.3, spread * 0.7,'diamond', 10, MAUVE),
        ( spread,       0,           'cross',   11, HexColor('#C0A8C4')),
    ]
    for dx, dy, kind, sz, col in configs:
        ix, iy = cx + dx, cy + dy
        if kind == 'heart':
            draw_heart(c, ix, iy, sz, col)
        elif kind == 'cross':
            draw_cross(c, ix, iy, sz, col)
        else:
            draw_diamond(c, ix, iy, sz, col)


# ── FRONT COVER ───────────────────────────────────────────────

def _draw_front(c, fx, bl, spine_w):
    fw = 6 * inch          # trim width of front
    fh = 9 * inch          # trim height
    safe = 0.30 * inch     # safe-zone margin from trim

    # warm-cream base
    _band(c, fx, 0, fw + bl, COVER_H, HexColor('#FAF3EC'))

    # top band (PINK)
    top_band_h = 1.65 * inch
    _band(c, fx, bl + fh - top_band_h, fw + bl, top_band_h, PINK)
    # scattered small icons in top band
    for ix, iy, kind, sz, col in [
        (fx + 0.4*inch,  bl + fh - 0.75*inch, 'heart',   11, HexColor('#F5E0DC')),
        (fx + 1.3*inch,  bl + fh - 1.20*inch, 'cross',    9, HexColor('#EDD0CC')),
        (fx + 2.6*inch,  bl + fh - 0.55*inch, 'diamond',  8, HexColor('#F5E0DC')),
        (fx + 3.8*inch,  bl + fh - 1.10*inch, 'cross',    9, HexColor('#EDD0CC')),
        (fx + 4.9*inch,  bl + fh - 0.65*inch, 'heart',   10, HexColor('#F5E0DC')),
        (fx + 5.6*inch,  bl + fh - 1.30*inch, 'diamond',  7, HexColor('#EDD0CC')),
    ]:
        if kind == 'heart':   draw_heart  (c, ix, iy, sz, col)
        elif kind == 'cross': draw_cross  (c, ix, iy, sz, col)
        else:                 draw_diamond(c, ix, iy, sz, col)

    # bottom band (MAUVE)
    bot_band_h = 0.85 * inch
    _band(c, fx, bl, fw + bl, bot_band_h, MAUVE)
    for bx2 in range(7):
        draw_heart(c, fx + bx2 * 0.82 * inch + 0.25 * inch,
                   bl + 0.30 * inch, 8, HexColor('#C0A8C8'))

    # ── central frame ─────────────────────────────────────────
    frame_x = fx + safe + 0.10 * inch
    frame_y = bl + bot_band_h + 0.18 * inch
    frame_w = fw - 2 * (safe + 0.10 * inch)
    frame_h = fh - top_band_h - bot_band_h - 0.36 * inch
    frame_cx = frame_x + frame_w / 2

    # outer rounded rect
    c.setFillColor(HexColor('#FEFAF7'))
    c.setStrokeColor(PINK_D)
    c.setLineWidth(1.4)
    c.roundRect(frame_x, frame_y, frame_w, frame_h, 10, fill=1, stroke=1)
    # inner double-border
    inset = 6
    c.setStrokeColor(HexColor('#ECD8D4'))
    c.setLineWidth(0.6)
    c.roundRect(frame_x + inset, frame_y + inset,
                frame_w - 2 * inset, frame_h - 2 * inset, 7, fill=0, stroke=1)

    # corner diamonds
    for cx2, cy2 in [
        (frame_x + 0.12 * inch,  frame_y + frame_h - 0.22 * inch),
        (frame_x + frame_w - 0.22 * inch, frame_y + frame_h - 0.22 * inch),
        (frame_x + 0.12 * inch,  frame_y + 0.12 * inch),
        (frame_x + frame_w - 0.22 * inch, frame_y + 0.12 * inch),
    ]:
        draw_diamond(c, cx2, cy2, 10, PINK)

    # icon cluster (upper part of frame)
    _icon_cluster(c, frame_cx, frame_y + frame_h * 0.72)

    # title "Pflege Planer" — two lines in Pacifico
    title_y = frame_y + frame_h * 0.50
    c.setFillColor(DARK)
    c.setFont(SCRIPT, 40)
    c.drawCentredString(frame_cx, title_y + 0.28 * inch, 'Pflege')
    c.drawCentredString(frame_cx, title_y - 0.22 * inch, 'Planer')

    # ornamental rule + heart
    ry = title_y - 0.42 * inch
    gap = 0.20 * inch
    c.setStrokeColor(PINK_D)
    c.setLineWidth(1.0)
    c.line(frame_x + 0.40 * inch, ry, frame_cx - gap, ry)
    c.line(frame_cx + gap,        ry, frame_x + frame_w - 0.40 * inch, ry)
    draw_heart(c, frame_cx, ry, 10, PINK_D)

    # subtitle
    sub_y = ry - 0.34 * inch
    c.setFillColor(MED)
    c.setFont(SANS, 8)
    c.drawCentredString(frame_cx, sub_y,
                        'Schichtplaner und Notizbuch für')
    c.drawCentredString(frame_cx, sub_y - 0.19 * inch,
                        'Krankenpflegerinnen und Pfleger')

    # "ohne Datum" tag
    tag_y = sub_y - 0.50 * inch
    tag_text = 'Ohne Datum · flexibel einsetzbar'
    tw = c.stringWidth(tag_text, SANS_I, 7.5) + 14
    c.setFillColor(BEIGE)
    c.setStrokeColor(PINK_D)
    c.setLineWidth(0.5)
    c.roundRect(frame_cx - tw / 2, tag_y - 3, tw, 0.22 * inch, 4, fill=1, stroke=1)
    c.setFillColor(MAUVE_D)
    c.setFont(SANS_I, 7.5)
    c.drawCentredString(frame_cx, tag_y + 1, tag_text)


# ── SPINE ─────────────────────────────────────────────────────

def _draw_spine(c, sx, bl, spine_w):
    # solid pink background
    _band(c, sx, 0, spine_w, COVER_H, PINK)

    # thin mauve edge lines
    c.setStrokeColor(MAUVE_D)
    c.setLineWidth(0.6)
    c.line(sx,            0, sx,            COVER_H)
    c.line(sx + spine_w,  0, sx + spine_w,  COVER_H)

    # rotated title — font size capped to ~70 % of spine width
    max_fs  = spine_w * 0.68
    font_sz = min(9.0, max_fs)

    c.saveState()
    c.translate(sx + spine_w / 2, COVER_H / 2)
    c.rotate(90)
    c.setFillColor(DARK)
    c.setFont(SANS_B, font_sz)
    c.drawCentredString(0, -font_sz * 0.35, 'Pflege Planer')
    c.restoreState()

    # small heart at top + bottom of spine
    draw_heart(c, sx + spine_w / 2, bl + 9 * inch - 0.35 * inch, 7, HexColor('#E8C0C0'))
    draw_heart(c, sx + spine_w / 2, bl + 0.22 * inch,            7, HexColor('#E8C0C0'))


# ── BACK COVER ────────────────────────────────────────────────

def _draw_back(c, bx, bl, spine_w):
    bw = 6 * inch
    bh = 9 * inch

    # warm-cream base
    _band(c, 0, 0, bx + bw, COVER_H, HexColor('#FAF3EC'))

    # top band (MAUVE)
    top_band_h = 1.65 * inch
    _band(c, 0, bl + bh - top_band_h, bx + bw, top_band_h, MAUVE)
    for bx2 in range(7):
        draw_cross(c, bx + bx2 * 0.82 * inch + 0.15 * inch,
                   bl + bh - 0.85 * inch, 9, HexColor('#C8B0CC'))

    # bottom band (PINK)
    bot_band_h = 0.85 * inch
    _band(c, 0, bl, bx + bw, bot_band_h, PINK)
    for bx2 in range(7):
        draw_diamond(c, bx + bx2 * 0.82 * inch + 0.20 * inch,
                     bl + 0.28 * inch, 6, HexColor('#E0C8C8'))

    # ── text box ──────────────────────────────────────────────
    safe   = 0.30 * inch
    box_x  = bx + safe
    box_y  = bl + bot_band_h + 0.20 * inch
    box_w  = bw - 2 * safe
    box_h  = bh - top_band_h - bot_band_h - 0.40 * inch

    c.setFillColor(HexColor('#FEFAF7'))
    c.setStrokeColor(PINK_D)
    c.setLineWidth(1.0)
    c.roundRect(box_x, box_y, box_w, box_h, 8, fill=1, stroke=1)

    ty = box_y + box_h - 0.26 * inch

    # book title inside back
    c.setFillColor(DARK)
    c.setFont(SCRIPT, 16)
    c.drawString(box_x + 0.18 * inch, ty, 'Pflege Planer')
    ty -= 0.32 * inch

    # description
    desc = [
        'Dein praktischer Begleiter für den Pflegealltag.',
        '',
        'Dieser undatierte Planer wurde speziell für',
        'Krankenpflegerinnen und Pfleger entwickelt.',
        'Organisiere Schichten, führe Patientenlisten',
        'und halte Aufgaben und Notizen fest –',
        'alles übersichtlich an einem Ort.',
        '',
        'Ohne feste Datumsangaben kannst du diesen',
        'Planer jederzeit beginnen und das ganze',
        'Jahr flexibel nutzen.',
    ]
    c.setFillColor(MED)
    c.setFont(SANS, 8.2)
    for line in desc:
        c.drawString(box_x + 0.18 * inch, ty, line)
        ty -= 0.195 * inch
    ty -= 0.08 * inch

    # feature bullets
    c.setFillColor(MAUVE_D)
    c.setFont(SANS_B, 8.2)
    c.drawString(box_x + 0.18 * inch, ty, 'Inhalt:')
    ty -= 0.225 * inch

    features = [
        'Wöchentliche Schichtplanung',
        'Patientenlisten mit Notizen',
        'Aufgaben-Checklisten',
        'Fortbildungsübersicht',
        'Wichtige Telefonnummern',
        'Freie Notizseiten',
    ]
    c.setFillColor(DARK)
    c.setFont(SANS, 8.2)
    for feat in features:
        draw_diamond(c, box_x + 0.22 * inch, ty - 0.01 * inch, 4, PINK_D)
        c.drawString(box_x + 0.38 * inch, ty, feat)
        ty -= 0.205 * inch

    ty -= 0.08 * inch
    c.setFillColor(MED)
    c.setFont(SANS_I, 7.5)
    c.drawString(box_x + 0.18 * inch, ty,
                 'Praxisnah · féminin · aesthetic')

    # ── barcode placeholder ────────────────────────────────────
    bar_w = 1.55 * inch
    bar_h = 0.95 * inch
    bar_x = bx + bw - bar_w - 0.18 * inch
    bar_y = bl + bot_band_h + 0.16 * inch

    c.setFillColor(white)
    c.setStrokeColor(HexColor('#BBBBBB'))
    c.setLineWidth(0.5)
    c.rect(bar_x, bar_y, bar_w, bar_h, fill=1, stroke=1)
    c.setFillColor(HexColor('#AAAAAA'))
    c.setFont(SANS, 6)
    c.drawCentredString(bar_x + bar_w / 2, bar_y + 0.08 * inch, 'ISBN / Barcode')


# ── ASSEMBLY ──────────────────────────────────────────────────

def generate_cover(output_path: str = 'output/pflege_planer_cover.pdf') -> str:
    """Render the full-wrap cover and save to *output_path*. Returns the path."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    print(f'\nGenerating cover PDF → {output_path}')
    print(f'  Size : {COVER_W_IN:.4f}" × {COVER_H_IN:.4f}"  '
          f'({COVER_W_IN * 25.4:.2f} mm × {COVER_H_IN * 25.4:.2f} mm)')
    print(f'  Spine: {SPINE_W:.4f}" ({SPINE_W * 25.4:.2f} mm)')

    c = rl_canvas.Canvas(output_path, pagesize=(COVER_W, COVER_H))
    c.setTitle('Pflege Planer – Cover')

    bx, sx, fx, spine_w, bl = _cover_zones()

    _draw_back (c, bx, bl, spine_w)
    _draw_spine(c, sx, bl, spine_w)
    _draw_front(c, fx, bl, spine_w)

    c.showPage()
    c.save()
    size_kb = os.path.getsize(output_path) / 1024
    print(f'  ✓  Saved  ({size_kb:.0f} KB)')
    return output_path


# ─────────────────────────────────────────────────────────────
# QUICK SELF-TEST
# ─────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print('=' * 60)
    print('Pflege Planer — KDP Generator  (full interior)')
    print('=' * 60)
    setup_fonts()
    os.makedirs('output', exist_ok=True)

    # ── FULL INTERIOR ─────────────────────────────────────────
    generate_interior()

    # ── FULL COVER ────────────────────────────────────────────
    generate_cover()
    print()

    # ── back-matter test ─────────────────────────────────────
    out = 'output/test_backmatter.pdf'
    c = rl_canvas.Canvas(out, pagesize=(W, H))
    page_training(c, 124)
    c.showPage()
    page_phone(c, 130)
    c.showPage()
    page_notes(c, 132, 'lines')
    c.showPage()
    page_notes(c, 133, 'dots')
    c.showPage()
    c.save()
    print(f'Back-matter PDF  → {out}')

    # ── weekly spread test ────────────────────────────────────
    out = 'output/test_weekly.pdf'
    c = rl_canvas.Canvas(out, pagesize=(W, H))
    # page 4 = verso (even) → left page of first weekly spread
    page_weekly_left(c, 4)
    c.showPage()
    # page 5 = recto (odd) → right page
    page_weekly_right(c, 5)
    c.showPage()
    c.save()
    print(f'Weekly spread PDF → {out}')

    # ── front-matter (kept for regression) ───────────────────
    out = 'output/test_frontmatter.pdf'
    c = rl_canvas.Canvas(out, pagesize=(W, H))

    # Page 1 – title
    page_title(c)
    c.showPage()

    # Page 2 – personal data
    page_personal_data(c, 2)
    c.showPage()

    # Page 3 – instructions
    page_instructions(c, 3)
    c.showPage()

    c.save()
    print(f'Front-matter PDF saved → {out}')
    print('Front-matter OK ✓')

    # ── also keep the primitives test below ──────────────────
    out = 'output/test_primitives.pdf'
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
