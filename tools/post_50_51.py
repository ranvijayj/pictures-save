#!/usr/bin/env python3
"""Week 30 Nov 2026 (HeyGen video + speech allowance ran out, so two reel days became carousels).
50 (Fri 4 Dec): Navi Mumbai number 1, Swachh Survekshan 2025-26. Slide 2 = AI photo (added in Buffer).
51 (Sun 6 Dec): Laal batti, engine bandh. Text only, 5 slides.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import intense
import post_week_23nov as pw23  # noqa (renders old posts to /tmp on import)
import post_week as pw
from post_week_23nov import hook_day, fact, fix_chip, WHITE, SAFFRON, GOLD, CRIMSON
from post_week import cta, fix

CUR = {"n": 1, "total": 6}


def _footer(d, n, total):
    intense.footer(d, CUR["n"], CUR["total"])


pw.footer = _footer
pw23.footer = _footer

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
SRC = "Source: Swachh Survekshan 2025-26 results, Business Today (11 Nov 2026), Gulf News, Drishti IAS"

POSTS = {
 "50-navi-mumbai-number-1": (6, {
  1: lambda: hook_day("SWACHH SURVEKSHAN 2025-26", [("4,751", CRIMSON), ("SHEHAR.", WHITE), ("NUMBER 1", SAFFRON), ("BADAL GAYA.", WHITE)],
        "Sabse saaf: Navi Mumbai."),
  3: lambda: fix_chip("TOP 3", [("1. NAVI MUMBAI", SAFFRON), ("2. SURAT", WHITE), ("3. VIJAYAWADA", WHITE)],
        "Aur Indore?", "8 saal number 1 raha. Is baar woh alag Mentor City category mein tha, ek chhote shehar ko saath le kar."),
  4: lambda: fact("4,751", ["Swachh Survekshan 2025-26 ne 4,751 shehron ko parkha. Navi Mumbai sabse saaf, Surat doosra, Vijayawada teesra.",
        "Awards President Droupadi Murmu ne Vigyan Bhavan, New Delhi mein diye (Nov 2026)."], SRC, bigsize=300),
  5: lambda: fix_chip("TAMEEZ", [("NUMBER 1", WHITE), ("LOG BANATE", WHITE), ("HAIN.", SAFFRON)],
        "Aaj se ek kaam:", "Ghar mein gila-sookha alag. Sadak pe kuch nahi. Shehar ka number isi se banta hai."),
  6: lambda: cta([("AGLA NUMBER 1", WHITE), ("AAPKA SHEHAR?", SAFFRON)], "Ranking nagar nigam ki nahi, humari aadat ki hai.",
        "Apne shehar ke group mein bhejo."),
 }),
 "51-laal-batti-engine-bandh": (5, {
  1: lambda: hook_day("LAAL BATTI", [("SIGNAL LAAL.", CRIMSON), ("ENGINE", WHITE), ("CHAALU", WHITE), ("KYUN?", SAFFRON)],
        "Dhuaan kiski saans mein?"),
  2: lambda: fix_chip("DHUAAN", [("PEECHE", WHITE), ("SCOOTER PE", WHITE), ("BACHCHA HAI.", CRIMSON)],
        "Sardi ki smog mein", "har chaalu engine thoda aur dhuaan jodta hai. Woh dhuaan seedha peeche waalon ki saans mein jaata hai."),
  3: lambda: fix_chip("TAMEEZ", [("LAMBI LAAL", WHITE), ("BATTI?", WHITE), ("ENGINE BANDH.", SAFFRON)],
        "Aaj se ek kaam:", "Signal lamba ho to chaabi ghumao. Hari batti se pehle phir chaalu. Bas."),
  4: lambda: fix_chip("FAYDA", [("PETROL", WHITE), ("BHI BACHA.", SAFFRON), ("HAWA BHI.", SAFFRON)],
        "Aur sabse bada fayda:", "Bagal wala aapko dekh ke khud bhi engine bandh karta hai."),
  5: lambda: cta([("HARI PE CHAALU.", WHITE), ("LAAL PE BANDH.", SAFFRON)], "Smog ke mausam ki sabse aasaan aadat.",
        "Us dost ko bhejo jo signal pe gaadi chaalu rakhta hai."),
 }),
}

for slug, (total, slides) in POSTS.items():
    d = os.path.join(ROOT, "posts", slug); os.makedirs(d, exist_ok=True)
    for n, f in slides.items():
        CUR["n"], CUR["total"] = n, total
        p = os.path.join(d, f"slide_{n}.png"); f().save(p, optimize=True); print(p)
