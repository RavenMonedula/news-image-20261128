"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Fresh build for make.fun news-image-20261128. Layout follows the winning
front-page formula the user asked me to study: masthead, giant date, red
lede, stat band, region chips, UTC timeline, 3 large heroes, 10 mediums
with busy flat-illustration scenes, an ALSO list of 22 more stories, a
world map with numbered pins, a DATE CHECK box and a HOW SURE legend.
All headlines, bodies and scenes are written and drawn here, in my own
words; the facts are the day's wire news (AP, Reuters, AFP, BBC, NPR).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (244, 239, 228)
CARD = (255, 253, 246)
INK = (26, 26, 26)
NAVY = (31, 42, 68)
NAVY2 = (43, 58, 92)
RED = (164, 31, 31)
GOLD = (217, 165, 33)
GOLD_DK = (120, 84, 8)
CREAM_LINE = (216, 210, 192)
GREY = (110, 106, 96)

MARK = {
    "OFFICIAL": (31, 78, 121),
    "CONFIRMED": (46, 125, 50),
    "REPORTED": (176, 124, 22),
    "CLAIM": (183, 28, 28),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 56)
F_LEDE = font("DejaVuSerif.ttf", 19)
F_STAT = font("DejaVuSans-Bold.ttf", 30)
F_STAT_LBL = font("DejaVuSans.ttf", 11)
F_CHIP = font("DejaVuSans-Bold.ttf", 10)
F_UTC = font("DejaVuSans.ttf", 12)
F_CAT = font("DejaVuSans-Bold.ttf", 11)
F_HEAD_H = font("DejaVuSerif-Bold.ttf", 20)
F_BODY_H = font("DejaVuSans.ttf", 12)
F_HEAD_M = font("DejaVuSerif-Bold.ttf", 15)
F_BODY_M = font("DejaVuSans.ttf", 11)
F_SRC = font("DejaVuSans.ttf", 10)
F_MARK = font("DejaVuSans-Bold.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 12)
F_ALSO = font("DejaVuSans.ttf", 9)
F_ALSO_H = font("DejaVuSans-Bold.ttf", 12)
F_NUM = font("DejaVuSans-Bold.ttf", 13)
F_SMALL = font("DejaVuSans.ttf", 10)
F_DC = font("DejaVuSans.ttf", 11)
F_DC_H = font("DejaVuSans-Bold.ttf", 12)


def wrap(drw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if drw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rrect(drw, box, rad, fill=None, outline=None, width=1):
    drw.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def chip(drw, x, y, text, fnt, bg, fg=(255, 255, 255), pad=5, h=16):
    w = int(drw.textlength(text, font=fnt)) + pad * 2
    rrect(drw, [x, y, x + w, y + h], 3, fill=bg)
    drw.text((x + pad, y + 2), text, font=fnt, fill=fg)
    return w


def mark_chip(drw, x, y, mark):
    return chip(drw, x, y, mark, F_MARK, MARK[mark])


def mark_chip_right(drw, right_x, y, mark):
    w = int(drw.textlength(mark, font=F_MARK)) + 10
    return chip(drw, right_x - w, y, mark, F_MARK, MARK[mark])


def gold_tag(drw, x, y, text):
    return chip(drw, x, y, text, F_TAG, GOLD, fg=(31, 31, 31), pad=6, h=18)


def red_badge(drw, cx, cy, num, r=11):
    drw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    t = str(num)
    tw = drw.textlength(t, font=F_NUM)
    drw.text((cx - tw / 2, cy - 8), t, font=F_NUM, fill=(255, 255, 255))


def burst(drw, cx, cy, r, colour):
    pts = []
    import math
    for i in range(12):
        ang = i * math.pi / 6
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    drw.polygon(pts, fill=colour)


# ---------------------------------------------------------------- stories
# heroes: 1-3. fields: n, place, cat, head, body, src, mark, tag, scene
HEROES = [
    dict(n=1, place="KUNAR", cat="DISASTER",
         head="Blast beside Afghan school kills 10",
         body="A depot blast beside a school in Asadabad kills 10 and hurts 110, most of them children.",
         src="AP · NPR", mark="OFFICIAL", tag="10 DEAD · 110 HURT", scene="kunar"),
    dict(n=2, place="TAIPEI", cat="ELECTION",
         head="Taiwan's ruling party gains; KMT holds Taipei",
         body="KMT keeps Taipei, New Taipei and Taoyuan; Chiang Wan-an wins again. DPP takes 10 of 22 seats.",
         src="REUTERS", mark="CONFIRMED", tag="KMT 11 · DPP 10", scene="taipei"),
    dict(n=3, place="KYIV", cat="WAR",
         head="Russia says it downed 1,246 drones in a night",
         body="Moscow claims a near-record 1,246 drones downed overnight, 400+ aimed at the capital.",
         src="AP · REUTERS", mark="CLAIM", tag="1,246 DOWNED — CLAIM", scene="kyiv"),
]

MEDIUMS = [
    dict(n=4, place="MOE BYE", cat="WAR",
         head="Wedding strike kills 21, five children",
         body="A jet hits a house readying for a wedding near Moe Bye. A second bomb falls.",
         src="BBC · AFP", mark="REPORTED", tag="21 KILLED", scene="wedding"),
    dict(n=5, place="MELBOURNE", cat="ELECTION",
         head="Labor swept out after 12 years in Victoria",
         body="A Coalition landslide ends 12 years of Labor rule. Jess Wilson, 36, is the first woman premier.",
         src="ABC · REUTERS", mark="CONFIRMED", tag="49+ SEATS", scene="victoria"),
    dict(n=6, place="NEW YORK", cat="BUSINESS",
         head="Black Friday online spend hits record",
         body="US shoppers spend a record $13.1bn online on Black Friday, up 11.1% on last year.",
         src="REUTERS", mark="OFFICIAL", tag="$13.1BN", scene="blackfriday"),
    dict(n=7, place="CRETE", cat="MIGRATION",
         head="Greece rescues 1,000 off Crete",
         body="Two dead, 41 rescued off Gavdos; about 1,000 people come ashore.",
         src="REUTERS", mark="OFFICIAL", tag="~1,000 RESCUED", scene="crete"),
    dict(n=8, place="FALKLANDS", cat="LAW",
         head="Tribunal rejects Argentina oil bid",
         body="Judges vote 18-3 to let UK drilling go ahead off the Sea Lion field.",
         src="REUTERS", mark="OFFICIAL", tag="TRIBUNAL 18-3", scene="falklands"),
    dict(n=9, place="RIYADH", cat="WAR",
         head="Saudi intercepts Houthi missile",
         body="A cruise missile is destroyed in the air; strikes on Sanaa wound at least 15.",
         src="AP · AFP", mark="REPORTED", tag="4 DOWNED", scene="riyadh"),
    dict(n=10, place="GAZA CITY", cat="WAR",
         head="Israeli strike kills two near Gaza clinic",
         body="Two MSF staff are killed in a strike near a clinic in Gaza City. MSF says the clinic was marked.",
         src="AP", mark="REPORTED", tag="MSF CLINIC HIT", scene="gaza"),
    dict(n=11, place="NEW YORK", cat="CULTURE",
         head="Macy's 100th parade marches at last",
         body="The 100th parade steps off on Saturday after a storm delay, a first in its history.",
         src="AP", mark="CONFIRMED", tag="100TH PARADE", scene="macys"),
    dict(n=12, place="ENTEBBE", cat="HEALTH",
         head="Uganda starts Africa Ebola trial",
         body="The trial targets Bundibugyo Ebola, which has no licensed vaccine.",
         src="AL JAZEERA", mark="OFFICIAL", tag="FIRST mRNA TRIAL", scene="ebola"),
    dict(n=13, place="LONDON", cat="RUGBY",
         head="All Blacks beat England 26-8",
         body="New Zealand win in London and finish third in the Nations series. England's record home defeat.",
         src="AP", mark="CONFIRMED", tag="26-8", scene="rugby"),
]

# also: 14-35. (n, place, text, source)
ALSO = [
    (14, "Los Angeles", "LA shaken by biggest quake since 2014", "M5.0 off Manhattan Beach, widely felt, no serious injuries", "USGS"),
    (15, "Kamchatka", "M6.7 quake, no damage reported", "Deep quake shakes the peninsula; no tsunami warning", "USGS"),
    (16, "Tiangong", "Crews hand over in orbit", "Pakistan's Zeeshan Ali due home in days", "Xinhua"),
    (17, "Gulf of Aden", "Gunmen board ship, then leave", "Armed men board a cargo ship, then depart", "UKMTO"),
    (18, "Canary Islands", "Migrant boat tragedy: 14 dead", "Fourteen die, more than 80 survive the crossing", "Reuters"),
    (19, "Mexico City", "Albanese lands in Mexico City", "The UN envoy is freed after two nights held at the airport", "Reuters"),
    (20, "Islamabad", "Pakistan, Saudi, Türkiye talk Mecca pact", "Three states discuss putting the defence pact into action", "Reuters"),
    (21, "Gulf of Oman", "US disables Iran blockade runner", "A merchant ship defying the blockade is stopped", "US CENTCOM"),
    (22, "Markets", "Brent closes Friday at $95.44", "Down $1.13 on the day, up about 3% on the week; OPEC+ meets Sunday", "Reuters"),
    (23, "Taiwan", "Nuclear referendum passes", "Voters back ending the nuclear-free policy: 7.43m yes", "CNA"),
    (24, "Novoshakhtinsk", "Kyiv says refinery hit", "Ukraine says it struck the refinery overnight", "Al Jazeera"),
    (25, "Tirana", "Student protest turns violent", "Thousands march; police use water cannon", "Reuters"),
    (26, "Stockholm", "Saab's €450m Ukraine radars", "Sweden orders air-defence radars for Kyiv", "Reuters"),
    (27, "Brussels", "EU delays hybrid CO2 rule", "Carmakers get more time on the emissions target", "Reuters"),
    (28, "South Africa", "State funeral for Mlambo-Ngcuka", "First woman deputy president is buried", "Presidency"),
    (29, "Manchester", "Brentford win 4-0 at United", "Visitors run riot at Old Trafford", "Reuters"),
    (30, "Dili", "Timor-Leste marks 51 years", "The country celebrates 51 years of independence", "Presidency"),
    (31, "Texas", "Canada reach Women's World Cup", "Canada qualify for the 2027 finals", "AP"),
    (32, "Washington", "Trump calls storm 'Act of God'", "The president on the Thanksgiving storm", "WUTV"),
    (33, "Piura", "Rivers burst in Peru and Ecuador", "Floods force people from their homes", "AP"),
    (34, "Tabasco", "3 Pemex platforms sail", "The platforms head out to the Gulf fields", "Presidencia"),
    (35, "Lagos", "Senator Adebulu dies at 56", "The senator dies after a short illness", "BusinessDay"),
]

STATS = [
    ("10", "dead in Kunar"),
    ("110", "hurt in Kunar"),
    ("1,246", "drones downed"),
    ("21", "killed in Myanmar"),
    ("$13.1bn", "Black Friday sales"),
    ("12 yrs", "Labor rule ends"),
]

REGIONS = [
    ("EAST ASIA 2", (31, 78, 121)),
    ("SE ASIA 2", (46, 125, 50)),
    ("S+C ASIA 2", (123, 31, 162)),
    ("MID EAST 4", (176, 124, 22)),
    ("EUROPE 10", (21, 101, 192)),
    ("AFRICA 2", (0, 121, 107)),
    ("N AMERICA 6", (194, 24, 91)),
    ("LATIN AM 4", (230, 81, 0)),
    ("OCEANIA 1", (0, 105, 148)),
    ("SPACE 1", (70, 70, 70)),
    ("WORLD 1", (96, 96, 96)),
]

UTC_LINE = [
    ("04:27", "Riyadh"),
    ("05:30", "Kunar"),
    ("08:00", "Taiwan polls close"),
    ("13:30", "Macy's"),
    ("15:27", "Taiwan tally"),
    ("17:30", "California quake"),
]

DATE_CHECK = ("Every story happened or was first reported on Saturday 28 November 2026. "
              "Left out as other days' news: EU budget summit (27 Nov) · Peru helicopter crash "
              "(27 Nov) · Spain votes Sun 29 Nov · OPEC+ meets Sun 29 Nov · Davis Cup final Sun 29 Nov.")


# ---------------------------------------------------------------- scenes
# Each scene draws a busy flat illustration inside box (x0,y0,x1,y1).

def scene_kunar(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(232, 222, 196))
    d.polygon([(x0, y1), (x0 + 60, y0 + 30), (x0 + 130, y1)], fill=(168, 178, 160))
    d.polygon([(x0 + 90, y1), (x0 + 170, y0 + 18), (x0 + 250, y1)], fill=(150, 162, 146))
    d.rectangle([x0 + 30, y0 + 58, x0 + 130, y1 - 8], fill=(245, 240, 224))
    d.polygon([(x0 + 28, y0 + 58), (x0 + 80, y0 + 36), (x0 + 132, y0 + 58)], fill=(178, 52, 40))
    d.rectangle([x0 + 48, y0 + 72, x0 + 66, y0 + 88], fill=(90, 120, 150))
    d.rectangle([x0 + 92, y0 + 72, x0 + 110, y0 + 88], fill=(90, 120, 150))
    d.rectangle([x0 + 72, y0 + 92, x0 + 90, y1 - 8], fill=(120, 84, 52))
    d.rectangle([x0 + 150, y0 + 70, x0 + 210, y1 - 8], fill=(226, 216, 192))
    d.polygon([(x0 + 148, y0 + 70), (x0 + 180, y0 + 52), (x0 + 212, y0 + 70)], fill=(120, 90, 70))
    burst(d, x0 + 185, y0 + 34, 22, (240, 140, 30))
    burst(d, x0 + 185, y0 + 34, 12, (250, 200, 60))
    d.ellipse([x0 + 200, y0 + 12, x0 + 228, y0 + 40], fill=(200, 200, 200))
    d.ellipse([x0 + 216, y0 + 4, x0 + 240, y0 + 28], fill=(215, 215, 215))


def scene_taipei(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(214, 228, 240))
    for i, hgt in enumerate([70, 100, 80, 115, 90]):
        bx = x0 + 8 + i * 30
        d.rectangle([bx, y1 - hgt, bx + 24, y1], fill=(150, 170, 195))
        d.rectangle([bx + 4, y1 - hgt + 8, bx + 10, y1 - hgt + 16], fill=(255, 230, 120))
        d.rectangle([bx + 14, y1 - hgt + 22, bx + 20, y1 - hgt + 30], fill=(255, 230, 120))
    d.rectangle([x0 + 165, y0 + 10, x0 + 195, y1], fill=(90, 120, 150))
    for j in range(8):
        d.rectangle([x0 + 170, y0 + 16 + j * 14, x0 + 178, y0 + 24 + j * 14], fill=(255, 230, 120))
        d.rectangle([x0 + 182, y0 + 16 + j * 14, x0 + 190, y0 + 24 + j * 14], fill=(200, 220, 235))
    d.polygon([(x0 + 165, y0 + 10), (x0 + 180, y0 - 2), (x0 + 195, y0 + 10)], fill=(70, 95, 120))
    d.rectangle([x0 + 205, y0 + 55, x0 + 285, y1 - 6], fill=(178, 52, 40))
    d.rectangle([x0 + 215, y0 + 42, x0 + 275, y0 + 56], fill=(120, 30, 28))
    d.rectangle([x0 + 228, y0 + 24, x0 + 262, y0 + 44], fill=(255, 253, 246))
    d.line([(x0 + 234, y0 + 35), (x0 + 242, y0 + 41), (x0 + 256, y0 + 27)], fill=(46, 125, 50), width=4)
    d.ellipse([x0 + 250, y0 + 8, x0 + 270, y0 + 28], fill=(250, 200, 60))


def scene_kyiv(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(18, 28, 52))
    for i in range(40):
        sx = x0 + (i * 53) % (x1 - x0)
        sy = y0 + (i * 29) % 60
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    for i, hgt in enumerate([60, 90, 70, 110, 80, 100, 65]):
        bx = x0 + 6 + i * 44
        d.rectangle([bx, y1 - hgt, bx + 36, y1], fill=(40, 52, 84))
        for j in range(hgt // 18):
            d.rectangle([bx + 6, y1 - hgt + 8 + j * 18, bx + 12, y1 - hgt + 14 + j * 18], fill=(255, 220, 100))
            d.rectangle([bx + 22, y1 - hgt + 8 + j * 18, bx + 28, y1 - hgt + 14 + j * 18], fill=(255, 220, 100))
    d.ellipse([x0 + 250, y0 + 12, x0 + 282, y0 + 44], fill=(240, 230, 200))
    for cx, cy in [(x0 + 60, y0 + 30), (x0 + 150, y0 + 55), (x0 + 230, y0 + 80), (x0 + 290, y0 + 40)]:
        d.line([(cx - 8, cy), (cx + 8, cy)], fill=(255, 255, 255), width=2)
        d.line([(cx, cy - 8), (cx, cy + 8)], fill=(255, 255, 255), width=2)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 200, 60))
    burst(d, x0 + 120, y0 + 90, 16, (240, 140, 30))
    burst(d, x0 + 260, y0 + 110, 13, (240, 140, 30))


def scene_wedding(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(236, 228, 200))
    d.rectangle([x0, y1 - 34, x1, y1], fill=(140, 180, 110))
    for hx, col in [(x0 + 20, (245, 220, 180)), (x0 + 110, (250, 235, 200)), (x0 + 200, (245, 220, 180))]:
        d.rectangle([hx, y0 + 62, hx + 70, y1 - 34], fill=col)
        d.polygon([(hx - 4, y0 + 62), (hx + 35, y0 + 38), (hx + 74, y0 + 62)], fill=(178, 52, 40))
        d.rectangle([hx + 28, y0 + 76, hx + 42, y1 - 34], fill=(120, 84, 52))
    d.line([(x0 + 10, y0 + 30), (x1 - 10, y0 + 22)], fill=(120, 90, 60), width=2)
    for i in range(7):
        fx = x0 + 14 + i * 40
        fy = y0 + 30 - (i % 2) * 2
        d.polygon([(fx, fy), (fx + 14, fy - 2), (fx + 7, fy + 12)], fill=[(220, 60, 60), (250, 200, 60), (60, 140, 90)][i % 3])
    burst(d, x0 + 250, y0 + 30, 20, (240, 140, 30))
    burst(d, x0 + 250, y0 + 30, 11, (250, 200, 60))
    d.ellipse([x0 + 262, y0 + 8, x0 + 288, y0 + 34], fill=(200, 200, 200))


def scene_victoria(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(210, 226, 240))
    d.polygon([(x0, y1), (x0 + 50, y0 + 40), (x0 + 110, y1)], fill=(120, 150, 110))
    d.rectangle([x0 + 90, y0 + 55, x0 + 210, y1 - 10], fill=(245, 240, 224))
    d.polygon([(x0 + 86, y0 + 55), (x0 + 150, y0 + 28), (x0 + 214, y0 + 55)], fill=(70, 95, 120))
    for i in range(5):
        d.rectangle([x0 + 102 + i * 20, y0 + 66, x0 + 114 + i * 20, y0 + 88], fill=(90, 120, 150))
    d.rectangle([x0 + 140, y0 + 92, x0 + 160, y1 - 10], fill=(120, 84, 52))
    d.rectangle([x0 + 222, y0 + 70, x0 + 292, y1 - 10], fill=(40, 90, 160))
    d.rectangle([x0 + 222, y0 + 70, x0 + 292, y0 + 82], fill=(30, 70, 130))
    d.text((x0 + 232, y0 + 86), "VOTE", font=F_TAG, fill=(255, 255, 255))
    d.ellipse([x0 + 250, y0 + 12, x0 + 272, y0 + 34], fill=(250, 200, 60))
    for cx in (x0 + 30, x0 + 60, x0 + 280):
        d.ellipse([cx, y1 - 22, cx + 8, y1 - 14], fill=(255, 255, 255))


def scene_blackfriday(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(250, 240, 210))
    d.rectangle([x0 + 14, y0 + 46, x0 + 64, y1 - 10], fill=(178, 52, 40))
    d.rectangle([x0 + 24, y0 + 36, x0 + 54, y0 + 48], outline=(120, 30, 28), width=3)
    d.rectangle([x0 + 74, y0 + 56, x0 + 124, y1 - 10], fill=(40, 90, 160))
    d.rectangle([x0 + 84, y0 + 46, x0 + 114, y0 + 58], outline=(30, 70, 130), width=3)
    d.rectangle([x0 + 134, y0 + 40, x0 + 184, y1 - 10], fill=(46, 125, 50))
    d.rectangle([x0 + 144, y0 + 30, x0 + 174, y0 + 42], outline=(30, 90, 40), width=3)
    d.ellipse([x0 + 150, y0 + 4, x0 + 196, y0 + 34], fill=(217, 165, 33))
    d.text((x0 + 158, y0 + 11), "%", font=F_TAG, fill=(31, 31, 31))
    for i, hgt in enumerate([18, 30, 24, 42]):
        bx = x0 + 196 + i * 24
        d.rectangle([bx, y1 - 10 - hgt, bx + 16, y1 - 10], fill=(230, 120, 40))
    d.line([(x0 + 196, y1 - 52), (x0 + 288, y1 - 62)], fill=(183, 28, 28), width=3)


def scene_crete(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(120, 180, 210))
    d.rectangle([x0, y0 + 52, x1, y1], fill=(60, 130, 180))
    d.rectangle([x0 + 30, y0 + 30, x0 + 170, y0 + 58], fill=(150, 70, 50))
    d.rectangle([x0 + 30, y0 + 30, x0 + 170, y0 + 38], fill=(120, 55, 40))
    d.rectangle([x0 + 90, y0 + 12, x0 + 110, y0 + 32], fill=(90, 90, 90))
    d.rectangle([x0 + 60, y0 + 40, x0 + 76, y0 + 50], fill=(255, 253, 246))
    d.rectangle([x0 + 120, y0 + 40, x0 + 136, y0 + 50], fill=(255, 253, 246))
    for cx, cy in [(x0 + 200, y0 + 66), (x0 + 240, y0 + 74), (x0 + 270, y0 + 62)]:
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=(250, 120, 40), width=4)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 255, 255))
    d.ellipse([x0 + 250, y0 + 6, x0 + 272, y0 + 28], fill=(250, 200, 60))
    for i in range(3):
        d.arc([x0 + 10 + i * 30, y1 - 18, x0 + 34 + i * 30, y1 - 2], 180, 360, fill=(255, 255, 255), width=2)


