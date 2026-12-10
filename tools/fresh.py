#!/usr/bin/env python3
"""'Fresh' carousel renderer (Dec 2026): Canva-like look, free, fully automatic.
Multiple themes (light + dark), Indian tricolour accents, flag chips, rounded cards.
Usage: build a post with slides = [("cover", {...}), ("point", {...}), ...] and call render(post_dir, theme, slides).
"""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
FD = os.environ.get("FONTS", "/home/claude/fonts")
ANTON = f"{FD}/Anton-Regular.ttf"; BOLD = f"{FD}/BarlowCondensed-Bold.ttf"
SEMI = f"{FD}/BarlowCondensed-SemiBold.ttf"; MED = f"{FD}/BarlowCondensed-Medium.ttf"
HANDLE = "@civic.sense.india"
SAFF, GREEN, NAVY, WHITE = (255, 153, 51), (19, 136, 8), (0, 0, 128), (255, 255, 255)

THEMES = {
 # name: bg top, bg bottom, headline, body, accent1, accent2, card, card text
 "cream":    dict(bg=(253, 246, 233), bg2=(247, 234, 210), head=(20, 33, 61), body=(60, 66, 84), a1=(255, 122, 26), a2=GREEN, card=WHITE, ctext=(20, 33, 61), dark=False),
 "fresh":    dict(bg=(255, 255, 255), bg2=(232, 245, 233), head=(13, 59, 38), body=(55, 71, 63), a1=GREEN, a2=(255, 122, 26), card=(243, 250, 244), ctext=(13, 59, 38), dark=False),
 "saffron":  dict(bg=(255, 140, 40), bg2=(240, 95, 20), head=WHITE, body=(255, 243, 230), a1=(20, 33, 61), a2=WHITE, card=(255, 250, 244), ctext=(20, 33, 61), dark=True),
 "navy":     dict(bg=(16, 28, 58), bg2=(8, 15, 34), head=WHITE, body=(205, 214, 235), a1=(255, 153, 51), a2=(90, 200, 110), card=(30, 46, 88), ctext=WHITE, dark=True),
 "charcoal": dict(bg=(30, 30, 32), bg2=(14, 14, 15), head=WHITE, body=(210, 205, 198), a1=(232, 52, 60), a2=(255, 196, 46), card=(46, 46, 50), ctext=WHITE, dark=True),
 "sky":      dict(bg=(230, 243, 255), bg2=(205, 228, 252), head=(12, 42, 92), body=(50, 70, 105), a1=(232, 52, 60), a2=(255, 122, 26), card=WHITE, ctext=(12, 42, 92), dark=False),
}


def F(p, s): return ImageFont.truetype(p, s)


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines


def fit_head(d, text, maxw, maxh, start=170, minsize=70):
    s = start
    while s > minsize:
        f = F(ANTON, s); ls = wrap(d, text, f, maxw)
        if len(ls) * s * 1.08 <= maxh and all(d.textlength(l, font=f) <= maxw for l in ls): return f, ls
        s -= 6
    f = F(ANTON, minsize); return f, wrap(d, text, f, maxw)


def draw_text(d, x, y, lines, font, fill, lh):
    for l in lines:
        d.text((x, y), l, font=font, fill=fill); y += lh
    return y


def bg(t):
    im = Image.new("RGB", (W, H), t["bg"]); px = ImageDraw.Draw(im)
    for yy in range(H):
        k = yy / H; c = tuple(int(t["bg"][i] * (1 - k) + t["bg2"][i] * k) for i in range(3))
        px.line([(0, yy), (W, yy)], fill=c)
    # soft blob
    blob = Image.new("L", (W, H), 0); bd = ImageDraw.Draw(blob)
    bd.ellipse((W - 520, -260, W + 260, 420), fill=70 if not t["dark"] else 40)
    blob = blob.filter(ImageFilter.GaussianBlur(90))
    im.paste(Image.new("RGB", (W, H), t["a1"]), (0, 0), blob)
    return im


def tricolour_bar(d, y=0, h=14):
    third = W // 3
    d.rectangle((0, y, third, y + h), fill=SAFF); d.rectangle((third, y, 2 * third, y + h), fill=WHITE)
    d.rectangle((2 * third, y, W, y + h), fill=GREEN)


