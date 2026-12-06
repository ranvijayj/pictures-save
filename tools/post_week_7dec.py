#!/usr/bin/env python3
"""Week 7-13 Dec 2026: carousels only (owner override 5 Dec). Text-only slides, intense theme.
52 Mon India vs South Korea (food waste) | 53 Tue Myth vs Fact (rear seat belt)
54 Wed 5 rules, shaadi season | 55 Thu Guess the fine (quiz) | 56 Fri Tameez: delivery bhaiya
57 Sat India vs Sweden (kachra) | 58 Sun Kanoon: nabalig ko gaadi
Usage: python3 tools/post_week_7dec.py <repo_root>
"""
import os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from intense import *  # noqa

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
CUR = {"n": 1, "total": 6}


def foot(d):
    footer(d, CUR["n"], CUR["total"])


def hook(chips, lines, sub):
    """chips: list of (text, fill, fg)."""
    im = base(); d = ImageDraw.Draw(im)
    x = MARGIN
    for i, (t, fill, fg) in enumerate(chips):
        if i:
            f = font(BOLD, 38); d.text((x + 18, 128), "vs", font=f, fill=GREY); x += 70
        x, _ = chip(d, x, 120, t, fill, fg=fg)
    y = headline_stack(d, 290, lines, start=200, gap=22)
    rule(d, MARGIN, y + 20, 160, CRIMSON)
    body(d, y + 70, sub, col=GOLD, size=62, path=BOLD)
    swipe(d); foot(d)
    return im


def card(label, labcol, lines, ask, text, fg=BG, start=170):
    im = base(); d = ImageDraw.Draw(im)
    chip(d, MARGIN, 120, label, labcol, fg=fg)
    y = headline_stack(d, 240, lines, start=start, gap=22)
    rule(d, MARGIN, y + 20, 160, GOLD)
    y = body(d, y + 80, ask, col=GOLD, size=58, path=BOLD)
    if text:
        body(d, y + 6, text, col=WHITE, size=56, path=SEMI)
    foot(d)
    return im


def vs(title, left, right, h=640):
    im = base(); d = ImageDraw.Draw(im)
    y = headline_stack(d, 130, title, start=150)
    versus(d, y + 50, left, right, h=h)
    foot(d)
    return im


def fact(big, lines, src, bigsize=330, label="SACH", labcol=GOLD, bigcol=CRIMSON):
    im = base(); d = ImageDraw.Draw(im)
    chip(d, MARGIN, 120, label, labcol)
    f = fit(d, big, ANTON, W - 2 * MARGIN, bigsize)
    w, h, ox, oy = tw(d, big, f)
    d.text((MARGIN - ox, 230 - oy), big, font=f, fill=bigcol)
    y = 230 + h + 50
    y = body(d, y, lines[0], col=WHITE, size=58, path=SEMI)
    if len(lines) > 1:
        body(d, y + 30, lines[1], col=GREY, size=52)
    body(d, H - 250, src, col=DIM, size=30)
    foot(d)
    return im


def quiz(q_lines, options):
    im = base(); d = ImageDraw.Draw(im)
    chip(d, MARGIN, 120, "GUESS KARO", GOLD)
    y = headline_stack(d, 240, q_lines, start=150, gap=20)
    y += 50
    f = font(BOLD, 64)
    for letter, opt in options:
        d.rounded_rectangle([MARGIN, y, W - MARGIN, y + 104], radius=14, fill=(34, 32, 30))
        d.text((MARGIN + 34, y + 18), letter, font=f, fill=GOLD)
        d.text((MARGIN + 120, y + 18), opt, font=f, fill=WHITE)
        y += 128
    body(d, y + 20, "Jawab agli slide pe.", col=GREY, size=46, path=SEMI)
    foot(d)
    return im


def answer(big, line, src):
    return fact(big, [line], src, bigsize=300, label="JAWAB", labcol=SAFFRON)


def listing(label, title, items):
    im = base(); d = ImageDraw.Draw(im)
    chip(d, MARGIN, 120, label, SAFFRON)
    y = headline_stack(d, 230, title, start=120, gap=16)
    y += 40
    nf = font(ANTON, 76); tf = font(SEMI, 54)
    for i, it in enumerate(items, 1):
        d.text((MARGIN, y - 6), str(i), font=nf, fill=SAFFRON)
        yy = y
        for ln in wrap(d, it, tf, W - 2 * MARGIN - 90):
            d.text((MARGIN + 90, yy), ln, font=tf, fill=WHITE); yy += 62
        y = max(yy, y + 90) + 18
    foot(d)
    return im


