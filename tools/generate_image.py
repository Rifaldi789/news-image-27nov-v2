# THE WORLD IN ONE DAY — Friday 27 November 2026.
# A dense newspaper front page summing up the day's world news, drawn
# from scratch with PIL. Every headline and fact line here was written
# for this image from the verified news of 27 November 2026.
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# Palette
PAPER = (246, 239, 221)
CARD = (255, 253, 245)
INK = (18, 28, 44)
NAVY = (18, 38, 63)
TEAL = (15, 76, 92)
GOLD = (198, 154, 52)
GOLD_LT = (226, 190, 96)
RED = (178, 34, 34)
MUTED = (90, 92, 96)
BORDER = (206, 196, 172)
REGION = {
    "EUROPE": (31, 90, 160),
    "MIDDLE EAST": (178, 84, 32),
    "AMERICAS": (108, 74, 160),
    "ASIA": (14, 122, 122),
    "AFRICA": (66, 128, 54),
    "UNITED NATIONS": (146, 96, 32),
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def centre(y, text, fnt, fill, x0=0, x1=W):
    w = d.textlength(text, font=fnt)
    d.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)

def gradient_band(y0, y1, top, bottom):
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)

# ---------------------------------------------------------------- icons
def icon(draw, kind, x, y, s, col):
    """Small vector illustration inside a s x s box at (x, y)."""
    cx, cy = x + s / 2, y + s / 2
    if kind == "globe":
        draw.ellipse([x + 3, y + 3, x + s - 3, y + s - 3], outline=col, width=2)
        draw.ellipse([x + s * 0.32, y + 3, x + s * 0.68, y + s - 3], outline=col, width=1)
        draw.line([x + 3, cy, x + s - 3, cy], fill=col, width=1)
        draw.arc([x + 6, y + 8, x + s - 6, y + s - 8], 200, 340, fill=col, width=1)
    elif kind == "flame":
        draw.polygon([(cx, y + 2), (cx + s * 0.34, y + s * 0.55), (cx + s * 0.18, y + s * 0.75),
                      (cx, y + s - 2), (cx - s * 0.18, y + s * 0.75), (cx - s * 0.34, y + s * 0.55)],
                     fill=col)
        draw.polygon([(cx, y + s * 0.45), (cx + s * 0.16, y + s * 0.72), (cx, y + s * 0.88),
                      (cx - s * 0.16, y + s * 0.72)], fill=(255, 220, 120))
    elif kind == "dove":
        draw.arc([x + 4, y + 6, x + s - 4, y + s - 6], 90, 270, fill=col, width=2)
        for i in range(4):
            yy = y + 10 + i * 6
            draw.ellipse([x + s * 0.55 - 4, yy - 3, x + s * 0.55 + 4, yy + 3], fill=col)
    elif kind == "drone":
        draw.rectangle([cx - 6, cy - 4, cx + 6, cy + 4], fill=col)
        for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
            px, py = cx + dx * 15, cy + dy * 11
            draw.line([cx + dx * 6, cy + dy * 4, px, py], fill=col, width=1)
            draw.ellipse([px - 5, py - 5, px + 5, py + 5], outline=col, width=2)
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(178, 34, 34))
    elif kind == "cloud":
        draw.ellipse([x + 5, y + 10, x + 22, y + 24], fill=col)
        draw.ellipse([x + 15, y + 5, x + 34, y + 24], fill=col)
        draw.rectangle([x + 5, y + 18, x + 34, y + 26], fill=col)
        draw.polygon([(cx + 2, y + 24), (cx - 4, y + 36), (cx + 1, y + 36),
                      (cx - 2, y + s - 1), (cx + 7, y + 33), (cx + 3, y + 33)],
                     fill=(255, 200, 40))
    elif kind == "wheat":
        draw.line([cx, y + 4, cx, y + s - 2], fill=col, width=2)
        for i in range(4):
            yy = y + 8 + i * 7
            draw.ellipse([cx - 8, yy - 3, cx - 1, yy + 3], fill=col)
            draw.ellipse([cx + 1, yy - 3, cx + 8, yy + 3], fill=col)
    elif kind == "ballot":
        draw.rectangle([x + 6, y + 14, x + s - 6, y + s - 4], outline=col, width=2)
        draw.line([x + 6, y + 14, x + s - 6, y + 14], fill=col, width=2)
        draw.line([x + 12, y + 26, x + 17, y + 31], fill=col, width=2)
        draw.line([x + 17, y + 31, x + 28, y + 18], fill=col, width=2)
    elif kind == "storm":
        draw.ellipse([x + 5, y + 6, x + 20, y + 18], fill=col)
        draw.ellipse([x + 15, y + 4, x + 32, y + 18], fill=col)
        draw.rectangle([x + 5, y + 14, x + 32, y + 20], fill=col)
        for i, xx in enumerate([10, 19, 28]):
            draw.line([x + xx, y + 26, x + xx - 3, y + 36], fill=col, width=2)
    elif kind == "building":
        draw.rectangle([x + 8, y + 12, x + s - 8, y + s - 4], outline=col, width=2)
        for r in range(2):
            for c in range(3):
                draw.rectangle([x + 12 + c * 8, y + 16 + r * 9, x + 17 + c * 8, y + 21 + r * 9], fill=col)
        draw.line([x + 10, y + 8, x + 20, y + 20], fill=col, width=2)
        draw.line([x + 20, y + 20, x + 26, y + 30], fill=col, width=2)
    elif kind == "flag":
        draw.line([x + 8, y + 4, x + 8, y + s - 3], fill=col, width=2)
        draw.polygon([(x + 8, y + 4), (x + s - 4, y + 10), (x + 8, y + 18)], fill=col)
    elif kind == "helmet":
        draw.arc([x + 6, y + 8, x + s - 6, y + s - 6], 180, 360, fill=col, width=3)
        draw.line([x + 3, y + s - 10, x + s - 3, y + s - 10], fill=col, width=3)
        draw.line([cx, y + 8, cx, y + s - 10], fill=col, width=1)
    elif kind == "wave":
        for k, yy in enumerate([14, 24]):
            pts = []
            for t in range(0, 33):
                px = x + 4 + t
                py = y + yy + int(4 * math.sin(t / 32 * math.pi * 2 + k))
                pts.append((px, py))
            draw.line(pts, fill=col, width=2)
    elif kind == "truck":
        draw.rectangle([x + 5, y + 12, x + 24, y + 26], fill=col)
        draw.polygon([(x + 24, y + 16), (x + 32, y + 20), (x + 32, y + 26), (x + 24, y + 26)], fill=col)
        draw.ellipse([x + 9, y + 26, x + 15, y + 32], fill=col)
        draw.ellipse([x + 24, y + 26, x + 30, y + 32], fill=col)
        draw.polygon([(cx - 2, y + 2), (cx + 3, y + 9), (cx - 1, y + 9)], fill=(255, 170, 30))
    elif kind == "shield":
        draw.polygon([(cx, y + 3), (cx + 14, y + 8), (cx + 14, y + 22), (cx, y + s - 3),
                      (cx - 14, y + 22), (cx - 14, y + 8)], outline=col, width=2)
        draw.text((cx - 4, y + 12), "*", font=font(SANS_B, 16), fill=col)
    elif kind == "rocket":
        draw.polygon([(cx, y + 3), (cx + 7, y + 18), (cx, y + 28), (cx - 7, y + 18)], fill=col)
        draw.polygon([(cx - 7, y + 16), (cx - 12, y + 26), (cx - 5, y + 22)], fill=col)
        draw.polygon([(cx + 7, y + 16), (cx + 12, y + 26), (cx + 5, y + 22)], fill=col)
        draw.polygon([(cx - 3, y + 28), (cx + 3, y + 28), (cx, y + 36)], fill=(255, 170, 30))
    elif kind == "chart":
        draw.line([x + 5, y + s - 6, x + s - 4, y + s - 6], fill=col, width=2)
        draw.line([x + 5, y + s - 6, x + 5, y + 6], fill=col, width=2)
        draw.line([x + 9, y + 24, x + 17, y + 16, x + 23, y + 20, x + 31, y + 8], fill=col, width=2)
        draw.polygon([(x + 31, y + 8), (x + 24, y + 8), (x + 31, y + 15)], fill=col)
    elif kind == "tube":
        draw.ellipse([x + 4, y + 8, x + s - 4, y + s - 8], outline=col, width=3)
        draw.rectangle([x + 2, y + cy - 5, x + s - 2, y + cy + 5], fill=col)
    elif kind == "radar":
        draw.ellipse([x + 4, y + 4, x + s - 4, y + s - 4], outline=col, width=2)
        draw.ellipse([x + 11, y + 11, x + s - 11, y + s - 11], outline=col, width=1)
        draw.line([cx, cy, x + s - 6, y + 8], fill=col, width=2)
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=col)
        draw.ellipse([cx + 6, cy + 6, cx + 10, cy + 10], fill=(178, 34, 34))
    elif kind == "star":
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            r = s * 0.45 if i % 2 == 0 else s * 0.19
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        draw.polygon(pts, fill=col)