def scene_falklands(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(200, 220, 235))
    d.rectangle([x0, y0 + 60, x1, y1], fill=(90, 140, 170))
    d.rectangle([x0 + 30, y0 + 34, x0 + 150, y0 + 60], fill=(120, 90, 60))
    d.rectangle([x0 + 40, y0 + 20, x0 + 56, y0 + 36], fill=(90, 70, 50))
    d.rectangle([x0 + 110, y0 + 8, x0 + 126, y0 + 36], fill=(90, 70, 50))
    d.line([(x0 + 48, y0 + 20), (x0 + 48, y0 + 8)], fill=(60, 60, 60), width=3)
    d.line([(x0 + 118, y0 + 8), (x0 + 118, y0 - 2)], fill=(60, 60, 60), width=3)
    d.polygon([(x0 + 190, y0 + 44), (x0 + 230, y0 + 20), (x0 + 270, y0 + 44)], fill=(245, 240, 224))
    d.rectangle([x0 + 200, y0 + 44, x0 + 260, y1 - 8], fill=(235, 228, 205))
    for i in range(3):
        d.rectangle([x0 + 208 + i * 18, y0 + 52, x0 + 218 + i * 18, y0 + 68], fill=(90, 120, 150))
    d.ellipse([x0 + 250, y0 + 4, x0 + 270, y0 + 24], fill=(250, 200, 60))
    for i in range(3):
        d.arc([x0 + 160 + i * 24, y1 - 16, x0 + 180 + i * 24, y1 - 2], 180, 360, fill=(255, 255, 255), width=2)


