#!/usr/bin/env python3
"""Text-card reels for week 30 Nov 2026 (HeyGen out of video credits, so frames are
rendered locally and composed as image scenes).

07 Navi Mumbai number 1 (C3 shock + verified number), Fri 4 Dec.
08 Laal batti, engine bandh (live clip + cards), Sun 6 Dec.

Cards are 1080x1920; all content stays above y=1400 (Instagram caption overlay).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageDraw
import intense
from intense import (font, tw, fit, wrap, chip, wordmark, ANTON, BOLD, SEMI, MED,
                     MARGIN, WHITE, GREY, DIM, SAFFRON, CRIMSON, GOLD, BG, HANDLE)
_argv = sys.argv[:]
from post_week_23nov import end_card  # noqa: E402
sys.argv = _argv

RW, RH = 1080, 1920


def card(path, chip_text, lines, sub=None, source=None, chip_col=GOLD):
    saved = intense.W, intense.H
    intense.W, intense.H = RW, RH
    im = intense.base(); d = ImageDraw.Draw(im)
    wordmark(d)
    intense.W, intense.H = saved
    y = 290
    if chip_text:
        _, y2 = chip(d, MARGIN, y, chip_text, chip_col, size=44)
        y = y2 + 60
    for text, col in lines:
        f = fit(d, text, ANTON, RW - 2 * MARGIN, 160)
        w, h, ox, oy = tw(d, text, f)
        d.text((MARGIN - ox, y - oy), text, font=f, fill=col); y += h + 28
    if sub:
        d.rectangle([MARGIN, y + 20, MARGIN + 180, y + 30], fill=SAFFRON)
        y += 70
        fb = font(BOLD, 72)
        for ln in wrap(d, sub, fb, RW - 2 * MARGIN):
            w, h, ox, oy = tw(d, ln, fb)
            d.text((MARGIN - ox, y - oy), ln, font=fb, fill=GOLD); y += 88
    if source:
        fs = font(MED, 34)
        sy = 1250
        for ln in wrap(d, source, fs, RW - 2 * MARGIN):
            w, h, ox, oy = tw(d, ln, fs)
            d.text((MARGIN - ox, sy - oy), ln, font=fs, fill=DIM); sy += 44
    fh = font(BOLD, 44)
    w, h, ox, oy = tw(d, HANDLE, fh)
    d.text((MARGIN - ox, 1345 - oy), HANDLE, font=fh, fill=WHITE)
    d.rectangle([MARGIN, 1345 + h + 10, MARGIN + w, 1345 + h + 14], fill=SAFFRON)
    assert y < 1225, (path, y)
    im.save(path, optimize=True)
    print(path, "content bottom", y)


SRC = "Source: Swachh Survekshan 2025-26 results (Business Today 11 Nov 2026; Gulf News; Drishti IAS)"

if __name__ == "__main__":
    ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
    d = os.path.join(ROOT, "reels", "07-navi-mumbai-number-1"); os.makedirs(d, exist_ok=True)
    card(os.path.join(d, "card_1.png"), "SWACHH SURVEKSHAN 2025-26",
         [("4,751", CRIMSON), ("SHEHAR.", WHITE), ("EK SURVEY.", WHITE)],
         "Aur number 1 badal gaya.", SRC)
    card(os.path.join(d, "card_2.png"), "SABSE SAAF SHEHAR",
         [("NO. 1", GOLD), ("NAVI", SAFFRON), ("MUMBAI", SAFFRON)],
         "Indore ke 8 saal ke raaj ke baad naya naam.", SRC)
    card(os.path.join(d, "card_3.png"), "TOP 3",
         [("1. NAVI MUMBAI", SAFFRON), ("2. SURAT", WHITE), ("3. VIJAYAWADA", WHITE)],
         "Indore is baar alag Mentor City category mein tha.", SRC)
    card(os.path.join(d, "card_4.png"), "SACH",
         [("NUMBER 1", WHITE), ("KOI BHI", WHITE), ("BAN SAKTA HAI.", SAFFRON)],
         "Shehar nagar nigam se nahi, logon se saaf hota hai.")
    card(os.path.join(d, "card_5.png"), "TAMEEZ",
         [("GILA-SOOKHA", WHITE), ("ALAG.", SAFFRON), ("SADAK PE NAHI.", WHITE)],
         "Ghar se shuru. Aaj se.", chip_col=SAFFRON)
    end_card([("AGLA NUMBER 1", WHITE), ("AAPKA SHEHAR", WHITE), ("KYUN NAHI?", SAFFRON)],
             [("Bhejo apne shehar", WHITE), ("ke group mein.", GOLD)], os.path.join(d, "end_card.png"))

    d = os.path.join(ROOT, "reels", "08-laal-batti-engine-bandh"); os.makedirs(d, exist_ok=True)
    card(os.path.join(d, "card_2.png"), "DHUAAN",
         [("YE DHUAAN", WHITE), ("KISKI SAANS", WHITE), ("MEIN JAATA HAI?", CRIMSON)],
         "Peeche scooter pe baithe bachche ki.")
    card(os.path.join(d, "card_3.png"), "TAMEEZ",
         [("LAAL BATTI", CRIMSON), ("LAMBI HAI?", WHITE), ("ENGINE BANDH.", SAFFRON)],
         "Bas ek chaabi ghumaani hai.", chip_col=SAFFRON)
    card(os.path.join(d, "card_4.png"), "FAYDA",
         [("PETROL", WHITE), ("BHI BACHA.", SAFFRON), ("HAWA BHI.", SAFFRON)],
         "Aur bagal wala bhi dekh ke seekh gaya.")
    end_card([("HARI BATTI PE", WHITE), ("CHAALU. LAAL PE", WHITE), ("BANDH.", SAFFRON)],
             [("Bhejo us dost ko", WHITE), ("jo signal pe gaadi chaalu rakhta hai.", GOLD)],
             os.path.join(d, "end_card.png"))