# ---------------------------------------------------------------- data
CARDS = [
    ("EUROPE", "globe", "EU Summit Deadlocks",
     "After 12+ hours in Brussels, no deal on the 2028–2034 budget or a €45bn Ukraine loan."),
    ("MIDDLE EAST", "flame", "Hormuz Tanker Hit by Mines",
     "Iran said two tankers were struck by naval mines near Oman's Khasab port and caught fire."),
    ("MIDDLE EAST", "dove", "Gaza: 10 Killed in Strikes",
     "Israeli strikes killed 10 Palestinians on Thursday, including Hamas official Khaled Abu Nada."),
    ("EUROPE", "drone", "Ukraine Under Drone Swarm",
     "Russia launched 155 drones overnight; defences downed 110. Strikes hit 27 sites; one killed."),
    ("AMERICAS", "cloud", "US Air Force Cloud Breached",
     "Hackers breached the Air Force's Cloud One service, Reuters reported."),
    ("UNITED NATIONS", "wheat", "Hunger and Ebola Warnings",
     "The UN named 16 hunger hotspots. Congo's Ebola outbreak passed 12,000 cases."),
    ("EUROPE", "ballot", "Spain Votes on Sunday",
     "The general election campaign ended; voters go to the polls on Sunday."),
    ("AMERICAS", "storm", "Thanksgiving Storms Cut Power",
     "Severe storms disrupted electricity supplies across the United States."),
    ("ASIA", "building", "Karachi Collapse: 7 Dead",
     "Rescuers pulled more bodies from the rubble; 14 people are still missing."),
    ("AFRICA", "flag", "South Sudan Emergency Lifted",
     "President Kiir lifted the state of emergency in four states before February elections."),
    ("EUROPE", "helmet", "UK Reservists on Combat Alert",
     "Britain told 100,000 reservists to prepare for combat, a first since the Cold War."),
    ("ASIA", "wave", "Indonesia Mine Flood: 13 Dead",
     "The death toll rose to 13; thirteen people remain missing."),
    ("AFRICA", "truck", "Cairo Fuel-Truck Fire Kills 31",
     "A fuel truck inferno on a highway left 31 dead and 20 wounded in Giza."),
    ("MIDDLE EAST", "shield", "Turkey Ratifies Mecca Pact",
     "Erdogan approved the joint defence agreement with Pakistan and Saudi Arabia."),
    ("AMERICAS", "ballot", "Venezuela Eases Opposition Curbs",
     "Caracas considers removing restrictions on opposition politicians."),
    ("ASIA", "rocket", "Kim Vows More Nuclear Arms",
     "Kim Jong Un pledged new weapons after rejecting Trump's offer."),
    ("EUROPE", "chart", "UK Migration Falls to 77,000",
     "Net migration hit its lowest in three decades."),
    ("EUROPE", "tube", "London Tube Strike Begins",
     "A 24-hour strike brought disruption across the capital."),
    ("EUROPE", "radar", "Russian Sabotage Up 16%",
     "Moscow-linked sabotage across Europe rose 16% in a year; Germany and Poland hit most."),
    ("AMERICAS", "star", "Trump Softens NATO Wording",
     "Trump changed a joint NATO statement's wording and rejected strikes on Iran."),
]