def scene_riyadh(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(214, 226, 238))
    for i, hgt in enumerate([80, 110, 95, 70]):
        bx = x0 + 10 + i * 34
        d.rectangle([bx, y1 - hgt, bx + 26, y1], fill=(150, 170, 195))
        d.rectangle([bx + 5, y1 - hgt + 8, bx + 11, y1 - hgt + 16], fill=(255, 230, 120))
        d.rectangle([bx + 15, y1 - hgt + 22, bx + 21, y1 - hgt + 30], fill=(255, 230, 120))
    d.rectangle([x0 + 150, y0 + 14, x0 + 190, y0 + 46], fill=(240, 240, 240))
    d.polygon([(x0 + 150, y0 + 14), (x0 + 170, y0 + 2), (x0 + 190, y0 + 14)], fill=(200, 60, 60))
    d.line([(x0 + 170, y0 + 46), (x0 + 200, y0 + 70)], fill=(120, 120, 120), width=2)
    burst(d, x0 + 215, y0 + 78, 20, (240, 140, 30))
    burst(d, x0 + 215, y0 + 78, 11, (250, 200, 60))
    d.line([(x0 + 250, y0 + 20), (x0 + 215, y0 + 62)], fill=(90, 90, 90), width=2)
    d.polygon([(x0 + 250, y0 + 20), (x0 + 258, y0 + 30), (x0 + 244, y0 + 32)], fill=(90, 90, 90))
    d.ellipse([x0 + 262, y0 + 8, x0 + 282, y0 + 28], fill=(250, 200, 60))


