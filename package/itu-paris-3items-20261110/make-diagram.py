#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""make-diagram.py — render the act-content-binding figure (PNG, Pillow only)."""
from PIL import Image, ImageDraw, ImageFont
import math

W, H = 1560, 900
img = Image.new("RGB", (W, H), "#ffffff")
d = ImageDraw.Draw(img)

try:
    F = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 20)
    FB = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 24)
    FH = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 32)
    FS = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 19)
except Exception:
    F = FB = FH = FS = ImageFont.load_default()

INK, MUT = "#13202c", "#536375"
BLUE, GREEN, RED, GREY, LINE = "#1b58b8", "#0b7a63", "#a32626", "#4a5866", "#c3ccd6"
PAD = 18


def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def box(x, y, w, h, title, paras, edge=LINE, fill="#ffffff", tc=INK, fs=F):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, outline=edge, width=3, fill=fill)
    ty = y + PAD
    for ln in wrap(title, FB, w - 2 * PAD):
        d.text((x + PAD, ty), ln, font=FB, fill=tc)
        ty += 32
    ty += 8
    for p in paras:
        for ln in wrap(p, fs, w - 2 * PAD):
            d.text((x + PAD, ty), ln, font=fs, fill=MUT)
            ty += 27
        ty += 10


def arrow(x1, y1, x2, y2, color=INK, width=4):
    d.line([x1, y1, x2, y2], fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    L = 13
    for s in (0.45, -0.45):
        d.line([x2, y2, x2 - L * math.cos(ang - s), y2 - L * math.sin(ang - s)], fill=color, width=width)


d.text((40, 28), "Act-content binding: one record, one act", font=FH, fill=INK)
d.text((40, 74), "A decision record that names only the operation type and parameters can be replayed onto a different act.",
       font=F, fill=MUT)

CW, GAP, X0 = 470, 35, 40
Y1, H1 = 130, 300
x1, x2, x3 = X0, X0 + CW + GAP, X0 + 2 * (CW + GAP)

box(x1, Y1, CW, H1, "1. Unbound decision record", [
    "act: release-model / model:fraud-v3",
    "record: outcome, what was consulted, version",
    "— no content binding to the act.",
    "A substituted act passes the same record.",
], edge=RED, tc=RED)

box(x2, Y1, CW, H1, "2. Act-content binding", [
    "Fields: action, resource, parameters,",
    "principal, audience.",
    "digest = sha256(canonical(normalized)).",
    "Recompute at enforcement; mismatch fails.",
], edge=GREEN, tc=GREEN)

box(x3, Y1, CW, H1, "3. Minimal check (exit codes)", [
    "0  satisfied",
    "1  no binding object, or an assignable UUID only",
    "2  substitution detected (digest mismatch / missing field)",
    "3  value not canonicalizable (float)",
], edge=BLUE, tc=BLUE)

arrow(X0 + CW + 4, Y1 + H1 // 2, x2 - 6, Y1 + H1 // 2, GREY)
arrow(X0 + CW + GAP + CW + 4, Y1 + H1 // 2, x3 - 6, Y1 + H1 // 2, GREY)

d.text((40, 470), "Where the three candidate terms sit — mapping to existing FG work, no new work item", font=FH, fill=INK)
Y2, H2 = 520, 300
box(x1, Y2, CW, H2, "Reference register", [
    "The conferral record (#5) as read at",
    "decision time; versioned means the version",
    "read (#60 row 5). Adds no fields, record",
    "type or encoding. Not a register of agents.",
], edge=BLUE)

box(x2, Y2, CW, H2, "Evidence", [
    "Verifiable record of what was consulted and",
    "what happened; evidence quality is kept",
    "separate from authorization validity",
    "(#42 / #43). No new signature requirement.",
], edge=BLUE)

box(x3, Y2, CW, H2, "Gate (input side)", [
    "The input side of the #60 decision point —",
    "not a second decision point. Outputs stay",
    "#60s five values: permit, remediate,",
    "block, escalate, indeterminate.",
], edge=BLUE)

# footer
d.text((40, 845), "One command (Annex A): python act_content_check.py record.json   |   self-test: --selftest (7 vectors, exit 0)",
       font=FS, fill=GREY)

img.save("work/itu-paris-contribution-20261110/src/doc/images/act-content-binding.png", "PNG")
print("WROTE act-content-binding.png")



