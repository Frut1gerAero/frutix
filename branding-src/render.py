#!/usr/bin/env python3
"""Render FRUTIX branding PNGs (Calamares) with pycairo.

ImageMagick's internal SVG renderer drops stroke attributes and
transparency, so the PNGs are drawn here. Colors match frutix-logo.svg.
Usage: python3 branding-src/render.py   (from the build root)
"""
import math
import os
import cairo

RIND = "#4CA22A"   # outer peel
PITH = "#F3FAD8"   # pale ring / segment lines / background
FLESH = "#A8D84A"  # lime flesh
TITLE = "#3E7A12"  # "FRUTIX" text on pale bg
SUB = "#2F4A12"    # subtitle text
SEG_THIN = "#7DB233"

OUT = "config/includes.chroot/etc/calamares/branding/frutix"


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def slice_(cr, cx, cy, r, seg_color, seg_width, round_caps=True):
    """Lime slice; r = outer radius (256-px logo uses r=120)."""
    k = r / 120
    for rad, col in ((120, RIND), (104, PITH), (96, FLESH)):
        cr.set_source_rgb(*rgb(col))
        cr.arc(cx, cy, rad * k, 0, 2 * math.pi)
        cr.fill()
    cr.set_source_rgb(*rgb(seg_color))
    cr.set_line_width(seg_width * k)
    cr.set_line_cap(cairo.LINE_CAP_ROUND if round_caps else cairo.LINE_CAP_BUTT)
    for i in range(6):
        a = math.radians(-90 + 60 * i)
        cr.move_to(cx, cy)
        cr.line_to(cx + 94 * k * math.cos(a), cy + 94 * k * math.sin(a))
        cr.stroke()
    cr.set_source_rgb(*rgb(PITH))
    cr.arc(cx, cy, 14 * k, 0, 2 * math.pi)
    cr.fill()


def logo(size, path):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    cr = cairo.Context(s)
    slice_(cr, size / 2, size / 2, size / 2 * 120 / 128, PITH, 7)
    s.write_to_png(path)


def welcome(path):
    w, h = 600, 300
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    cr = cairo.Context(s)
    cr.set_source_rgb(*rgb(PITH))
    cr.paint()
    slice_(cr, 140, 150, 100, SEG_THIN, 1.8, round_caps=False)
    cr.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(64)
    cr.set_source_rgb(*rgb(TITLE))
    cr.move_to(270, 152)
    cr.show_text("FRUTIX")
    cr.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(26)
    cr.set_source_rgb(*rgb(SUB))
    cr.move_to(274, 195)
    cr.show_text("1.0 "Citrus" MATE")
    s.write_to_png(path)


if __name__ == "__main__":
    logo(128, os.path.join(OUT, "frutix-logo.png"))
    logo(200, os.path.join(OUT, "slide-logo.png"))
    welcome(os.path.join(OUT, "welcome.png"))