def scene_gaza(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(228, 220, 200))
    d.rectangle([x0 + 40, y0 + 40, x0 + 180, y1 - 8], fill=(245, 240, 224))
    d.rectangle([x0 + 40, y0 + 40, x0 + 180, y0 + 52], fill=(178, 52, 40))
    d.rectangle([x0 + 55, y0 + 62, x0 + 75, y0 + 82], fill=(90, 120, 150))
    d.rectangle([x0 + 95, y0 + 62, x0 + 115, y0 + 82], fill=(90, 120, 150))
    d.rectangle([x0 + 135, y0 + 62, x0 + 155, y0 + 82], fill=(90, 120, 150))
    d.rectangle([x0 + 100, y0 + 88, x0 + 120, y1 - 8], fill=(120, 84, 52))
    d.rectangle([x0 + 195, y0 + 56, x0 + 255, y0 + 96], fill=(255, 253, 246))
    d.rectangle([x0 + 219, y0 + 66, x0 + 231, y0 + 86], fill=(200, 40, 40))
    d.rectangle([x0 + 211, y0 + 73, x0 + 239, y0 + 79], fill=(200, 40, 40))
    d.ellipse([x0 + 200, y0 + 10, x0 + 226, y0 + 36], fill=(200, 200, 200))
    d.ellipse([x0 + 216, y0 + 2, x0 + 240, y0 + 26], fill=(215, 215, 215))
    burst(d, x0 + 265, y0 + 30, 12, (240, 140, 30))