def cta(lines, sub, ask):
    im = base(); d = ImageDraw.Draw(im)
    y = headline_stack(d, 200, lines, start=170, gap=22)
    y = body(d, y + 40, sub, col=GREY, size=54, path=SEMI)
    rule(d, MARGIN, y + 40, W - 2 * MARGIN, (44, 41, 39), h=3)
    y = body(d, y + 90, "SAVE karo.", col=WHITE, size=64, path=BOLD)
    body(d, y, ask, col=GOLD, size=54, path=SEMI)
    f = font(ANTON, 64)
    w, h, ox, oy = tw(d, HANDLE, f)
    d.text((MARGIN - ox, H - 230 - oy), HANDLE, font=f, fill=SAFFRON)
    foot(d)
    return im


IND = ("INDIA", SAFFRON, BG)

POSTS = {
 "52-india-vs-south-korea-khana": {
  1: lambda: hook([IND, ("SOUTH KOREA", CRIMSON, WHITE)], [("JITNA KHANA", WHITE), ("PHENKO,", WHITE), ("UTNA BILL.", CRIMSON)],
        "Seoul mein sach mein."),
  2: lambda: vs([("BACHA HUA KHANA", WHITE), ("KAHAN JAATA HAI?", SAFFRON)],
        ("INDIA", SAFFRON, ["Sab ek thaili mein.", "Kachre ke dher pe.", "Muft, koi hisaab nahi."]),
        ("SEOUL", CRIMSON, ["Alag dabba.", "Card se taulo.", "Jitna wazan, utna paisa."])),
  3: lambda: fact("2013", ["Seoul mein 2013 se ghar waale bache khane ka paisa wazan ke hisaab se dete hain.",
        "Korea ne 2005 mein landfill mein khana phenkna band kiya."],
        "Source: PBS NewsHour, 'These policies helped South Korea's capital decrease food waste' (2017)"),
  4: lambda: fact("10%", ["4 saal mein Seoul ka khane ka kachra 10% ghata.", "Roz 300 ton se zyada kam."],
        "Source: PBS NewsHour (2017)", label="NATEEJA"),
  5: lambda: card("TAMEEZ", SAFFRON, [("UTNA HI LO", WHITE), ("JITNA KHAOGE.", SAFFRON)],
        "Bill ki zaroorat nahi:", "Thali mein kam lo, zaroorat ho to dobara lo."),
  6: lambda: cta([("PLATE KHAALI,", WHITE), ("DIL BHARA.", SAFFRON)], "Khana phenkna sabse mehenga kachra hai.",
        "Shaadi-party waale group mein bhejo."),
 },
 "53-myth-fact-peeche-belt": {
  1: lambda: hook([("MYTH vs FACT", GOLD, BG)], [("PEECHE", WHITE), ("BAITHE HO?", WHITE), ("BELT LAGAO.", CRIMSON)],
        "Haan, peeche bhi."),
  2: lambda: card("MYTH", CRIMSON, [("\"BELT SIRF", WHITE), ("AAGE WAALON", WHITE), ("KE LIYE HAI.\"", WHITE)],
        "Galat.", "Yeh sabse bada myth hai.", fg=WHITE),
  3: lambda: fact("RS 1,000", ["Peeche ki seat pe bina belt: Rs 1,000 ka fine.",
        "Central Motor Vehicle Rules, Rule 138(3)."],
        "Source: The Quint, 'Use Rear Seat Belts or Face Fines' (Sep 2022)", label="FACT", labcol=SAFFRON),
  4: lambda: card("SOCHO", SAFFRON, [("BRAKE LAGA", WHITE), ("TO PEECHE WAALA", WHITE), ("AAGE UDTA HAI.", CRIMSON)],
        "Fine se zyada:", "Belt aapko seat pe rakhti hai."),
  5: lambda: card("TAMEEZ", SAFFRON, [("GAADI CHALE,", WHITE), ("USSE PEHLE", WHITE), ("CLICK.", SAFFRON)],
        "Driver ka rule:", "Sab ki belt lagi? Tab gaadi chalegi."),
  6: lambda: cta([("AAGE BHI.", WHITE), ("PEECHE BHI.", SAFFRON)], "Ek click, poora safar safe.",
        "Family group mein bhejo."),
 },
 "54-shaadi-season-5-rules": {
  1: lambda: hook([("SHAADI SEASON", SAFFRON, BG)], [("5 CHEEZEIN", WHITE), ("JO BARAATI", WHITE), ("BHOOL JAATE.", CRIMSON)],
        "Naacho, par aise."),
  2: lambda: listing("5 RULES", [("SHAADI SEASON KE", WHITE), ("5 RULES", SAFFRON)], [
        "Baraat ek side mein. Poori sadak band nahi.",
        "Ambulance aaye to turant raasta.",
        "Raat 10 baje ke baad DJ dheema.",
        "Gaadi gali ke bahar, gate ke aage nahi.",
        "Plate mein utna hi jitna khaoge."]),
  3: lambda: fact("10 PM", ["Raat 10 se subah 6 baje tak khule mein loudspeaker/DJ band.",
        "Band hall ke andar chhoot hai."],
        "Source: Noise Pollution (Regulation and Control) Rules, 2000; Supreme Court, In re Noise Pollution (2005)",
        label="KANOON", labcol=SAFFRON),
  4: lambda: card("SOCHO", SAFFRON, [("BAGAL MEIN", WHITE), ("BOARD EXAM", WHITE), ("WAALA BACHCHA.", CRIMSON)],
        "Aur bimaar dadi bhi.", "Aapki khushi, unki neend."),
  5: lambda: cta([("SHAADI AAPKI,", WHITE), ("SADAK SABKI.", SAFFRON)], "Dhoom machao, tameez se.",
        "Us dost ko bhejo jiski shaadi hai."),
 },
 "55-guess-the-fine": {
  1: lambda: hook([("QUIZ", GOLD, BG)], [("GUESS KARO:", WHITE), ("KITNA", WHITE), ("FINE?", CRIMSON)],
        "2 sawaal. Score batao."),
  2: lambda: quiz([("BINA LICENCE", WHITE), ("GAADI CHALAYI.", SAFFRON)],
        [("A", "Rs 500"), ("B", "Rs 2,000"), ("C", "Rs 5,000")]),
  3: lambda: answer("C. RS 5,000", "2019 se pehle sirf Rs 500 tha. Ab das guna.",
        "Source: Motor Vehicles (Amendment) Act 2019, Sec 181; Autocar India (1 Sep 2019)"),
  4: lambda: quiz([("BINA HELMET", WHITE), ("BIKE.", SAFFRON)],
        [("A", "Rs 100"), ("B", "Rs 1,000"), ("C", "Sirf warning")]),
  5: lambda: answer("B. RS 1,000", "Aur licence 3 mahine ke liye disqualify ho sakta hai.",
        "Source: MV (Amendment) Act 2019, Sec 194D; Autocar India (1 Sep 2019)"),
  6: lambda: cta([("2 MEIN SE", WHITE), ("KITNE SAHI?", SAFFRON)], "Bonus: sharaab pee ke gaadi = Rs 10,000 tak fine, 6 mahine tak jail.",
        "Us dost ko bhejo jo 'kuch nahi hota' bolta hai."),
 },
 "56-delivery-bhaiya-tameez": {
  1: lambda: hook([("TAMEEZ", SAFFRON, BG)], [("DELIVERY", WHITE), ("BHAIYA BHI", WHITE), ("INSAAN HAIN.", SAFFRON)],
        "4 chhote rules."),
  2: lambda: card("RULE 1", SAFFRON, [("LIFT HAI?", WHITE), ("TO USE", WHITE), ("KARNE DO.", SAFFRON)],
        "Society ka rule:", "Delivery ke liye seedhi nahi. Lift sabki hai."),
  3: lambda: card("RULE 2", SAFFRON, [("THANK YOU", WHITE), ("BOLO.", SAFFRON)],
        "Do second lagte hain.", "Unka din thoda achha ho jaata hai."),
  4: lambda: card("RULE 3", SAFFRON, [("DHOOP YA", WHITE), ("BAARISH?", WHITE), ("PAANI PUCHHO.", SAFFRON)],
        "Ek glass paani", "kisi ka thakaan bhara din badal deta hai."),
  5: lambda: card("RULE 4", SAFFRON, [("DER HUI?", WHITE), ("CHILLAO MAT.", CRIMSON)],
        "Traffic unka nahi.", "Gussa app pe rating mein bhi mat nikaalo."),
  6: lambda: cta([("SERVICE", WHITE), ("KE SAATH", WHITE), ("SAMMAAN.", SAFFRON)], "Guard, safai waale, delivery: sab ke liye.",
        "Society group mein bhejo."),
 },
 "57-india-vs-sweden-kachra": {
  1: lambda: hook([IND, ("SWEDEN", CRIMSON, WHITE)], [("YEH DESH", WHITE), ("KACHRA", CRIMSON), ("IMPORT KARTA HAI.", WHITE)],
        "Sach mein. Kyun?"),
  2: lambda: vs([("EK THAILI KACHRA,", WHITE), ("DO DESH", SAFFRON)],
        ("INDIA", SAFFRON, ["Sab mila ke.", "Khaali plot pe dher.", "Kabhi aag bhi."]),
        ("SWEDEN", CRIMSON, ["Ghar pe alag.", "Recycle ya bijli.", "Dher? Bahut kam."])),
  3: lambda: fact("1% SE KAM", ["Sweden ke ghar ke kachre ka 1% se kam landfill tak jaata hai (2016).",
        "Takreeban aadha jala ke ghar garam kiye jaate hain."],
        "Source: Nordic Investment Bank, 'Sweden: waste too valuable to throw away' (2016); EEA", bigsize=230),
  4: lambda: fact("8 LAKH TON", ["Apna kachra kam pada, to Sweden ne doosre deshon se 8 lakh ton kachra mangwaya.",
        "Landfill pe ban: 2002 aur 2005 se."],
        "Source: InsideHook (Nov 2016); European Environment Agency", bigsize=210, label="SHOCK"),
  5: lambda: card("TAMEEZ", SAFFRON, [("GILA ALAG.", WHITE), ("SOOKHA ALAG.", SAFFRON)],
        "Shuruaat ghar se:", "Do dabbe. Bas itna. Baaki system ka kaam."),
  6: lambda: cta([("KACHRA BHI", WHITE), ("KHAZANA HAI.", SAFFRON)], "Agar hum alag karein.",
        "Apne building group mein bhejo."),
 },
 "58-nabalig-gaadi-kanoon": {
  1: lambda: hook([("KANOON", SAFFRON, BG)], [("BACHCHE NE", WHITE), ("GAADI CHALAYI.", WHITE), ("SAZA PAPA KO.", CRIMSON)],
        "Haan, yeh kanoon hai."),
  2: lambda: card("SOCHO", SAFFRON, [("\"BAS GALI", WHITE), ("TAK HI TO", WHITE), ("JAA RAHA HAI.\"", WHITE)],
        "Yahi line", "har haadse se pehle boli jaati hai."),
  3: lambda: fact("RS 25,000", ["Nabalig ne gaadi chalayi: guardian ya maalik doshi. Rs 25,000 fine, 3 saal tak jail.",
        ""], "Source: MV (Amendment) Act 2019, Sec 199A; CarDekho (Jul 2024); Autocar India", bigsize=280, label="KANOON",
        labcol=SAFFRON),
  4: lambda: fact("25 SAAL", ["Gaadi ka registration 12 mahine cancel.", "Aur bachche ko licence 25 saal ki umar tak nahi."],
        "Source: MV (Amendment) Act 2019, Sec 199A; CarDekho (Jul 2024)", bigsize=280, label="AUR"),
  5: lambda: card("TAMEEZ", SAFFRON, [("CHAABI", WHITE), ("APNE PAAS.", SAFFRON)],
        "18 se pehle:", "Cycle, bus, ya papa ke saath. Gaadi nahi."),
  6: lambda: cta([("PYAAR HAI", WHITE), ("TO CHAABI NAHI.", SAFFRON)], "Ek ziddi 'please' se zyada keemti zindagi.",
        "Parents group mein bhejo."),
 },
}

if __name__ == "__main__":
    for slug, slides in POSTS.items():
        d = os.path.join(ROOT, "posts", slug); os.makedirs(d, exist_ok=True)
        CUR["total"] = len(slides)
        for n, f in slides.items():
            CUR["n"] = n
            p = os.path.join(d, f"slide_{n}.png"); f().save(p, optimize=True)
        print(slug, len(slides))
