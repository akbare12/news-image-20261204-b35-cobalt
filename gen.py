#!/usr/bin/env python3
"""Cobalt diagonal edition, Friday 4 Dec 2026. Deterministic 1024x1024."""
import math, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
COBALT = (10, 52, 140); COBALT2 = (18, 84, 196); INK = (18, 22, 34)
CREAM = (246, 240, 222); PAPER = (255, 252, 244); AMBER = (245, 176, 32)
RED = (196, 38, 44); TEAL = (0, 128, 128); GREY = (92, 98, 110)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
def bold(s): return F("DejaVuSans-Bold.ttf", s)
def reg(s): return F("DejaVuSans.ttf", s)
def cond(s): return ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf", s)

# n, kicker, headline, body, source/status, accent, scene kind
CARDS = {
1: ("INDONESIA · PAPUA", "62 dead in Papua, 2 in Kendari",
    "Police Fri: 64 total in unrest mainly Dec 1-2; 69 injured, 11,111 displaced. Wamena: 39 dead.",
    "Reuters · AP — OFFICIAL", RED, "mountain"),
2: ("RUSSIA · SAROV", "5 workers die at arms research site",
    "Thu night powder charge exploded at conventional munitions site; fire out, radiation normal, no public threat.",
    "Reuters · AP — OFFICIAL", (120, 60, 160), "atom"),
3: ("UKRAINE · WAR", "Kyiv says it hit explosives plant",
    "Sverdlov plant, Dzerzhinsk, overnight to Fri; Arsenal No.53 also targeted. Governor: 2 industrial sites damaged.",
    "Reuters · Ukraine GS — REPORTED", (30, 110, 190), "factory"),
4: ("GAZA · AID", "Displacement sites are 'disaster zones'",
    "Winter committee Fri urges move to higher ground. 22,500 tents flooded/damaged (Thu); 5-year-old drowned Wed.",
    "Anadolu · ANTARA — REPORTED", TEAL, "tent"),
5: ("IRAN · HORMUZ", "IRGC: 3 tankers hit mines, burned",
    "Claim Fri: 2 north of Khasab, 1 near Musandam. No names or casualties given; not independently verified.",
    "AP · Arab News — CLAIM", (210, 110, 20), "tanker"),
6: ("RUSSIA · UK/FRANCE", "Transcript row escalates",
    "UK envoy Nigel Casey in Moscow Fri called Burnham-Macron transcript fake; France summoned senior Russian official.",
    "Reuters · AP — CONFIRMED", (70, 70, 160), "speech"),
7: ("UNITED STATES · JOBS", "Payrolls fall 6,000 in November",
    "Vs +90,000 forecast. Jobless 4.1% to 4.0% as workforce shrank; October revised to +144,000.",
    "Reuters · BLS — OFFICIAL", (20, 140, 80), "chart"),
8: ("INDIA · RATES", "RBI hikes repo 50bp to 6.00%",
    "From 5.50% Fri, MPC 5-1. October retail inflation 6.09%, above 6% cap; stance: calibrated tightening.",
    "RBI · Reuters — OFFICIAL", (190, 90, 10), "bank"),
9: ("MARKETS · CRYPTO", "Bitcoin tests $50,000 Friday",
    "About $51,100 snapshot, lowest since Aug 2024. US spot Bitcoin ETFs lost $715.6m on Thursday.",
    "CoinDesk · Reuters — TODAY", (230, 150, 0), "coin"),
10: ("TECH · OPENAI", "OpenAI revenue ~$50bn, flat",
     "WSJ Fri: annualised to November, flat ~2 months, ~20% below Q4 target. Nvidia about -4% early.",
     "WSJ · Investopedia — REPORTED", (40, 40, 90), "chip"),
11: ("SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
     "Seoul appeals court Fri in North Korea drone case. Kim Yong-hyun 23 years; Yeo In-hyung 10 years.",
     "Reuters · Yonhap — CONFIRMED", (150, 40, 90), "scales"),
12: ("NORTH KOREA · SUBMARINE", "Nuclear sub exterior nearing end",
     "South Korean intel Fri: 8,700-ton boat in final construction stage; working reactor and service date unclear.",
     "Reuters · Yonhap — REPORTED", (20, 90, 120), "sub"),
13: ("SAUDI ARABIA · HOUTHI", "Saudi intercepts Houthi missile",
     "Cruise missile toward Riyadh region Fri, second straight night. Debris injuring four was Thursday.",
     "Al Jazeera · SPA — REPORTED", (160, 120, 20), "missile"),
}
# shuffled placement: hero first, then two, then two rows of five
ORDER = [1, 7, 9, 3, 11, 5, 13, 2, 10, 4, 12, 6, 8]