def scene_macys(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(190, 215, 240))
    for i, hgt in enumerate([80, 105, 88]):
        bx = x0 + 8 + i * 34
        d.rectangle([bx, y1 - hgt, bx + 28, y1], fill=(150, 170, 195))
        d.rectangle([bx + 5, y1 - hgt + 8, bx + 11, y1 - hgt + 16], fill=(255, 230, 120))
    d.ellipse([x0 + 130, y0 + 8, x0 + 190, y0 + 48], fill=(220, 80, 60))
    d.ellipse([x0 + 140, y0 + 18, x0 + 180, y0 + 40], fill=(245, 245, 245))
    d.ellipse([x0 + 200, y0 + 20, x0 + 240, y0 + 50], fill=(250, 200, 60))
    d.ellipse([x0 + 245, y0 + 4, x0 + 275, y0 + 30], fill=(60, 140, 90))
    d.rectangle([x0 + 14, y1 - 34, x0 + 120, y1 - 26], fill=(90, 90, 110))
    for i in range(6):
        d.ellipse([x0 + 20 + i * 16, y1 - 44, x0 + 30 + i * 16, y1 - 34], fill=[(220, 60, 60), (250, 200, 60), (60, 140, 90)][i % 3])
    for i in range(10):
        cx = x0 + 130 + (i * 17) % 150
        cy = y0 + 52 + (i * 11) % 30
        d.ellipse([cx, cy, cx + 4, cy + 4], fill=[(220, 60, 60), (250, 200, 60), (60, 140, 90)][i % 3])


def scene_ebola(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(235, 228, 215))
    d.rectangle([x0 + 30, y0 + 44, x0 + 160, y1 - 8], fill=(245, 240, 224))
    d.rectangle([x0 + 30, y0 + 44, x0 + 160, y0 + 56], fill=(46, 125, 50))
    d.rectangle([x0 + 45, y0 + 66, x0 + 65, y0 + 86], fill=(90, 120, 150))
    d.rectangle([x0 + 80, y0 + 66, x0 + 100, y0 + 86], fill=(90, 120, 150))
    d.rectangle([x0 + 115, y0 + 66, x0 + 135, y0 + 86], fill=(90, 120, 150))
    for cx, cy, r in [(x0 + 200, y0 + 30, 16), (x0 + 240, y0 + 48, 12), (x0 + 215, y0 + 70, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 40, 40))
        for k in range(8):
            import math
            ang = k * math.pi / 4
            d.line([(cx, cy), (cx + (r + 7) * math.cos(ang), cy + (r + 7) * math.sin(ang))], fill=(200, 40, 40), width=2)
    d.line([(x0 + 260, y0 + 78), (x0 + 285, y0 + 60)], fill=(120, 120, 120), width=3)
    d.polygon([(x0 + 285, y0 + 60), (x0 + 292, y0 + 52), (x0 + 294, y0 + 62)], fill=(150, 150, 150))