ALSO = [
    "24 states backed the €45bn Ukraine loan",
    "83 of the 155 drones were jet-powered Shaheds",
    "Estonia warned of air threats; NATO jets scrambled",
    "Ebola: 12,021 infections, 5,904 deaths",
    "Opportunity Party holds 7 seats in NZ",
    "Ukraine loan decision waits until December",
    "Macron warned against abandoning Ukraine",
    "Brent: first weekly gain in four weeks",
]

# ---------------------------------------------------------------- layout
MX = 16
CW = W - 2 * MX  # 992

# Top banner
d.rectangle([0, 0, W, 30], fill=NAVY)
d.text((MX, 8), "THE WORLD IN ONE DAY", font=font(SANS_B, 15), fill=GOLD_LT)
right = "20 STORIES  •  6 REGIONS  •  ALL FROM THIS ONE DAY"
d.text((W - MX - d.textlength(right, font=font(SANS_B, 11)), 10), right,
       font=font(SANS_B, 11), fill=(220, 225, 232))

# Masthead: navy-to-teal gradient with faint dot motif
gradient_band(30, 118, NAVY, TEAL)
for gx in range(24, W, 34):
    for gy in range(38, 112, 26):
        d.ellipse([gx, gy, gx + 2, gy + 2], fill=(255, 255, 255, 26))