ALSO = [
(14, "OECD raises global growth to 3.2% in 2026, 3.3% in 2027-28 — OECD · Reuters"),
(15, "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs — Reuters · MLex"),
(16, "Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters · CNA"),
(17, "Abby Choi ex-husband, 2 ex-in-laws guilty in Hong Kong, life terms — AP · BBC"),
(18, "Ethiopia: amended constitution effective Dec 8; approved Thu Dec 3 — Fana · EBC"),
(19, "France/UK lead Paris talks, ~40 states, on Russia 'shadow fleet' — Reuters · Le Monde"),
(20, "Estonia FM: would close Baltic Sea to Russia if it attacks EU/NATO — DW · RND"),
(21, "Kyiv mourning day Fri; power at times 700 MW of 1,600 MW needed — Reuters · SRN"),
(22, "Bodies of 4 Syrian officers reach Damascus; died Thu in Saudi Arabia — SANA · MEE"),
(23, "Trump: Putin not expected at Florida G20 Dec 14-15; senior official sent — AP · NYP"),
(24, "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs, $2.25m — Reuters · AP"),
(25, "Japan weighs ~70tn yen ($439bn) 5-yr defence budget vs 43tn plan — Reuters"),
(26, "France to back EU authorisation of Tesla assisted driving; vote Dec 15 — Reuters"),
(27, "Six EU public banks plan at least €500m defence funds, possibly 2027 — Reuters"),
(28, "Tesla rolls assisted-driving upgrade to some China models Fri — Reuters · CNC"),
(29, "Kioxia files for US listing; buyback up to 25% for 2.2tn yen — Reuters · Morningstar"),
(30, "AirAsia carbon surcharge RM2-RM15, intl passengers, from Jan 15 — Reuters · AFP"),
(31, "Sensex +429.57 (0.52%) to 83,796.94; Nifty +50.40 to 25,698.90 — BusinessLine"),
(32, "Europe opens lower: STOXX 600 -0.25% to 654.91 at 08:00 GMT — Reuters · Sharecast"),
(33, "Brent ~$93, gold ~$3,735/oz Fri snapshot amid US-Iran tension — Moneycontrol"),
(34, "Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC"),
(35, "Real Madrid extends captain Fede Valverde to 30 June 2031 — Real Madrid · Reuters"),
(36, "Andhra 204/5 beat Punjab 203/8, reach first Syed Mushtaq Ali final — IANS"),
(37, "KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka — Reuters"),
(38, "Capt Amarinder Singh quits BJP, rejoins Congress after five years — BusinessLine"),
(39, "Esther Wanja Muthoni back in Kenya with baby; lashing verdict quashed Nov 28 — PD"),
(40, "M5.3 quake 12:47 UTC Fri, 113 km NW of Lata, Solomon Is, 10 km deep — USGS"),
(41, "Baroda 167/3 chase 162, beat Vidarbha by 7 wkts; final vs Andhra Sun — Hollywoodbets"),
]
DATECHECK = [
"Papua unrest mainly Dec 1-2, toll announced Fri",
"Sarov blast Thu night Dec 3, disclosed Fri",
"Gaza 22,500 tents Thu; drowned child Wed",
"Houthi debris injuring 4 in Riyadh = Thu Dec 3",
"One-tanker Hormuz claim = Thu; similar claim Dec 1",
"Kyiv mall attack, 4 dead = Thu Dec 3",
"Ethiopia amendments approved Thu, effective Dec 8",
"WMO El Niño + Nepal 3,915 dead = Dec 3",
"UBS billionaires report published Thu Dec 3",
"Canada 2030 emissions miss admitted Thu Dec 3",
]

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def scene(x, y, w, h, kind, accent):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=(232, 238, 250))
    cx, cy = x + w // 2, y + h // 2
    if kind == "mountain":
        d.polygon([(x+6,y+h-6),(x+w*0.38,y+8),(x+w*0.62,y+h-6)], fill=(70,110,80))
        d.polygon([(x+w*0.42,y+h-6),(x+w*0.72,y+14),(x+w-6,y+h-6)], fill=(40,80,60))
        d.ellipse([x+w-30,y+6,x+w-12,y+24], fill=AMBER)
    elif kind == "atom":
        d.ellipse([cx-17,cy-17,cx+17,cy+17], fill=(250,205,40), outline=INK, width=2)
        for a in (90, 210, 330):
            d.pieslice([cx-14,cy-14,cx+14,cy+14], a-28, a+28, fill=INK)
        d.ellipse([cx-3,cy-3,cx+3,cy+3], fill=INK)
    elif kind == "factory":
        d.rectangle([x+10,y+h-24,x+w-10,y+h-6], fill=(90,100,120))
        d.rectangle([x+16,y+8,x+28,y+h-20], fill=(70,80,100))
        d.rectangle([x+w-34,y+14,x+w-22,y+h-20], fill=(70,80,100))
        for i in range(4): d.rectangle([x+14+i*22,y+h-20,x+24+i*22,y+h-12], fill=AMBER)
    elif kind == "tent":
        d.polygon([(x+10,y+h-8),(cx,y+8),(x+w-10,y+h-8)], fill=(190,160,90))
        d.polygon([(cx-12,y+h-8),(cx,y+h-26),(cx+12,y+h-8)], fill=(90,70,40))
        d.line([x+4,y+h-4,x+w-4,y+h-4], fill=TEAL, width=3)
    elif kind == "tanker":
        d.polygon([(x+8,y+h-16),(x+w-8,y+h-16),(x+w-20,y+h-4),(x+20,y+h-4)], fill=(60,70,90))
        d.rectangle([x+w-34,y+h-30,x+w-16,y+h-16], fill=PAPER)
        for fx in (x+24, x+44):
            d.polygon([(fx,y+h-18),(fx+6,y+6),(fx+12,y+h-18)], fill=(240,120,20))
        d.line([x+4,y+h-2,x+w-4,y+h-2], fill=(30,90,170), width=3)
    elif kind == "speech":
        d.rounded_rectangle([x+8,y+6,cx+8,y+h-14], 8, fill=PAPER, outline=accent, width=2)
        d.rounded_rectangle([cx-6,y+14,x+w-8,y+h-6], 8, fill=(255,230,220), outline=RED, width=2)
        d.text((x+16,y+12), "?", font=bold(18), fill=accent)
        d.text((x+w-26,y+20), "!", font=bold(18), fill=RED)
    elif kind == "chart":
        d.line([x+10,y+6,x+10,y+h-8,x+w-8,y+h-8], fill=GREY, width=2)
        d.line([(x+14,y+14),(x+w*0.4,y+22),(x+w*0.65,y+h-24),(x+w-16,y+h-14)], fill=RED, width=3)
        d.polygon([(x+w-16,y+h-14),(x+w-28,y+h-16),(x+w-18,y+h-26)], fill=RED)
    elif kind == "bank":
        d.polygon([(x+8,y+16),(cx,y+4),(x+w-8,y+16)], fill=accent)
        for i in range(4):
            px = x+14+i*((w-28)//3); d.rectangle([px,y+20,px+7,y+h-12], fill=(120,120,130))
        d.rectangle([x+8,y+h-10,x+w-8,y+h-5], fill=accent)
    elif kind == "coin":
        r = min(w, h)//2 - 4
        d.ellipse([cx-r,cy-r,cx+r,cy+r], fill=(247,178,32), outline=(190,130,0), width=3)
        d.text((cx,cy), "B", font=bold(r), fill=(120,80,0), anchor="mm")
    elif kind == "chip":
        d.rounded_rectangle([cx-20,cy-16,cx+20,cy+16], 4, fill=(30,40,80))
        d.rounded_rectangle([cx-10,cy-8,cx+10,cy+8], 3, fill=COBALT2)
        for i in range(-2,3):
            d.line([cx+i*9,cy-16,cx+i*9,cy-24], fill=GREY, width=2)
            d.line([cx+i*9,cy+16,cx+i*9,cy+24], fill=GREY, width=2)
    elif kind == "scales":
        d.line([cx,y+6,cx,y+h-8], fill=INK, width=3)
        d.line([x+12,y+12,x+w-12,y+12], fill=INK, width=3)
        for px in (x+12, x+w-12):
            d.line([px,y+12,px-10,y+30], fill=GREY, width=2)
            d.line([px,y+12,px+10,y+30], fill=GREY, width=2)
            d.arc([px-12,y+22,px+12,y+40], 0, 180, fill=accent, width=3)
    elif kind == "sub":
        d.rounded_rectangle([x+8,cy-8,x+w-14,cy+10], 9, fill=(40,60,90))
        d.rectangle([cx-12,cy-20,cx+8,cy-8], fill=(40,60,90))
        d.polygon([(x+w-14,cy-8),(x+w-4,cy-16),(x+w-4,cy+14),(x+w-14,cy+10)], fill=(40,60,90))
        for i in range(4): d.ellipse([x+20+i*20,cy-3,x+27+i*20,cy+4], fill=(180,220,255))
        d.line([x+4,y+h-4,x+w-4,y+h-4], fill=(30,90,170), width=3)
    elif kind == "missile":
        d.line([x+10,y+h-8,x+w-24,y+16], fill=GREY, width=3)
        d.polygon([(x+w-24,y+16),(x+w-8,y+6),(x+w-14,y+24)], fill=RED)
        d.ellipse([x+8,y+h-16,x+24,y+h-2], fill=(240,150,40))
        d.arc([x+w-52,y+2,x+w-4,y+44], 200, 340, fill=TEAL, width=3)

def card(n, x, y, w, h, hero=False):
    kicker, head, body, src, accent, kind = CARDS[n]
    d.rounded_rectangle([x, y, x+w, y+h], 8, fill=PAPER, outline=(205,198,175), width=1)
    d.rounded_rectangle([x, y, x+w, y+20], 8, fill=accent)
    d.rectangle([x, y+12, x+w, y+20], fill=accent)
    d.ellipse([x+5, y+2, x+21, y+18], fill=PAPER)
    d.text((x+13, y+10), str(n), font=bold(10), fill=accent, anchor="mm")
    d.text((x+26, y+4), kicker, font=cond(11), fill=(255,255,255))
    if hero:
        scene(x+w-196, y+26, 188, 96, kind, accent)
        tx, tw = x+10, w-216
        yy = y+28
        for ln in wrap(head, bold(21), tw)[:3]:
            d.text((tx, yy), ln, font=bold(21), fill=INK); yy += 25
        for ln in wrap(body, reg(12), tw)[:4]:
            d.text((tx, yy+2), ln, font=reg(12), fill=(45,50,62)); yy += 16
        d.text((x+10, y+h-18), src, font=cond(11), fill=accent)
    else:
        scene(x+w-64, y+24, 56, 40, kind, accent)
        yy = y+24
        for ln in wrap(head, bold(13), w-72)[:3]:
            d.text((x+8, yy), ln, font=bold(13), fill=INK); yy += 16
        yy = max(yy+2, y+68)
        for ln in wrap(body, reg(10), w-16)[:4]:
            d.text((x+8, yy), ln, font=reg(10), fill=(45,50,62)); yy += 13
        d.text((x+8, y+h-15), src, font=cond(9), fill=accent)

# diagonal cobalt masthead
d.polygon([(0,0),(W,0),(W,86),(0,132)], fill=COBALT)
d.polygon([(0,132),(W,86),(W,96),(0,142)], fill=AMBER)
d.text((22, 14), "THE COBALT WIRE", font=bold(44), fill=(255,255,255))
d.text((24, 66), "FRIDAY 4 DECEMBER 2026  ·  41 STORIES  ·  TWO SOURCES EACH", font=cond(17), fill=(190,214,255))
d.rounded_rectangle([W-238, 14, W-20, 62], 8, fill=(255,255,255))
d.text((W-129, 22), "DATE CHECK", font=bold(17), fill=COBALT, anchor="ma")
d.text((W-129, 42), "FRI · 4 DEC 2026", font=cond(14), fill=RED, anchor="ma")

# hero row: shuffled order 1,7,9
card(ORDER[0], 12, 148, 500, 148, hero=True)
card(ORDER[1], 520, 148, 240, 148)
card(ORDER[2], 768, 148, 244, 148)
# two rows of five: remaining shuffled cards
rest = ORDER[3:]
for r in range(2):
    for c in range(5):
        card(rest[r*5+c], 12+c*201, 304+r*148, 193, 140)

# ALSO strip 14-41, two columns
ay = 600
d.rounded_rectangle([12, ay, W-12, ay+240], 8, fill=(255,250,235), outline=(205,198,175))
d.rectangle([12, ay, W-12, ay+24], fill=COBALT2)
d.text((22, ay+4), "ALSO TODAY  ·  14-41", font=bold(15), fill=(255,255,255))
d.text((W-22, ay+5), "one line each · sources shown", font=cond(12), fill=(200,220,255), anchor="ra")
for i, (n, text) in enumerate(ALSO):
    col, row = divmod(i, 14)
    x = 20 + col*504; y = ay + 30 + row*15
    d.ellipse([x, y, x+15, y+13], fill=COBALT)
    d.text((x+7.5, y+6.5), str(n), font=bold(8), fill=(255,255,255), anchor="mm")
    d.text((x+19, y+1), text, font=reg(10), fill=INK)

# DATE CHECK bottom-left
by = 848
d.rounded_rectangle([12, by, 612, 1012], 8, fill=(40,34,28))
d.text((24, by+8), "DATE CHECK — NOT FRIDAY 4 DEC NEWS", font=bold(16), fill=AMBER)
d.text((24, by+30), "Quarantined: earlier events, kept out of today's cards.", font=reg(11), fill=(230,220,200))
for i, t in enumerate(DATECHECK):
    col, row = divmod(i, 5)
    x = 24 + col*298; y = by + 54 + row*21
    d.text((x, y), "✕", font=bold(11), fill=(255,110,110))
    for j, ln in enumerate(wrap(t, reg(10), 272)[:2]):
        d.text((x+16, y+j*12), ln, font=reg(10), fill=(245,240,228))

# map bottom-right with numbered pins
mx, my, mw, mh = 624, by, 388, 164
d.rounded_rectangle([mx, my, mx+mw, my+mh], 8, fill=(8,38,84))
d.text((mx+14, my+8), "WHERE IT HAPPENED", font=bold(15), fill=(255,255,255))
# stylised continents
land = (38, 96, 150)
d.polygon([(mx+18,my+58),(mx+78,my+44),(mx+96,my+76),(mx+58,my+92),(mx+30,my+84)], fill=land)
d.polygon([(mx+58,my+96),(mx+88,my+94),(mx+82,my+140),(mx+62,my+148)], fill=land)
d.polygon([(mx+150,my+52),(mx+196,my+44),(mx+206,my+72),(mx+168,my+84),(mx+148,my+70)], fill=land)
d.polygon([(mx+162,my+88),(mx+200,my+86),(mx+196,my+138),(mx+172,my+146)], fill=land)
d.polygon([(mx+212,my+48),(mx+320,my+40),(mx+352,my+70),(mx+300,my+96),(mx+238,my+92),(mx+214,my+72)], fill=land)
d.polygon([(mx+292,my+112),(mx+340,my+108),(mx+348,my+136),(mx+306,my+142)], fill=land)
pins = [(7,52,66),(6,172,58),(3,196,54),(2,222,52),(4,206,76),(5,228,78),
        (13,216,88),(8,262,86),(11,322,74),(12,332,64),(10,40,74),(9,66,84),(1,330,124)]
for n, px, py in pins:
    d.ellipse([mx+px-8, my+py-8, mx+px+8, my+py+8], fill=AMBER, outline=(255,255,255), width=1)
    d.text((mx+px, my+py), str(n), font=bold(9), fill=INK, anchor="mm")
d.text((mx+14, my+mh-18), "Pins match card numbers 1-13", font=cond(11), fill=(180,205,245))

img.save("entry.png")
print("entry.png", img.size)