def scene_rugby(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(200, 225, 200))
    d.rectangle([x0, y1 - 40, x1, y1], fill=(90, 160, 90))
    d.rectangle([x0 + 30, y0 + 30, x0 + 130, y1 - 40], fill=(235, 228, 205))
    for i in range(4):
        d.rectangle([x0 + 38 + i * 24, y0 + 38, x0 + 54 + i * 24, y0 + 56], fill=(90, 120, 150))
    d.line([(x0 + 170, y0 + 20), (x0 + 170, y1 - 40)], fill=(255, 255, 255), width=3)
    d.line([(x0 + 170, y0 + 20), (x0 + 250, y0 + 20)], fill=(255, 255, 255), width=3)
    d.line([(x0 + 250, y0 + 20), (x0 + 250, y1 - 40)], fill=(255, 255, 255), width=3)
    d.ellipse([x0 + 205, y0 + 55, x0 + 225, y0 + 80], fill=(120, 70, 40))
    d.line([(x0 + 205, y0 + 62), (x0 + 225, y0 + 73)], fill=(255, 255, 255), width=2)
    d.rectangle([x0 + 255, y0 + 8, x0 + 290, y0 + 34], fill=(31, 42, 68))
    d.text((x0 + 261, y0 + 13), "26-8", font=F_TAG, fill=(255, 255, 255))
    for cx in (x0 + 40, x0 + 90, x0 + 140):
        d.ellipse([cx, y1 - 26, cx + 7, y1 - 19], fill=(255, 255, 255))


SCENES = {
    "kunar": scene_kunar, "taipei": scene_taipei, "kyiv": scene_kyiv,
    "wedding": scene_wedding, "victoria": scene_victoria,
    "blackfriday": scene_blackfriday, "crete": scene_crete,
    "falklands": scene_falklands, "riyadh": scene_riyadh, "gaza": scene_gaza,
    "macys": scene_macys, "ebola": scene_ebola, "rugby": scene_rugby,
}


def draw_map(d, b, pins):
    """World map from real lon/lat coastlines (lat +84..-58, Antarctica cut).

    Land is drawn from hand-written coastline points; pins sit on their
    real lon/lat, so every number lands on the right place.
    """
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(216, 226, 228))
    mx, my = x1 - x0, y1 - y0

    def P(px, py):
        return (x0 + px / 360.0 * mx, y0 + py / 170.0 * my)

    def LL(lon, lat):
        return (lon + 180.0, (84.0 - lat) * 170.0 / 142.0)

    # dotted graticule, every 30 degrees (drawn first so land covers it)
    grid = (175, 190, 198)
    for lon in range(-150, 181, 30):
        gx, _ = P(*LL(lon, 0))
        yy = y0
        while yy < y1:
            d.rectangle([gx - 1, yy, gx + 1, yy + 2], fill=grid)
            yy += 6
    for lat in (60, 30, 0, -30):
        _, gy = P(*LL(0, lat))
        xx = x0
        while xx < x1:
            d.rectangle([xx, gy - 1, xx + 2, gy + 1], fill=grid)
            xx += 6
    land = (178, 196, 158)
    for poly in LAND:
        d.polygon([P(*LL(*p)) for p in poly], fill=land)
    d.rectangle(b, outline=(150, 150, 140), width=1)
    for num, lon, lat in pins:
        cx, cy = P(*LL(lon, lat))
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=1)
        t = str(num)
        tw = d.textlength(t, font=F_SMALL)
        d.text((cx - tw / 2, cy - 6), t, font=F_SMALL, fill=(255, 255, 255))


# continents as (lon, lat) coastline points, traced clockwise
N_AMERICA = [(-168, 66), (-160, 58), (-152, 60), (-142, 70), (-128, 70),
             (-114, 68), (-100, 69), (-93, 66), (-90, 61), (-86, 58),
             (-82, 55), (-79, 55), (-77, 59), (-73, 62), (-68, 58),
             (-63, 56), (-59, 50), (-55, 47), (-59, 44), (-65, 44),
             (-69, 41), (-74, 38), (-76, 34), (-80, 31), (-81, 25),
             (-83, 29), (-88, 29), (-91, 20), (-87, 21), (-88, 16),
             (-84, 10), (-79, 8), (-77, 7), (-80, 9), (-85, 12),
             (-90, 14), (-94, 16), (-98, 17), (-103, 19), (-107, 23),
             (-111, 24), (-113, 29), (-116, 33), (-121, 36), (-124, 41),
             (-124, 47), (-128, 51), (-133, 56), (-139, 59), (-147, 60),
             (-153, 58), (-160, 56), (-166, 60), (-168, 66)]
GREENLAND = [(-58, 64), (-53, 68), (-48, 72), (-42, 75), (-34, 76),
             (-26, 73), (-22, 70), (-27, 67), (-36, 64), (-46, 60),
             (-53, 60), (-58, 64)]
S_AMERICA = [(-77, 7), (-74, 11), (-68, 11), (-62, 9), (-56, 6), (-51, 4),
             (-50, 0), (-44, -3), (-35, -8), (-38, -15), (-41, -22),
             (-48, -28), (-54, -34), (-58, -39), (-62, -41), (-66, -46),
             (-68, -52), (-70, -55), (-73, -50), (-73, -40), (-72, -30),
             (-70, -20), (-76, -14), (-80, -6), (-81, 0), (-79, 4), (-77, 7)]