centre(40, "Friday 27 November 2026", font(SERIF_B, 58), (247, 241, 225))
d.line([(MX, 112), (W - MX, 112)], fill=GOLD, width=2)

# Sub-headline (three leads)
sub = ("NZ coalition loses its majority in final count   •   Wall St caps best week in 19 months   "
       "•   Iran says Hormuz tanker hit by mines")
sub_lines = wrap(d, sub, font(SANS, 15), CW - 20)
sy = 126
for ln in sub_lines:
    centre(sy, ln, font(SANS, 15), INK)
    sy += 19

# Data strip
dy = 168
d.rectangle([0, dy, W, dy + 46], fill=NAVY)
d.text((MX, dy + 14), "THE DAY\nIN NUMBERS", font=font(SANS_B, 10), fill=GOLD_LT)
cells = [("65/130", "NZ COALITION SEATS"), ("$97.71", "BRENT CRUDE"),
         ("$3,565", "GOLD"), ("19 MO", "WALL ST'S BEST WEEK")]
cx0 = 150
cw_cell = (W - cx0 - MX) // 4
for i, (num, lab) in enumerate(cells):
    x = cx0 + i * cw_cell
    if i:
        d.line([(x - 10, dy + 8), (x - 10, dy + 38)], fill=(70, 90, 115), width=1)
    centre(dy + 5, num, font(SANS_B, 19), (247, 241, 225), x, x + cw_cell - 16)
    centre(dy + 27, lab, font(SANS_B, 9), (190, 198, 210), x, x + cw_cell - 16)

# Story grid: 4 columns x 5 rows
gx0, gy0 = MX, 226
GUT = 8
card_w = (CW - 3 * GUT) // 4  # 242
card_h = 110
for idx, (region, kind, head, fact) in enumerate(CARDS):
    r, c = divmod(idx, 4)
    x = gx0 + c * (card_w + GUT)
    y = gy0 + r * (card_h + GUT)
    col = REGION[region]
    d.rectangle([x, y, x + card_w, y + card_h], fill=CARD, outline=BORDER, width=1)
    d.rectangle([x, y, x + card_w, y + 4], fill=col)
    d.text((x + 8, y + 9), region, font=font(SANS_B, 9), fill=col)
    icon(d, kind, x + card_w - 46, y + 8, 38, col)
    head_lines = wrap(d, head, font(SERIF_B, 15), card_w - 58)
    hy = y + 26
    for ln in head_lines[:2]:
        d.text((x + 8, hy), ln, font=font(SERIF_B, 15), fill=INK)
        hy += 18
    fact_lines = wrap(d, fact, font(SANS, 10), card_w - 16)
    fy = hy + 3
    for ln in fact_lines[:3]:
        d.text((x + 8, fy), ln, font=font(SANS, 10), fill=(52, 54, 58))
        fy += 13

grid_bottom = gy0 + 5 * card_h + 4 * GUT  # 816