def flag(im, x, y, code, w=84):
    h = int(w * 2 / 3); fl = Image.new("RGB", (w, h), WHITE); d = ImageDraw.Draw(fl)
    if code == "IN":
        d.rectangle((0, 0, w, h // 3), fill=SAFF); d.rectangle((0, 2 * h // 3, w, h), fill=GREEN)
        cx, cy, r = w // 2, h // 2, h // 7
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=NAVY, width=2)
        for i in range(24):
            a = i * math.pi / 12; d.line((cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)), fill=NAVY, width=1)
    elif code == "JP":
        r = h // 4; d.ellipse((w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r), fill=(188, 0, 45))
    elif code == "SE":
        d.rectangle((0, 0, w, h), fill=(0, 106, 167)); d.rectangle((int(w * .31), 0, int(w * .44), h), fill=(254, 204, 0))
        d.rectangle((0, int(h * .4), w, int(h * .6)), fill=(254, 204, 0))
    elif code == "DE":
        d.rectangle((0, 0, w, h // 3), fill=(0, 0, 0)); d.rectangle((0, h // 3, w, 2 * h // 3), fill=(221, 0, 0)); d.rectangle((0, 2 * h // 3, w, h), fill=(255, 206, 0))
    elif code == "SG":
        d.rectangle((0, 0, w, h // 2), fill=(239, 51, 64))
    elif code == "RW":
        d.rectangle((0, 0, w, h // 2), fill=(0, 161, 222)); d.rectangle((0, h // 2, w, 3 * h // 4), fill=(250, 210, 1)); d.rectangle((0, 3 * h // 4, w, h), fill=(32, 96, 61))
    elif code == "NL":
        d.rectangle((0, 0, w, h // 3), fill=(174, 28, 40)); d.rectangle((0, 2 * h // 3, w, h), fill=(33, 70, 139))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 8, fill=255)
    sh = Image.new("RGBA", (w + 8, h + 8), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((4, 6, w + 4, h + 6), 8, fill=(0, 0, 0, 50))
    im.paste(sh, (x - 4, y - 4), sh); im.paste(fl, (x, y), m)
    return w, h


def chip(d, x, y, text, fill, fg=WHITE, size=40):
    f = F(BOLD, size); tw_ = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + tw_ + 44, y + size + 22), radius=(size + 22) // 2, fill=fill)
    d.text((x + 22, y + 8), text, font=f, fill=fg)
    return x + tw_ + 44


def frame(im, t, n, total):
    d = ImageDraw.Draw(im)
    tricolour_bar(d, 0, 12)
    f = F(BOLD, 34); d.text((70, H - 82), HANDLE, font=f, fill=t["head"])
    pg = f"{n}/{total}"; d.text((W - 70 - d.textlength(pg, font=f), H - 82), pg, font=f, fill=t["body"])
    wm = "CIVIC SENSE INDIA"; f2 = F(BOLD, 30)
    d.text((W - 70 - d.textlength(wm, font=f2), 46), wm, font=f2, fill=t["a1"])
    return d


def s_cover(t, n, tot, o):
    im = bg(t); d = frame(im, t, n, tot); y = 150
    if o.get("flags"):
        x = 70
        for i, c in enumerate(o["flags"]):
            fw, _ = flag(im, x, y, c); x += fw + 18
            if i == 0 and len(o["flags"]) > 1:
                d.text((x, y + 6), "vs", font=F(BOLD, 44), fill=t["body"]); x += 60
        y += 100
    elif o.get("chip"):
        chip(d, 70, y, o["chip"], t["a1"], WHITE if not t["dark"] or t["a1"] != WHITE else t["bg"]); y += 110
    f, ls = fit_head(d, o["head"], W - 140, 640, 180)
    y = draw_text(d, 70, y + 20, ls, f, t["head"], int(f.size * 1.06))
    d.rounded_rectangle((70, y + 45, 230, y + 59), 7, fill=t["a1"])
    if o.get("sub"):
        fs = F(SEMI, 64); y = draw_text(d, 70, y + 100, wrap(d, o["sub"], fs, W - 140), fs, t["body"], 70)
    sw = "SWIPE  ›"; fsw = F(BOLD, 40); d.text((W - 70 - d.textlength(sw, font=fsw), H - 170), sw, font=fsw, fill=t["a1"])
    return im


def s_point(t, n, tot, o):
    im = bg(t); d = frame(im, t, n, tot); y = 240
    if o.get("num"):
        r = 70; d.ellipse((70, y, 70 + 2 * r, y + 2 * r), fill=t["a1"])
        fn = F(ANTON, 90); s = str(o["num"]); d.text((70 + r - d.textlength(s, font=fn) / 2, y + 12), s, font=fn, fill=WHITE); y += 2 * r + 50
    elif o.get("chip"):
        chip(d, 70, y, o["chip"], t["a2"] if o.get("alt") else t["a1"]); y += 110
    f, ls = fit_head(d, o["head"], W - 140, 520, 150)
    y = draw_text(d, 70, y, ls, f, t["head"], int(f.size * 1.06))
    if o.get("sub"):
        fs = F(SEMI, 64); lines = wrap(d, o["sub"], fs, W - 220); hh = len(lines) * 76 + 80
        d.rounded_rectangle((70, y + 70, W - 70, y + 70 + hh), 28, fill=t["card"])
        d.rounded_rectangle((70, y + 70, 84, y + 70 + hh), 7, fill=t["a1"])
        draw_text(d, 120, y + 108, lines, fs, t["ctext"], 76)
    return im


def s_fact(t, n, tot, o):
    im = bg(t); d = frame(im, t, n, tot)
    chip(d, 70, 230, o.get("chip", "SACH"), t["a2"] if not t["dark"] else t["a1"])
    f, ls = fit_head(d, o["big"], W - 140, 420, 260, 110)
    y = draw_text(d, 70, 350, ls, f, t["a1"], int(f.size * 1.02))
    fs = F(SEMI, 66); y = draw_text(d, 70, y + 60, wrap(d, o["text"], fs, W - 140), fs, t["head"], 78)
    if o.get("src"):
        fsr = F(MED, 32); draw_text(d, 70, H - 190, wrap(d, "Source: " + o["src"], fsr, W - 140), fsr, t["body"], 38)
    return im


def s_vs(t, n, tot, o):
    im = bg(t); d = frame(im, t, n, tot)
    f, ls = fit_head(d, o["head"], W - 140, 260, 120)
    y = draw_text(d, 70, 150, ls, f, t["head"], int(f.size * 1.06)) + 40
    cw = (W - 140 - 30) // 2; ch = H - y - 150
    for i, side in enumerate((o["left"], o["right"])):
        x = 70 + i * (cw + 30); col = side.get("color", t["a1"] if i == 0 else t["a2"])
        d.rounded_rectangle((x, y, x + cw, y + ch), 30, fill=t["card"])
        d.rounded_rectangle((x, y, x + cw, y + 18), 9, fill=col)
        fx = x + 30
        if side.get("flag"):
            fw, _ = flag(im, fx, y + 50, side["flag"], 72); fx += fw + 16
        d.text((fx, y + 46), side["name"], font=F(ANTON, 62), fill=col)
        yy = y + 160; fs = F(SEMI, 48)
        for p in side["points"]:
            d.ellipse((x + 30, yy + 18, x + 44, yy + 32), fill=col)
            yy = draw_text(d, x + 62, yy, wrap(d, p, fs, cw - 90), fs, t["ctext"], 56) + 26
    return im


def s_cta(t, n, tot, o):
    im = bg(t); d = frame(im, t, n, tot)
    flag(im, 70, 170, "IN", 110)
    f, ls = fit_head(d, o["head"], W - 140, 520, 170)
    y = draw_text(d, 70, 340, ls, f, t["head"], int(f.size * 1.06))
    fs = F(SEMI, 60)
    if o.get("sub"): y = draw_text(d, 70, y + 40, wrap(d, o["sub"], fs, W - 140), fs, t["body"], 66)
    y = max(y + 80, 960)
    d.rounded_rectangle((70, y, W - 70, y + 190), 34, fill=t["a1"])
    d.text((110, y + 26), "SAVE  •  SHARE", font=F(ANTON, 60), fill=WHITE)
    fa = F(SEMI, 44); d.text((110, y + 112), wrap(d, o.get("ask", "Dost ko bhejo."), fa, W - 220)[0], font=fa, fill=WHITE)
    return im


KINDS = dict(cover=s_cover, point=s_point, fact=s_fact, vs=s_vs, cta=s_cta)


def render(out_dir, theme, slides):
    os.makedirs(out_dir, exist_ok=True); t = THEMES[theme]; paths = []
    for i, (k, o) in enumerate(slides, 1):
        tt = THEMES[o["theme"]] if o.get("theme") else t
        p = os.path.join(out_dir, f"slide_{i}.png"); KINDS[k](tt, i, len(slides), o).save(p); paths.append(p)
    return paths


def sheet(paths, out):
    ims = [Image.open(p).resize((324, 405)) for p in paths]
    s = Image.new("RGB", (324 * len(ims), 405), WHITE)
    for i, im in enumerate(ims): s.paste(im, (324 * i, 0))
    s.save(out)