EURASIA = [(-10, 36), (-9, 42), (-2, 44), (-1, 46), (-4, 48), (-1, 50),
           (3, 52), (7, 54), (8, 57), (10, 59), (6, 60), (8, 63), (13, 66),
           (18, 69), (24, 71), (30, 70), (34, 67), (38, 66), (44, 66),
           (50, 68), (56, 69), (62, 70), (68, 72), (74, 73), (80, 73),
           (86, 74), (92, 75), (98, 76), (104, 77), (110, 74), (116, 73),
           (122, 72), (128, 71), (134, 71), (140, 72), (146, 72), (152, 70),
           (158, 69), (164, 68), (170, 67), (176, 66), (179, 66), (177, 64),
           (171, 62), (165, 60), (162, 58), (158, 53), (156, 51), (150, 55),
           (144, 53), (141, 48), (138, 44), (134, 42), (130, 40), (127, 37),
           (129, 34), (126, 36), (122, 38), (120, 34), (121, 30), (119, 26),
           (113, 22), (109, 19), (106, 11), (104, 8), (101, 6), (100, 2),
           (102, 1), (99, 6), (98, 11), (96, 15), (93, 20), (91, 22),
           (88, 22), (85, 20), (81, 16), (80, 12), (78, 8), (76, 10),
           (74, 15), (72, 20), (69, 23), (66, 25), (62, 25), (58, 26),
           (55, 26), (52, 25), (50, 28), (48, 29), (50, 26), (53, 25),
           (56, 26), (59, 23), (58, 20), (55, 17), (52, 15), (48, 14),
           (44, 13), (42, 15), (39, 20), (38, 25), (36, 28), (35, 29),
           (35, 31), (36, 36), (33, 36), (30, 36), (27, 37), (23, 36),
           (22, 38), (20, 39), (18, 40), (16, 40), (16, 38), (15, 40),
           (13, 41), (12, 44), (9, 44), (6, 43), (3, 42), (0, 39),
           (-1, 37), (-3, 36), (-6, 36), (-9, 37), (-10, 36)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 12),
          (-12, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, 0),
          (12, -2), (13, -6), (12, -12), (13, -17), (12, -22), (14, -28),
          (16, -32), (19, -35), (20, -32), (25, -30), (28, -27), (32, -26),
          (35, -23), (36, -18), (40, -15), (40, -10), (42, -5), (44, 0),
          (46, 2), (48, 5), (51, 10), (48, 11), (44, 11), (40, 12),
          (39, 15), (38, 18), (37, 22), (35, 28), (34, 31), (32, 31),
          (30, 32), (27, 33), (22, 33), (19, 34), (15, 32), (11, 34),
          (10, 37), (8, 37), (5, 37), (0, 36), (-2, 35), (-6, 35)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (50, -20), (48, -23),
              (45, -25), (44, -22), (43, -18), (44, -16)]
AUSTRALIA = [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (140, -17), (136, -15),
             (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
             (118, -20), (114, -22), (113, -22)]
TASMANIA = [(145, -41), (148, -41), (148, -43), (146, -44), (145, -42)]
NEW_ZEALAND = [(167, -45), (170, -42), (173, -40), (175, -38), (178, -38),
               (176, -40), (174, -42), (171, -44), (167, -45)]
BRITAIN = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
           (-1, 51), (-3, 50), (-5, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (136, 35), (138, 35), (140, 36),
         (141, 39), (141, 41), (140, 43), (142, 44), (143, 42), (141, 40),
         (139, 38), (137, 36), (135, 34), (132, 33), (130, 31)]
SUMATRA = [(95, 5), (98, 3), (100, 0), (102, -2), (104, -4), (106, -6),
           (104, -5), (101, -2), (99, 1), (96, 4), (95, 5)]
BORNEO = [(109, 1), (111, 3), (114, 4), (117, 6), (119, 2), (117, -1),
          (114, -3), (111, -3), (109, 0), (109, 1)]
JAVA = [(105, -6), (108, -7), (111, -7), (114, -8), (114, -9), (111, -8),
        (107, -8), (105, -7)]
NEW_GUINEA = [(131, -1), (134, -2), (137, -3), (140, -4), (142, -6),
              (144, -8), (141, -8), (138, -7), (135, -5), (132, -3), (131, -1)]

LAND = [N_AMERICA, GREENLAND, S_AMERICA, EURASIA, AFRICA, MADAGASCAR,
        AUSTRALIA, TASMANIA, NEW_ZEALAND, BRITAIN, JAPAN, SUMATRA, BORNEO,
        JAVA, NEW_GUINEA]

# pins as (story number, lon, lat) — real places
MAP_PINS = [
    (1, 71.1, 34.9), (2, 121.6, 25.0), (3, 30.5, 50.5), (4, 97.0, 19.7),
    (5, 145.0, -37.8), (6, -78.0, 43.0), (7, 23.0, 36.0), (8, -59.0, -51.7),
    (9, 46.7, 24.6), (10, 36.5, 31.0), (11, -63.0, 39.0), (12, 32.5, 0.1),
    (13, -0.1, 51.5),
]


# ---------------------------------------------------------------- layout

def draw_top(d):
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((12, 5), "THE WORLD IN ONE DAY", font=F_CHIP, fill=(255, 255, 255))
    right = "35 STORIES · 11 REGIONS · 13 DRAWN SCENES · EVERY ONE FROM SATURDAY 28 NOVEMBER 2026"
    tw = d.textlength(right, font=F_SMALL)
    d.text((W - 12 - tw, 6), right, font=F_SMALL, fill=(200, 205, 220))
    title = "Saturday 28 November 2026"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 26), title, font=F_TITLE, fill=NAVY)
    lede = "Blast beside an Afghan school kills 10 · Taiwan and Victoria vote · Black Friday record $13.1bn"
    tw = d.textlength(lede, font=F_LEDE)
    d.text(((W - tw) / 2, 84), lede, font=F_LEDE, fill=RED)
    # stat band
    y0, y1 = 107, 151
    d.rectangle([12, y0, W - 12, y1], fill=NAVY)
    cw = (W - 24) / 6
    for i, (num, lbl) in enumerate(STATS):
        cx = 12 + cw * i + cw / 2
        nw = d.textlength(num, font=F_STAT)
        d.text((cx - nw / 2, y0 + 4), num, font=F_STAT, fill=GOLD)
        lw = d.textlength(lbl, font=F_STAT_LBL)
        d.text((cx - lw / 2, y0 + 34), lbl, font=F_STAT_LBL, fill=(220, 225, 235))
        if i:
            d.line([(12 + cw * i, y0 + 6), (12 + cw * i, y1 - 6)], fill=(70, 85, 120), width=1)
    # region chips
    x = 12
    y = 155
    for label, col in REGIONS:
        w = chip(d, x, y, label, F_CHIP, col, pad=5, h=17)
        x += w + 4
    # UTC strip
    y0, y1 = 176, 192
    d.rectangle([12, y0, W - 12, y1], fill=(31, 31, 31))
    parts = ["SATURDAY IN UTC"] + ["%s  %s" % (t, e) for t, e in UTC_LINE]
    txt = "  —  ".join(parts)
    d.text((16, y0 + 3), txt, font=F_UTC, fill=(255, 255, 255))