# Bottom row: ALSO list (left) + map (right)
by = grid_bottom + 10
b_h = 158
# ALSO list
lx, lw = MX, 600
d.rectangle([lx, by, lx + lw, by + b_h], fill=CARD, outline=BORDER, width=1)
d.rectangle([lx, by, lx + lw, by + 4], fill=RED)
d.text((lx + 10, by + 10), "ALSO ON FRIDAY 27 NOVEMBER", font=font(SANS_B, 12), fill=RED)
items = ALSO
col_w = (lw - 20) // 2
for i, item in enumerate(items):
    cc = i // 4
    rr = i % 4
    ix = lx + 10 + cc * col_w
    iy = by + 36 + rr * 29
    d.text((ix, iy), f"{i + 1}.", font=font(SANS_B, 11), fill=RED)
    lines = wrap(d, item, font(SANS, 10), col_w - 24)
    ly = iy
    for ln in lines[:2]:
        d.text((ix + 20, ly), ln, font=font(SANS, 10), fill=INK)
        ly += 12

# World map panel
mx0, mw = lx + lw + 10, W - MX - (lx + lw + 10)
d.rectangle([mx0, by, mx0 + mw, by + b_h], fill=(232, 240, 238), outline=BORDER, width=1)
d.text((mx0 + 10, by + 10), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=NAVY)
map_x, map_y, map_w, map_h = mx0 + 8, by + 34, mw - 16, b_h - 44
def proj(lon, lat):
    return (map_x + (lon + 180) / 360 * map_w,
            map_y + (90 - lat) / 180 * map_h)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-80, 73), (-65, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 25), (-85, 30), (-90, 21), (-97, 16),
     (-105, 20), (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-58, 64), (-45, 60), (-30, 68), (-40, 76), (-58, 74)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -54), (-73, -40), (-73, -25), (-80, -15), (-81, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (40, 15),
     (48, 11), (51, 2), (40, -10), (35, -18), (30, -28), (20, -35), (15, -30),
     (12, -18), (9, -2), (9, 4), (-8, 5), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (3, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70), (15, 70),
     (10, 64), (5, 58), (5, 55), (8, 54), (12, 54), (8, 50), (3, 47), (0, 44), (-2, 40), (-6, 36)],
    [(30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (160, 55), (150, 45), (140, 40), (130, 35),
     (127, 33), (120, 30), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22),
     (85, 20), (80, 10), (75, 8), (70, 20), (65, 25), (60, 25), (55, 27), (50, 30),
     (45, 30), (40, 35), (35, 36), (30, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32), (137, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (146, -19), (142, -11),
     (136, -12), (132, -11), (126, -14), (122, -17), (118, -20)],
]
for poly in CONTINENTS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=(203, 216, 202),
              outline=(150, 168, 152))
SPOTS = [("Wellington", 174.8, -41.3), ("Madrid", -3.7, 40.4), ("Brussels", 4.35, 50.85),
         ("Kyiv", 30.5, 50.45), ("Hormuz", 56.5, 26.6), ("Gaza", 34.45, 31.5),
         ("Karachi", 67.0, 24.9), ("Jakarta", 106.8, -6.2), ("Cairo", 31.2, 30.0),
         ("London", -0.1, 51.5), ("Washington", -77.0, 38.9), ("Caracas", -66.9, 10.5),
         ("Pyongyang", 125.75, 39.0), ("Kinshasa", 15.3, -4.3), ("Ankara", 32.85, 39.9)]
for name, lon, lat in SPOTS:
    px, py = proj(lon, lat)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))

# Footer: date check
fy = by + b_h + 10
d.rectangle([0, fy, W, fy + 30], fill=NAVY)
d.text((MX, fy + 9), "DATE CHECK", font=font(SANS_B, 11), fill=GOLD_LT)
msg = "Every story on this page happened or was first reported on Friday 27 November 2026 (UTC)."
d.text((MX + 96, fy + 9), msg, font=font(SANS, 11), fill=(235, 238, 242))
d.text((MX, fy + 30), "", font=font(SANS, 1), fill=PAPER)

# Outer double border
d.rectangle([4, 4, W - 5, H - 5], outline=NAVY, width=2)
d.rectangle([8, 8, W - 9, H - 9], outline=GOLD, width=1)

img.save(OUT, format="PNG")
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
