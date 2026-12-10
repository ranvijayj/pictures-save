#!/usr/bin/env python3
"""Re-render the 11-13 Dec carousels in the 'fresh' style (posts 59-61)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fresh import render, sheet
R = sys.argv[1] if len(sys.argv) > 1 else "."
POSTS = {
 "59-delivery-bhaiya-fresh": ("cream", [
  ("cover", dict(chip="TAMEEZ", head="DELIVERY BHAIYA BHI INSAAN HAIN", sub="4 chhote rules jo sabko pata hone chahiye")),
  ("point", dict(num=1, head="LIFT USE KARNE DO", sub="Lift sabki hai. Seedhi unke liye nahi.")),
  ("point", dict(num=2, head="THANK YOU BOLO", sub="Do second lagte hain. Unka din achha ho jaata hai.")),
  ("point", dict(num=3, head="PAANI PUCHHO", sub="Dhoop ya baarish mein ek glass paani bahut hai.")),
  ("point", dict(num=4, head="DER HUI? CHILLAO MAT", sub="Traffic unka nahi hai.")),
  ("cta", dict(head="SERVICE KE SAATH SAMMAAN", sub="Guard, safai waale, delivery: sab ke liye.", ask="Society group mein bhejo.")),
 ]),
 "60-india-vs-sweden-fresh": ("fresh", [
  ("cover", dict(flags=["IN", "SE"], head="YEH DESH KACHRA IMPORT KARTA HAI", sub="Sach mein. Kyun? Swipe karo.")),
  ("vs", dict(head="EK THAILI KACHRA, DO DESH", left=dict(name="INDIA", flag="IN", points=["Sab mila ke ek thaili", "Khaali plot pe dher", "Ya jala do"]),
              right=dict(name="SWEDEN", flag="SE", color=(0, 106, 167), points=["Ghar pe hi alag", "Recycle hota hai", "Baaki se bijli"]))),
  ("fact", dict(big="1% SE KAM", text="Sweden ke ghar ke kachre ka itna hi landfill tak jaata hai (2016).", src="Nordic Investment Bank; EEA")),
  ("fact", dict(big="8 LAKH TON", text="Apna kachra kam pada, to doosre deshon se mangwaya.", src="InsideHook, 2016; EEA")),
  ("point", dict(chip="TAMEEZ", head="GILA ALAG. SOOKHA ALAG.", sub="Do dabbe. Bas itna. Shuruaat ghar se.")),
  ("cta", dict(head="KACHRA BHI KHAZANA HAI", sub="Agar hum alag karein.", ask="Apne building group mein bhejo.")),
 ]),
 "61-nabalig-gaadi-fresh": ("charcoal", [
  ("cover", dict(chip="KANOON", head="BACHCHE NE GAADI CHALAYI. SAZA PAPA KO.", sub="Haan, yeh kanoon hai.")),
  ("point", dict(theme="cream", chip="SOCHO", head="'BAS GALI TAK HI TO...'", sub="Yahi line har haadse se pehle boli jaati hai.")),
  ("fact", dict(chip="KANOON", big="₹25,000", text="Fine, aur 3 saal tak jail. Nabalig ne gaadi chalayi to guardian ya gaadi ka maalik doshi.", src="Motor Vehicles (Amendment) Act 2019, Sec 199A")),
  ("fact", dict(chip="AUR", big="25 SAAL", text="Tak bachche ko licence nahi. Gaadi ka registration 12 mahine cancel.", src="MV Act Sec 199A")),
  ("point", dict(theme="cream", chip="TAMEEZ", head="CHAABI APNE PAAS", sub="18 se pehle: cycle, bus, ya papa ke saath.")),
  ("cta", dict(head="PYAAR HAI TO CHAABI NAHI", ask="Parents group mein bhejo.")),
 ]),
}
for name, (theme, slides) in POSTS.items():
    ps = render(os.path.join(R, "posts", name), theme, slides)
    sheet(ps, f"/tmp/{name}.png"); print(name)