def fit_lines(drw, text, fnt, max_w, max_lines):
    lines = wrap(drw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and drw.textlength(last + " …", font=fnt) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + " …"
    return lines


def draw_scene(d, b, kind):
    """Render a scene (designed at 300x120) into any box, scaled."""
    w, h = b[2] - b[0], b[3] - b[1]
    tmp = Image.new("RGB", (300, 120), (255, 255, 255))
    td = ImageDraw.Draw(tmp)
    SCENES[kind](td, (0, 0, 300, 120))
    tmp = tmp.resize((w, h), Image.LANCZOS)
    d._image.paste(tmp, (b[0], b[1]))


def hero_card(d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=CREAM_LINE, width=1)
    sx0, sy0, sx1, sy1 = x + 1, y + 1, x + w - 1, y + 117
    draw_scene(d, (sx0, sy0, sx1, sy1), s["scene"])
    red_badge(d, x + 18, y + 18, s["n"])
    gold_tag(d, x + 8, sy1 - 22, s["tag"])
    ty = sy1 + 5
    cat = "%s · %s" % (s["place"], s["cat"])
    d.text((x + 8, ty), cat, font=F_CAT, fill=MARK[s["mark"]])
    ty += 15
    for ln in fit_lines(d, s["head"], F_HEAD_H, w - 16, 2):
        d.text((x + 8, ty), ln, font=F_HEAD_H, fill=INK)
        ty += 22
    for ln in fit_lines(d, s["body"], F_BODY_H, w - 16, 2):
        d.text((x + 8, ty), ln, font=F_BODY_H, fill=(60, 58, 52))
        ty += 14
    by = y + h - 14
    d.text((x + 8, by), s["src"], font=F_SRC, fill=GREY)
    mark_chip_right(d, x + w - 8, by, s["mark"])


def medium_card(d, x, y, w, h, s):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=CREAM_LINE, width=1)
    sx0, sy0, sx1, sy1 = x + 1, y + 1, x + w - 1, y + 83
    draw_scene(d, (sx0, sy0, sx1, sy1), s["scene"])
    red_badge(d, x + 15, y + 15, s["n"], r=10)
    gold_tag(d, x + 6, sy1 - 20, s["tag"])
    ty = sy1 + 5
    cat = "%s · %s" % (s["place"], s["cat"])
    d.text((x + 6, ty), cat, font=F_CAT, fill=MARK[s["mark"]])
    ty += 14
    for ln in fit_lines(d, s["head"], F_HEAD_M, w - 12, 2):
        d.text((x + 6, ty), ln, font=F_HEAD_M, fill=INK)
        ty += 17
    for ln in fit_lines(d, s["body"], F_BODY_M, w - 12, 3):
        d.text((x + 6, ty), ln, font=F_BODY_M, fill=(60, 58, 52))
        ty += 12
    by = y + h - 14
    d.text((x + 6, by), s["src"], font=F_SRC, fill=GREY)
    mark_chip_right(d, x + w - 6, by, s["mark"])


# ---------------------------------------------------------------- bottom

def truncate(drw, text, fnt, max_w):
    if drw.textlength(text, font=fnt) <= max_w:
        return text
    while text and drw.textlength(text + " …", font=fnt) > max_w:
        text = text.rsplit(" ", 1)[0] if " " in text else text[:-1]
    return text + " …"


def draw_bottom(d):
    y = 822
    d.text((12, y), "ALSO ON SATURDAY 28 NOVEMBER — 22 MORE STORIES", font=F_ALSO_H, fill=RED)
    y += 18
    col_w = 316
    for i, (n, place, text, detail, src) in enumerate(ALSO):
        col = i // 11
        row = i % 11
        x = 12 + col * 316
        ry = y + row * 12
        d.text((x, ry), str(n), font=F_ALSO_H, fill=RED)
        rest = "%s — %s (%s)" % (place, text, src)
        rest = truncate(d, rest, F_ALSO, col_w - 20)
        d.text((x + 20, ry), rest, font=F_ALSO, fill=INK)
    # map
    mx0, my0, mx1, my1 = 648, 822, 1012, 938
    d.text((mx0, y - 18), "WHERE IT HAPPENED", font=F_ALSO_H, fill=NAVY)
    draw_map(d, (mx0, my0, mx1, my1), MAP_PINS)
    key1 = "1 Asadabad · 2 Taipei · 3 Kyiv · 4 Moe Bye · 5 Melbourne"
    key2 = "6 New York · 7 Crete · 8 Falklands · 9 Riyadh · 10 Gaza"
    key3 = "11 New York · 12 Entebbe · 13 London"
    d.text((mx0, my1 + 4), key1, font=F_SMALL, fill=(60, 58, 52))
    d.text((mx0, my1 + 16), key2, font=F_SMALL, fill=(60, 58, 52))
    d.text((mx0, my1 + 28), key3, font=F_SMALL, fill=(60, 58, 52))


def draw_datecheck(d):
    y0, y1 = 976, 1018
    rrect(d, [12, y0, W - 12, y1], 4, fill=(255, 250, 235), outline=RED, width=1)
    lines = fit_lines(d, DATE_CHECK, F_DC, W - 24 - 110, 2)
    d.text((20, y0 + 5), "DATE CHECK", font=F_DC_H, fill=RED)
    ty = y0 + 5
    for ln in lines:
        d.text((20 + 92, ty), ln, font=F_DC, fill=INK)
        ty += 14
    how = "HOW SURE: OFFICIAL an authority's word/count · CONFIRMED two or more sources · REPORTED one named outlet · CLAIM one side's word. Scenes are drawings, not photographs."
    d.text((20, y0 + 29), how, font=F_SMALL, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_top(d)
    for i, s in enumerate(HEROES):
        hero_card(d, 12 + i * 336, 198, 328, 226, s)
    for i, s in enumerate(MEDIUMS[:5]):
        medium_card(d, 12 + i * 201, 430, 193, 190, s)
    for i, s in enumerate(MEDIUMS[5:]):
        medium_card(d, 12 + i * 201, 626, 193, 190, s)
    draw_bottom(d)
    draw_datecheck(d)
    img.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
