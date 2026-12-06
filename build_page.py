# build_page.py — draws the Sunday 6 December 2026 one-page broadsheet.
# Renders at 2048x2048 with PIL, downscales to 1024x1024, posterizes and
# quantizes for a small deterministic PNG. Run: python3 build_page.py
import hashlib
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

import stories as S

S2 = 2  # supersample factor; canvas 2048, output 1024
W = 1024 * S2
INK = (24, 22, 20)
PAPER = (247, 243, 234)
RED = (178, 34, 34)
GREY = (96, 92, 86)
RULE = (60, 56, 50)

FDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), int(size * S2))


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def scene(d, key, x, y, w, h, colour):
    """Flat poster-style scene panels, one per story."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 44))
    cx, cy = x + w // 2, y + h // 2
    if key == "tunnel":
        d.pieslice([x + w * .18, y + h * .08, x + w * .82, y + h * 1.05], 180, 360, fill=(210, 205, 190))
        d.rectangle([x + w * .18, cy, x + w * .82, y + h], fill=(210, 205, 190))
        d.pieslice([x + w * .3, y + h * .3, x + w * .7, y + h * 1.0], 180, 360, fill=(16, 14, 12))
        d.rectangle([x + w * .3, cy + h * .12, x + w * .7, y + h], fill=(16, 14, 12))
        for i, fx in enumerate((.4, .5, .6)):
            fh = h * (.34 - .06 * abs(i - 1))
            d.polygon([(x + w * fx - 9 * S2, y + h * .96), (x + w * fx, y + h * .96 - fh),
                       (x + w * fx + 9 * S2, y + h * .96)], fill=(240, 120, 30) if i != 1 else (250, 190, 60))
    elif key == "ballot":
        d.rectangle([x + w * .3, y + h * .3, x + w * .7, y + h * .92], fill=(222, 214, 196))
        d.rectangle([x + w * .3, y + h * .3, x + w * .7, y + h * .44], fill=colour)
        d.ellipse([cx - 13 * S2, y + h * .1, cx + 13 * S2, y + h * .1 + 26 * S2], fill=(250, 200, 70))
        for i in range(3):
            d.rectangle([x + w * .38, y + h * (.55 + i * .12), x + w * .62, y + h * (.6 + i * .12)], fill=(120, 114, 100))
    elif key == "f1":
        d.rectangle([x, y + h * .62, x + w, y + h], fill=(52, 56, 66))
        d.rectangle([x, y + h * .62, x + w, y + h * .68], fill=(235, 230, 220))
        d.ellipse([x + w * .72, y + h * .1, x + w * .72 + 30 * S2, y + h * .1 + 30 * S2], fill=(250, 190, 80))
        bx, by = x + w * .16, y + h * .38
        d.polygon([(bx, by + 22 * S2), (bx + w * .34, by + 22 * S2), (bx + w * .42, by + 8 * S2),
                   (bx + w * .6, by + 8 * S2), (bx + w * .68, by + 22 * S2)], fill=RED)
        for wx in (.08, .54):
            d.ellipse([bx + w * wx, by + 16 * S2, bx + w * wx + 26 * S2, by + 42 * S2], fill=(15, 15, 15))
        d.rectangle([bx - 6 * S2, by + 2 * S2, bx + 10 * S2, by + 22 * S2], fill=RED)
        # chequered flag: the finale is decided
        fx0, fy0, sq = x + w * .06, y + h * .1, 7 * S2
        d.line([fx0, fy0, fx0, fy0 + 4 * sq], fill=(220, 215, 200), width=3 * S2)
        for r in range(3):
            for c in range(4):
                col = (240, 238, 230) if (r + c) % 2 == 0 else (20, 20, 22)
                d.rectangle([fx0 + c * sq, fy0 + r * sq, fx0 + (c + 1) * sq, fy0 + (r + 1) * sq], fill=col)
    elif key == "jet":
        d.rectangle([x, y + h * .66, x + w, y + h], fill=(38, 90, 130))
        d.polygon([(x + w * .18, cy), (x + w * .62, cy - 10 * S2), (x + w * .78, cy + 2 * S2),
                   (x + w * .4, cy + 10 * S2)], fill=(225, 228, 232))
        d.polygon([(x + w * .4, cy + 4 * S2), (x + w * .3, cy + 22 * S2), (x + w * .52, cy + 8 * S2)], fill=(190, 196, 204))
        d.polygon([(x + w * .2, cy - 2 * S2), (x + w * .16, cy - 20 * S2), (x + w * .3, cy - 6 * S2)], fill=(190, 196, 204))
    elif key == "flags":
        for i, fx in enumerate((.22, .45, .68)):
            top = y + h * (.18 + .08 * (i % 2))
            d.line([x + w * fx, top, x + w * fx, y + h * .92], fill=(220, 215, 200), width=3 * S2)
            d.rectangle([x + w * fx, top, x + w * fx + w * .17, top + h * .2], fill=colour if i != 1 else (240, 200, 60))
    elif key == "candles":
        d.rectangle([x, y + h * .7, x + w, y + h], fill=(226, 205, 160))
        for i in range(5):
            fx = x + w * (.16 + i * .17)
            d.rectangle([fx, y + h * .52, fx + 8 * S2, y + h * .74], fill=(245, 240, 225))
            d.ellipse([fx - 2 * S2, y + h * .4, fx + 10 * S2, y + h * .54], fill=(250, 190, 70))
    elif key == "podium":
        d.rectangle([cx - w * .16, y + h * .5, cx + w * .16, y + h * .92], fill=(120, 70, 160))
        d.ellipse([cx - 12 * S2, y + h * .22, cx + 12 * S2, y + h * .22 + 24 * S2], fill=(240, 205, 170))
        d.line([cx + 8 * S2, y + h * .5, cx + w * .2, y + h * .3], fill=(220, 220, 220), width=3 * S2)
    elif key == "globe":
        d.ellipse([cx - w * .26, y + h * .14, cx + w * .26, y + h * .86], fill=(60, 130, 180))
        d.ellipse([cx - w * .26, y + h * .4, cx + w * .26, y + h * .62], outline=(230, 240, 250), width=2 * S2)
        d.polygon([(cx - w * .18, cy - h * .18), (cx - w * .02, cy - h * .24), (cx + w * .04, cy - h * .05),
                   (cx - w * .1, cy + h * .02)], fill=(70, 160, 90))
        d.polygon([(cx + w * .06, cy + h * .02), (cx + w * .2, cy + h * .06), (cx + w * .14, cy + h * .2)], fill=(70, 160, 90))
    elif key == "chip":
        d.rectangle([cx - w * .2, y + h * .24, cx + w * .2, y + h * .76], fill=(40, 120, 90))
        d.rectangle([cx - w * .11, y + h * .36, cx + w * .11, y + h * .64], fill=(20, 70, 52))
        for i in range(4):
            px = cx - w * .2 + i * w * .115
            d.line([px, y + h * .24, px, y + h * .12], fill=(200, 205, 210), width=3 * S2)
            d.line([px, y + h * .76, px, y + h * .88], fill=(200, 205, 210), width=3 * S2)
    elif key == "mine":
        d.polygon([(x + w * .08, y + h * .9), (x + w * .42, y + h * .2), (x + w * .62, y + h * .9)], fill=(150, 110, 80))
        d.polygon([(x + w * .45, y + h * .9), (x + w * .72, y + h * .34), (x + w * .94, y + h * .9)], fill=(120, 88, 62))
        d.rectangle([cx - 10 * S2, y + h * .62, cx + 10 * S2, y + h * .9], fill=(30, 24, 18))
    elif key == "coin":
        d.ellipse([cx - w * .2, y + h * .16, cx + w * .2, y + h * .16 + w * .4], fill=(245, 180, 60))
        d.ellipse([cx - w * .15, y + h * .16 + w * .05, cx + w * .15, y + h * .16 + w * .35], outline=(180, 120, 30), width=3 * S2)
        d.line([x + w * .12, y + h * .78, x + w * .38, y + h * .62, x + w * .55, y + h * .7,
                x + w * .84, y + h * .88], fill=(220, 60, 50), width=5 * S2)
        d.polygon([(x + w * .84, y + h * .88), (x + w * .74, y + h * .86),
                   (x + w * .82, y + h * .78)], fill=(220, 60, 50))
    elif key == "wave":
        for i in range(3):
            yy = y + h * (.3 + i * .2)
            d.arc([x + w * .08, yy - h * .16, x + w * .92, yy + h * .16], 0, 180, fill=(70, 160, 200), width=6 * S2)
        d.ellipse([x + w * .74, y + h * .1, x + w * .74 + 24 * S2, y + h * .1 + 24 * S2], fill=(250, 190, 80))
    elif key == "strike":
        for sx, sy in ((.12, .18), (.3, .1), (.62, .14), (.84, .22), (.48, .26)):
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 4 * S2, y + h * sy + 4 * S2], fill=(240, 238, 225))
        d.rectangle([x + w * .06, y + h * .58, x + w * .3, y + h], fill=(44, 48, 60))
        d.rectangle([x + w * .62, y + h * .5, x + w * .94, y + h], fill=(44, 48, 60))
        for i in range(3):
            d.rectangle([x + w * (.12 + i * .06), y + h * .7, x + w * (.15 + i * .06), y + h * .78], fill=(250, 200, 90))
            d.rectangle([x + w * (.68 + i * .07), y + h * .64, x + w * (.71 + i * .07), y + h * .72], fill=(250, 200, 90))
        bx, by, br = x + w * .46, y + h * .42, h * .3
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.polygon([(bx - 6 * S2, by), (bx + br * math.cos(a), by + br * math.sin(a)),
                       (bx + 6 * S2, by)], fill=(240, 120, 30))
        d.ellipse([bx - 11 * S2, by - 11 * S2, bx + 11 * S2, by + 11 * S2], fill=(252, 210, 90))
        d.polygon([(x + w * .16, y + h * .3), (x + w * .26, y + h * .26), (x + w * .22, y + h * .34)], fill=(225, 228, 232))
    elif key == "plant":
        d.rectangle([x + w * .1, y + h * .52, x + w * .52, y + h * .92], fill=(90, 96, 108))
        d.rectangle([x + w * .16, y + h * .22, x + w * .24, y + h * .52], fill=(110, 116, 128))
        d.rectangle([x + w * .34, y + h * .3, x + w * .42, y + h * .52], fill=(110, 116, 128))
        d.rectangle([x + w * .56, y + h * .64, x + w * .9, y + h * .92], fill=(70, 76, 90))
        for i in range(4):
            d.rectangle([x + w * (.16 + i * .09), y + h * .66, x + w * (.2 + i * .09), y + h * .74], fill=(250, 200, 90))
        for i, fx in enumerate((.2, .38, .68)):
            fh = h * (.3 - .05 * i)
            d.polygon([(x + w * fx - 8 * S2, y + h * .3), (x + w * fx, y + h * .3 - fh),
                       (x + w * fx + 8 * S2, y + h * .3)], fill=(240, 120, 30) if i != 1 else (250, 190, 60))
        d.ellipse([x + w * .58, y + h * .18, x + w * .7, y + h * .34], fill=(150, 150, 155))
        d.ellipse([x + w * .68, y + h * .1, x + w * .82, y + h * .26], fill=(170, 170, 175))
    elif key == "search":
        d.rectangle([x, y + h * .58, x + w, y + h], fill=(38, 90, 130))
        for i in range(3):
            yy = y + h * (.66 + i * .1)
            d.arc([x + w * .06, yy - h * .08, x + w * .94, yy + h * .08], 0, 180, fill=(150, 200, 230), width=3 * S2)
        d.polygon([(x + w * .3, y + h * .3), (x + w * .62, y + h * .24), (x + w * .7, y + h * .3),
                   (x + w * .4, y + h * .38)], fill=(225, 228, 232))
        d.polygon([(x + w * .46, y + h * .32), (x + w * .4, y + h * .46), (x + w * .56, y + h * .36)], fill=(190, 196, 204))
        d.polygon([(x + w * .32, y + h * .29), (x + w * .29, y + h * .18), (x + w * .38, y + h * .26)], fill=(190, 196, 204))
        d.ellipse([cx - 14 * S2, y + h * .62, cx + 14 * S2, y + h * .62 + 20 * S2], outline=(250, 200, 70), width=3 * S2)
        d.line([cx + 10 * S2, y + h * .62 + 16 * S2, cx + 22 * S2, y + h * .62 + 28 * S2], fill=(250, 200, 70), width=4 * S2)
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2 * S2)


def chip(d, x, y, region, certainty):
    col = S.REGIONS[region]
    f = font(SANS_B, 11)
    label = f"{region} · {certainty}"
    tw = d.textlength(label, font=f)
    d.rectangle([x, y, x + tw + 14 * S2, y + 20 * S2], fill=col)
    d.text((x + 7 * S2, y + 3 * S2), label, font=f, fill=(255, 255, 255))
    return tw + 14 * S2


def main():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)
    M = 36 * S2
    d.rectangle([14 * S2, 14 * S2, W - 14 * S2, W - 14 * S2], outline=INK, width=3 * S2)

    y = 30 * S2
    f = font(SANS_B, 15)
    t = "THE WORLD IN ONE PAGE  ·  FINAL EDITION · WIRES TO 15:00 GMT"
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=GREY)
    y += 30 * S2
    f = font(SERIF_B, 47)
    t = "SUNDAY 6 DECEMBER 2026"
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=INK)
    y += 58 * S2
    f = font(SERIF, 15)
    t = "One day's world news, verified against the wires — every story dated, every figure sourced."
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=GREY)
    y += 28 * S2
    d.line([M, y, W - M, y], fill=INK, width=3 * S2)
    y += 10 * S2

    # stat rail
    sw = (W - 2 * M) / 6
    for i, (num, lab) in enumerate(S.STATS):
        x = M + i * sw
        if i:
            d.line([x, y, x, y + 52 * S2], fill=RULE, width=1 * S2)
        fn = font(SERIF_B, 24)
        d.text((x + (sw - d.textlength(num, font=fn)) / 2, y), num, font=fn, fill=RED)
        fl = font(SANS, 9.5)
        for j, ln in enumerate(wrap(d, lab, fl, sw - 10 * S2)):
            d.text((x + (sw - d.textlength(ln, font=fl)) / 2, y + 30 * S2 + j * 12 * S2), ln, font=fl, fill=INK)
    y += 52 * S2
    d.line([M, y, W - M, y], fill=INK, width=2 * S2)
    y += 12 * S2

    # heroes
    hw = (W - 2 * M - 2 * 14 * S2) / 3
    hh = 232 * S2
    for i, (reg, cert, head, dek, key) in enumerate(S.HEROES):
        x = M + i * (hw + 14 * S2)
        scene(d, key, x, y, hw, 94 * S2, S.REGIONS[reg])
        cy = y + 102 * S2
        chip(d, x, cy, reg, cert)
        cy += 26 * S2
        fh = font(SERIF_B, 21)
        for ln in wrap(d, head, fh, hw):
            d.text((x, cy), ln, font=fh, fill=INK)
            cy += 25 * S2
        fd = font(SANS, 10)
        for ln in wrap(d, dek, fd, hw)[:4]:
            d.text((x, cy), ln, font=fd, fill=(50, 48, 44))
            cy += 13 * S2
    y += hh
    d.line([M, y, W - M, y], fill=INK, width=2 * S2)
    y += 12 * S2

    # mediums: 4x2
    mw = (W - 2 * M - 3 * 12 * S2) / 4
    mh = 143 * S2
    for i, (reg, cert, head, dek, key) in enumerate(S.MEDIUMS):
        x = M + (i % 4) * (mw + 12 * S2)
        yy = y + (i // 4) * (mh + 8 * S2)
        scene(d, key, x, yy, mw, 44 * S2, S.REGIONS[reg])
        cy = yy + 50 * S2
        chip(d, x, cy, reg, cert)
        cy += 25 * S2
        fh = font(SERIF_B, 14.5)
        for ln in wrap(d, head, fh, mw)[:3]:
            d.text((x, cy), ln, font=fh, fill=INK)
            cy += 18 * S2
        fd = font(SANS, 9)
        for ln in wrap(d, dek, fd, mw)[:3]:
            d.text((x, cy), ln, font=fd, fill=(50, 48, 44))
            cy += 11.5 * S2
    y += 2 * mh + 8 * S2
    d.line([M, y, W - M, y], fill=INK, width=2 * S2)
    y += 10 * S2

    # briefs in two columns, numbered
    f = font(SANS_B, 13)
    d.text((M, y), "THE REST OF SUNDAY — BRIEFS", font=f, fill=RED)
    y += 18 * S2
    bw = (W - 2 * M - 16 * S2) / 2
    fb = font(SANS, 8.5)
    fbn = font(SANS_B, 9)
    col_y = [y, y]
    for i, (reg, cert, text) in enumerate(S.BRIEFS):
        c = 0 if i < 8 else 1
        x = M + c * (bw + 16 * S2)
        yy = col_y[c]
        d.rectangle([x, yy + 2 * S2, x + 8 * S2, yy + 9 * S2], fill=S.REGIONS[reg])
        lines = wrap(d, f"{i + 12}. {text}", fb, bw - 14 * S2)
        for ln in lines[:2]:
            d.text((x + 14 * S2, yy), ln, font=fb, fill=INK)
            yy += 9 * S2
        col_y[c] = yy + 1 * S2
    y = max(col_y) + 6 * S2

    # timeline + date check side by side
    d.line([M, y, W - M, y], fill=INK, width=2 * S2)
    y += 10 * S2
    tw_ = (W - 2 * M) * 0.34
    f = font(SANS_B, 12)
    d.text((M, y), "SUNDAY IN GMT", font=f, fill=RED)
    d.text((M + tw_ + 16 * S2, y), "DATE CHECK", font=f, fill=RED)
    y += 17 * S2
    ft = font(SANS, 10)
    ftn = font(SANS_B, 10)
    yy = y
    for tm, ev in S.TIMELINE:
        d.text((M, yy), tm, font=ftn, fill=INK)
        d.text((M + 52 * S2, yy), ev, font=ft, fill=INK)
        yy += 11.5 * S2
    dx = M + tw_ + 16 * S2
    dw = W - M - dx
    dc_lines = []
    for ln in S.DATE_CHECK:
        dc_lines.extend(wrap(d, ln, ft, dw - 8 * S2))
    d.rectangle([dx - 6 * S2, y - 4 * S2, W - M, y + len(dc_lines) * 11 * S2 + 10 * S2], outline=RED, width=2 * S2)
    yy = y + 2 * S2
    for sub in dc_lines:
        d.text((dx, yy), sub, font=ft, fill=INK)
        yy += 11 * S2
    y = max(yy, y + len(S.TIMELINE) * 11.5 * S2) + 7 * S2

    f = font(SANS, 9)
    t = "Sources: Reuters, AP, CNN, Xinhua/CCTV, Autosport/FIA, FIDE and named outlets inline. Region colours match the chips on every story."
    d.text((M, y), t, font=f, fill=GREY)

    out = img.resize((1024, 1024), Image.LANCZOS)
    out = out.point(lambda v: v & 0xFC)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out.save(path, optimize=True)
    data = open(path, "rb").read()
    print("entry.png", len(data), "bytes sha256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
