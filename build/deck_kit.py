"""Мини-набор помощников для сборки презентации в едином стиле."""

from __future__ import annotations

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

W, H = Inches(13.333), Inches(7.5)
MARGIN = Inches(0.82)
CONTENT_W = W - 2 * MARGIN

INK = RGBColor(0x10, 0x1C, 0x2E)
INK_SOFT = RGBColor(0x44, 0x52, 0x66)
MUTED = RGBColor(0x7A, 0x87, 0x99)
ACCENT = RGBColor(0x2E, 0x63, 0xEB)
ACCENT_DARK = RGBColor(0x1B, 0x3E, 0x9C)
MINT = RGBColor(0x0E, 0xA5, 0x7A)
AMBER = RGBColor(0xD9, 0x77, 0x06)
ROSE = RGBColor(0xC0, 0x39, 0x4A)
PAPER = RGBColor(0xFF, 0xFF, 0xFF)
BG = RGBColor(0xF6, 0xF8, 0xFC)
CARD = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xDF, 0xE5, 0xEE)
NAVY = RGBColor(0x0C, 0x16, 0x28)
NAVY_SOFT = RGBColor(0x1A, 0x2A, 0x44)

FONT = "Segoe UI"

# Дополнительные оттенки для тёмных слайдов и подложек.
LIGHT = RGBColor(0xDC, 0xE4, 0xF2)
LIGHT_MUTED = RGBColor(0x9F, 0xAF, 0xC6)
MINT_LIGHT = RGBColor(0x7F, 0xE0, 0xBF)
BORDER_DARK = RGBColor(0x35, 0x48, 0x66)
SOFT_BLUE = RGBColor(0xE9, 0xEF, 0xFD)
TRACK = RGBColor(0xE4, 0xEA, 0xF4)


def new_deck() -> Presentation:
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    return prs


def blank(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


def rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75, radius=0.06,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    shp = slide.shapes.add_shape(shape, x, y, w, h)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    if shp.has_text_frame:
        shp.text_frame.text = ""
    return shp


def text(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, margins=(0, 0, 0, 0)):
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left, tf.margin_right, tf.margin_top, tf.margin_bottom = margins
    first = True
    for p in paras:
        para = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        para.alignment = p.get("align", PP_ALIGN.LEFT)
        if p.get("sa") is not None:
            para.space_after = Pt(p["sa"])
        if p.get("sb") is not None:
            para.space_before = Pt(p["sb"])
        if p.get("line") is not None:
            para.line_spacing = p["line"]
        run = para.add_run()
        run.text = p["t"]
        font = run.font
        font.name = p.get("font", FONT)
        font.size = Pt(p.get("sz", 14))
        font.bold = p.get("b", False)
        font.italic = p.get("i", False)
        font.color.rgb = p.get("c", INK)
    return box


def chip(slide, x, y, w, h, label, fill, fg=PAPER, sz=10.5, bold=True):
    rect(slide, x, y, w, h, fill=fill, radius=0.5)
    text(slide, x, y, w, h,
         [{"t": label, "sz": sz, "b": bold, "c": fg, "align": PP_ALIGN.CENTER}],
         anchor=MSO_ANCHOR.MIDDLE)


def header(slide, kicker, title, num, total=18):
    rect(slide, 0, 0, W, Inches(0.12), fill=ACCENT, shape=MSO_SHAPE.RECTANGLE)
    text(slide, MARGIN, Inches(0.5), CONTENT_W, Inches(0.3),
         [{"t": kicker.upper(), "sz": 11, "b": True, "c": ACCENT}])
    text(slide, MARGIN, Inches(0.78), CONTENT_W, Inches(0.8),
         [{"t": title, "sz": 27, "b": True, "c": INK, "line": 1.05}])
    rect(slide, MARGIN, Inches(7.02), CONTENT_W, Emu(9525), fill=BORDER,
         shape=MSO_SHAPE.RECTANGLE)
    text(slide, MARGIN, Inches(7.12), Inches(7), Inches(0.26),
         [{"t": "MentorAI · СРС 1–3 · Основы предпринимательской деятельности",
           "sz": 9.5, "c": MUTED}])
    text(slide, W - MARGIN - Inches(1.2), Inches(7.12), Inches(1.2), Inches(0.26),
         [{"t": f"{num} / {total}", "sz": 9.5, "c": MUTED, "align": PP_ALIGN.RIGHT}])


def footer_note(slide, note, y=Inches(6.55)):
    text(slide, MARGIN, y, CONTENT_W, Inches(0.3),
         [{"t": note, "sz": 9.5, "c": MUTED, "i": True}])


def table_rows(slide, x, y, widths, rows, row_h, header_row=True,
               head_fill=INK, head_fg=PAPER, body_sz=10.5, head_sz=10.5,
               zebra=RGBColor(0xF3, 0xF6, 0xFB), first_bold=True):
    """Простая таблица из прямоугольников: предсказуемее, чем XML-таблица."""
    cy = y
    for r_index, row in enumerate(rows):
        cx = x
        for c_index, cell in enumerate(row):
            cw = widths[c_index]
            if r_index == 0 and header_row:
                fill, fg, bold = head_fill, head_fg, True
                sz = head_sz
            else:
                fill = PAPER if (r_index % 2 == 1 or not zebra) else zebra
                fg = INK_SOFT
                bold = (c_index == 0 and first_bold)
                sz = body_sz
            rect(slide, cx, cy, cw, row_h, fill=fill,
                 line=BORDER if not (r_index == 0 and header_row) else None,
                 line_w=0.5, radius=0.02)
            text(slide, cx + Inches(0.1), cy, cw - Inches(0.2), row_h,
                 [{"t": cell, "sz": sz, "b": bold, "c": fg, "line": 0.95}],
                 anchor=MSO_ANCHOR.MIDDLE)
            cx += cw
        cy += row_h
    return cy
