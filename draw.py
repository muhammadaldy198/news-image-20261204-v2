#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (16, 38, 63)
INK = (24, 28, 34)
PAPER = (247, 243, 234)
CARD = (255, 253, 248)
RED = (178, 34, 34)
GOLD = (201, 138, 44)
GREEN = (28, 110, 72)
GREY = (92, 98, 108)
LINE = (205, 198, 182)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None):
    leading = leading or int(fnt.size * 1.18)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def badge(draw, x_right, y_bottom, label, colour):
    fnt = font(SANS_B, 11)
    w = draw.textlength(label, font=fnt) + 14
    draw.rounded_rectangle([x_right - w, y_bottom - 16, x_right, y_bottom],
                           radius=3, fill=colour)
    draw.text((x_right - w + 7, y_bottom - 14), label, font=fnt, fill=(255, 255, 255))


def pin(draw, cx, cy, number):
    draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=RED)
    fnt = font(SANS_B, 13)
    label = str(number)
    tw = draw.textlength(label, font=fnt)
    draw.text((cx - tw / 2, cy - 8), label, font=fnt, fill=(255, 255, 255))


def scene(draw, kind, x, y, w, h):
    """Small flat editorial scenes, one per pictured story."""
    if kind == "candles":
        draw.rectangle([x, y, x + w, y + h], fill=(27, 44, 72))
        draw.rectangle([x + 18, y + 14, x + 78, y + 30], fill=(66, 132, 205))
        draw.rectangle([x + 18, y + 30, x + 78, y + 46], fill=(244, 197, 48))
        for i in range(13):
            cx = x + 100 + i * ((w - 118) // 12)
            draw.rectangle([cx - 3, y + h - 30, cx + 3, y + h - 8], fill=(245, 240, 225))
            draw.ellipse([cx - 3, y + h - 40, cx + 3, y + h - 29], fill=(250, 178, 60))
    elif kind == "papua":
        draw.rectangle([x, y, x + w, y + h], fill=(58, 74, 52))
        for i, px in enumerate(range(x + 16, x + w - 20, 34)):
            draw.polygon([(px, y + h - 8), (px + 16, y + 16 + (i % 3) * 8),
                          (px + 32, y + h - 8)], fill=(38, 58, 40))
        draw.rectangle([x + w - 140, y + 12, x + w - 10, y + 44], fill=(247, 243, 234))
        draw.text((x + w - 132, y + 18), "11,111 displaced",
                  font=font(SANS_B, 14), fill=RED)
    elif kind == "tanker":
        draw.rectangle([x, y, x + w, y + h], fill=(238, 205, 160))
        draw.rectangle([x, y + h - 18, x + w, y + h], fill=(38, 84, 110))
        draw.polygon([(x + 44, y + h - 20), (x + 74, y + h - 40),
                      (x + w - 74, y + h - 40), (x + w - 40, y + h - 20)],
                     fill=(34, 40, 48))
        draw.rectangle([x + w - 104, y + h - 58, x + w - 74, y + h - 40],
                       fill=(245, 240, 225))
        mx, my = x + w // 2, y + h - 12
        draw.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(20, 20, 20))
        for dx, dy in [(0, -15), (0, 15), (-15, 0), (15, 0)]:
            draw.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=4)
        draw.polygon([(x + 118, y + 6), (x + 134, y + 30), (x + 104, y + 30)],
                     fill=(232, 116, 36))
    elif kind == "bank":
        draw.rectangle([x, y, x + w, y + h], fill=(240, 236, 222))
        draw.polygon([(x + 16, y + 22), (x + 66, y + 6), (x + 116, y + 22)],
                     fill=GREEN)
        for i in range(5):
            cx = x + 24 + i * 20
            draw.rectangle([cx, y + 26, cx + 9, y + h - 12], fill=GREEN)
        draw.rectangle([x + 14, y + h - 10, x + 118, y + h - 5], fill=GREEN)
        draw.text((x + 122, y + 8), "6.00%", font=font(SANS_B, 22), fill=RED)
        draw.text((x + 124, y + 34), "was 5.50%", font=font(SANS_B, 11), fill=GREY)
    elif kind == "train":
        draw.rectangle([x, y, x + w, y + h], fill=(36, 52, 78))
        draw.rectangle([x + 14, y + 16, x + w - 14, y + h - 12], fill=(44, 96, 66))
        for i in range(6):
            wx = x + 26 + i * 27
            draw.rectangle([wx, y + 24, wx + 18, y + 38], fill=(250, 220, 140))
        draw.rectangle([x + 14, y + h - 10, x + w - 14, y + h - 7], fill=(200, 200, 200))
    elif kind == "blast":
        draw.rectangle([x, y, x + w, y + h], fill=(52, 48, 52))
        draw.rectangle([x + 24, y + h - 34, x + 104, y + h - 10], fill=(120, 118, 122))
        draw.polygon([(x + 118, y + h - 10), (x + 140, y + 10), (x + 158, y + 34),
                      (x + 176, y + 14), (x + 184, y + h - 10)], fill=(232, 116, 36))
        draw.text((x + 28, y + 10), "5 dead", font=font(SANS_B, 19),
                  fill=(255, 220, 170))
    elif kind == "strike":
        draw.rectangle([x, y, x + w, y + h], fill=(238, 232, 216))
        draw.rounded_rectangle([x + 16, y + 14, x + 132, y + 42], radius=10,
                               fill=(196, 48, 48))
        for i in range(4):
            wx = x + 28 + i * 27
            draw.rectangle([wx, y + 21, wx + 18, y + 34], fill=(255, 255, 255))
        draw.ellipse([x + 140, y + 8, x + 180, y + 46], outline=RED, width=7)
        draw.line([x + 146, y + 27, x + 174, y + 27], fill=RED, width=7)
    elif kind == "jobs":
        draw.rectangle([x, y, x + w, y + h], fill=(240, 236, 222))
        heights = [34, 44, 52, 40]
        for i, bh in enumerate(heights):
            bx = x + 24 + i * 30
            draw.rectangle([bx, y + h - 12 - bh, bx + 20, y + h - 12],
                           fill=(52, 92, 140))
        draw.text((x + 140, y + 14), "-6K", font=font(SANS_B, 28), fill=RED)
    elif kind == "missile":
        draw.rectangle([x, y, x + w, y + h], fill=(30, 42, 66))
        draw.arc([x + 20, y + 6, x + w - 30, y + h + 30], start=200, end=330,
                 fill=(250, 220, 140), width=4)
        draw.ellipse([x + w - 52, y + 12, x + w - 24, y + 40], fill=(240, 150, 60))
        for bx in (x + 30, x + 58, x + 86):
            draw.rectangle([bx, y + h - 36, bx + 18, y + h - 8], fill=(90, 104, 128))
    elif kind == "heat":
        draw.rectangle([x, y, x + w, y + h], fill=(252, 226, 178))
        draw.ellipse([x + 24, y + 8, x + 60, y + 44], fill=(240, 150, 40))
        draw.rectangle([x + 104, y + 6, x + 116, y + 38], fill=(255, 255, 255),
                       outline=RED, width=2)
        draw.rectangle([x + 107, y + 16, x + 113, y + 38], fill=RED)
        draw.ellipse([x + 99, y + 32, x + 121, y + 52], fill=RED)
        draw.text((x + 126, y + 14), "41.7°", font=font(SANS_B, 22), fill=RED)
    elif kind == "court":
        draw.rectangle([x, y, x + w, y + h], fill=(240, 236, 222))
        draw.polygon([(x + 30, y + 20), (x + 92, y + 5), (x + 154, y + 20)],
                     fill=(120, 104, 78))
        for i in range(5):
            cx = x + 38 + i * 27
            draw.rectangle([cx, y + 24, cx + 10, y + h - 10], fill=(150, 132, 102))
        draw.rectangle([x + 28, y + h - 9, x + 156, y + h - 4], fill=(120, 104, 78))
    elif kind == "ai":
        draw.rectangle([x, y, x + w, y + h], fill=(240, 236, 222))
        draw.rounded_rectangle([x + 24, y + 10, x + 72, y + 46], radius=6,
                               fill=(30, 34, 44))
        draw.text((x + 34, y + 18), "AI", font=font(SANS_B, 22), fill=(255, 255, 255))
        draw.line([x + 86, y + 12, x + 120, y + 28, x + 142, y + 21,
                   x + 172, y + 42], fill=RED, width=5)
        draw.polygon([(x + 172, y + 42), (x + 157, y + 40), (x + 166, y + 29)],
                     fill=RED)
    elif kind == "scales":
        draw.rectangle([x, y, x + w, y + h], fill=(44, 48, 60))
        cx = x + w // 2
        draw.line([cx, y + 12, cx, y + h - 12], fill=(230, 220, 190), width=5)
        draw.line([cx - 58, y + 20, cx + 58, y + 20], fill=(230, 220, 190), width=5)
        for sx in (cx - 58, cx + 58):
            draw.line([sx, y + 20, sx - 20, y + 46], fill=(230, 220, 190), width=3)
            draw.line([sx, y + 20, sx + 20, y + 46], fill=(230, 220, 190), width=3)
            draw.arc([sx - 24, y + 34, sx + 24, y + 62], start=0, end=180,
                     fill=(230, 220, 190), width=5)


LEADS = [
    (1, "candles", "UKRAINE - WAR", "Kyiv holds a day of mourning for 13 killed",
     "Flags at half-mast Friday after 2-3 Dec strikes hit homes, Obolon mall.",
     "Zelenskyy seeks more interceptors as air-defence gaps expose the capital.",
     "Kyiv City Administration - Reuters", "CONFIRMED", GREEN),
    (2, "papua", "INDONESIA - PAPUA", "Papua death toll rises to 62; 11,111 displaced",
     "Friday count: 39 dead in Wamena, 69 injured; unrest since Tuesday.",
     "1,900 extra police deployed; most victims beaten or trapped in fires.",
     "National Police - Reuters - AP", "POLICE COUNT", (150, 96, 20)),
    (3, "tanker", "IRAN - STRAIT OF HORMUZ", "Iran says more tankers hit sea mines",
     "IRGC: tanker caught fire striking a mine Friday. No ship named, unverified.",
     "About a fifth of the world's oil sails through this strait.",
     "IRGC via Al Jazeera - Reuters", "CLAIM", (150, 96, 20)),
]

CARDS = [
    (4, "bank", "INDIA - ECONOMY", "India surprises with a half-point rate hike",
     "More than most forecast; growth outlook raised to 7.5%.", "RBI - Reuters", "OFFICIAL"),
    (5, "train", "N. KOREA - CHINA", "Kim back home by train at dawn",
     "First China state visit ends after Xi talks, Tianjin tour.", "KCNA - Reuters", "OFFICIAL"),
    (6, "blast", "RUSSIA - SAROV", "Blast at nuclear arms centre kills five",
     "Charge self-detonated; officials say no radiation leaked.", "AP - Reuters", "CONFIRMED"),
    (7, "strike", "ITALY - LABOUR", "24-hour general strike stops trains",
     "Unions walk out over living costs; flights, schools hit.", "Transport Ministry", "CONFIRMED"),
    (8, "jobs", "UNITED STATES - JOBS", "US payrolls shrink by 6,000",
     "Forecast +90,000; jobless 4.0%; prior months cut 78,000.", "BLS - AP", "OFFICIAL"),
    (9, "missile", "SAUDI ARABIA - YEMEN", "Saudis down Houthi missile over Riyadh",
     "Intercepted early Friday, Saudi-led coalition says.", "SPA", "OFFICIAL"),
    (10, "heat", "AUSTRALIA - WEATHER", "Sydney heatwave hits 41.7°C",
     "Total fire bans; west passes 40°C in first summer heat.", "BoM", "CONFIRMED"),
    (11, "court", "PHILIPPINES - POLITICS", "Sara Duterte takes the stand",
     "Vice-president testifies at her impeachment trial.", "Philstar", "CONFIRMED"),
    (12, "ai", "UNITED STATES - TECH", "AI stocks slide on OpenAI report",
     "WSJ: revenue ~20% below goal; Nvidia shares drag.", "WSJ - Reuters", "CONFIRMED"),
    (13, "scales", "HONG KONG - COURTS", "Abby Choi killers get life sentences",
     "Ex-husband, father, brother convicted of 2023 murder.", "BBC - NBC", "CONFIRMED"),
]

BRIEFS = [
    ("US", "Bolton jailed 6 months, fined $2.25m"),
    ("US", "Trump breaks ground: TSMC $265bn Phoenix"),
    ("CHESS", "Title Game 9: Sindarov leads Gukesh 5-3"),
    ("GAMBIA", "Vote eve: Barrow seeks third term Sat"),
    ("URUGUAY", "Mercosur summit; Milei, Lula due to meet"),
    ("UGANDA", "Kampala farewell to Chameleone"),
    ("S. KOREA", "Yoon drone-case term cut to 23 years"),
    ("AUSTRALIA", "Woolworths discounts misled: court"),
    ("FOOTBALL", "Yamal out to Jan; COSAFA U-17 opens"),
    ("FAITH", "Hanukkah first candle lit at sundown"),
    ("ICC", "Duterte trial day 5: ex-rapporteur testifies"),
    ("S. AFRICA", "Storm warnings issued for eight provinces"),
]

NUMBERS = [
    ("62", "dead in Papua unrest"),
    ("13", "civilians mourned in Kyiv"),
    ("6.00%", "India repo, +0.50 pt"),
    ("-6,000", "US payrolls vs +90k seen"),
    ("41.7°C", "Sydney Airport heat"),
    ("5-3", "Sindarov's chess lead"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 94], fill=NAVY)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=font(SANS_B, 14), fill=GOLD)
    right = "25 STORIES - 6 CONTINENTS - EACH DATED 4 DEC"
    d.text((W - 16 - d.textlength(right, font=font(SANS_B, 13)), 9), right,
           font=font(SANS_B, 13), fill=(220, 226, 238))
    d.text((14, 26), "Friday 4 December 2026", font=font(SERIF, 56),
           fill=(255, 255, 255))
    d.rectangle([0, 94, W, 120], fill=(252, 250, 242))
    d.text((16, 99),
           "Kyiv mourns - Papua toll 62 - Iran's mine claim - India hikes - "
           "Bolton jailed 6 months",
           font=font(SERIF_I, 17), fill=RED)

    # Numbers strip
    d.rounded_rectangle([14, 126, W - 14, 172], radius=6, fill=CARD, outline=LINE)
    d.text((24, 133), "FRIDAY", font=font(SANS_B, 13), fill=RED)
    d.text((24, 150), "IN NUMBERS", font=font(SANS_B, 13), fill=RED)
    col_w = (W - 28 - 104) / 6
    for i, (value, label) in enumerate(NUMBERS):
        x = 118 + i * col_w
        if i:
            d.line([x - 8, 134, x - 8, 164], fill=LINE, width=1)
        d.text((x, 131), value, font=font(SANS_B, 23), fill=INK)
        text_block(d, x, 157, label, font(SANS, 10), col_w - 12, fill=GREY,
                   leading=11)

    # Lead stories
    lead_y, lead_h = 178, 252
    lead_w = (W - 28 - 16) // 3
    for i, (num, kind, kicker, head, body, why, source, tag, colour) in enumerate(LEADS):
        x = 14 + i * (lead_w + 8)
        d.rounded_rectangle([x, lead_y, x + lead_w, lead_y + lead_h], radius=6,
                            fill=CARD, outline=LINE)
        scene(d, kind, x + 2, lead_y + 2, lead_w - 4, 62)
        pin(d, x + 18, lead_y + 18, num)
        y = lead_y + 70
        d.text((x + 12, y), kicker, font=font(SANS_B, 12), fill=RED)
        y = text_block(d, x + 12, y + 16, head, font(SERIF, 25), lead_w - 24,
                       leading=28)
        y = text_block(d, x + 12, y + 3, body, font(SANS, 14), lead_w - 24,
                       leading=17)
        d.rectangle([x + 12, lead_y + lead_h - 58, x + 15, lead_y + lead_h - 30],
                    fill=RED)
        text_block(d, x + 21, lead_y + lead_h - 59, "WHY IT MATTERS  " + why,
                   font(SANS, 12), lead_w - 36, leading=14)
        d.text((x + 12, lead_y + lead_h - 20), source, font=font(SANS, 11),
               fill=GREY)
        badge(d, x + lead_w - 10, lead_y + lead_h - 6, tag, colour)

    # Ten pictured cards
    card_w = (W - 28 - 32) // 5
    for idx, (num, kind, kicker, head, body, source, tag) in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x = 14 + col * (card_w + 8)
        y = 436 + row * 160
        d.rounded_rectangle([x, y, x + card_w, y + 154], radius=6, fill=CARD,
                            outline=LINE)
        scene(d, kind, x + 2, y + 2, card_w - 4, 48)
        pin(d, x + 16, y + 16, num)
        d.text((x + 10, y + 54), kicker, font=font(SANS_B, 10), fill=RED)
        yy = text_block(d, x + 10, y + 68, head, font(SERIF, 18), card_w - 20,
                        leading=20)
        text_block(d, x + 10, yy + 2, body, font(SANS, 12), card_w - 20,
                   leading=14)
        d.text((x + 10, y + 138), source, font=font(SANS, 10), fill=GREY)
        badge(d, x + card_w - 8, y + 150, tag,
              GREEN if tag != "CLAIM" else (150, 96, 20))

    # Bottom: map + briefs
    bot_y, bot_h = 756, 190
    d.rounded_rectangle([14, bot_y, 314, bot_y + bot_h], radius=6, fill=CARD,
                        outline=LINE)
    d.text((24, bot_y + 8), "WHERE IT HAPPENED - PINS 1-13",
           font=font(SANS_B, 12), fill=RED)
    land = (122, 158, 110)
    blobs = [
        [(30, 850), (70, 822), (118, 826), (112, 862), (76, 878), (44, 872)],
        [(96, 888), (122, 884), (130, 918), (108, 938), (94, 916)],
        [(150, 824), (196, 818), (210, 844), (184, 866), (156, 856)],
        [(164, 872), (200, 868), (208, 906), (182, 930), (164, 904)],
        [(214, 820), (286, 822), (300, 856), (262, 880), (222, 862)],
        [(256, 896), (296, 892), (302, 918), (268, 926), (254, 914)],
    ]
    for blob in blobs:
        d.polygon(blob, fill=land)
    pin_xy = [(182, 838), (272, 886), (212, 862), (238, 868), (274, 844),
              (200, 830), (170, 852), (70, 852), (196, 878), (292, 914),
              (262, 876), (52, 866), (252, 862)]
    for i, (px, py) in enumerate(pin_xy, 1):
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED)
        fnt = font(SANS_B, 10)
        label = str(i)
        d.text((px - d.textlength(label, font=fnt) / 2, py - 6), label,
               font=fnt, fill=(255, 255, 255))

    bx = 322
    d.rounded_rectangle([bx, bot_y, W - 14, bot_y + bot_h], radius=6, fill=CARD,
                        outline=LINE)
    d.text((bx + 12, bot_y + 8), "ALSO ON FRIDAY 4 DECEMBER - 12 MORE",
           font=font(SANS_B, 13), fill=RED)
    half = (W - 14 - bx - 24) / 2
    for i, (place, brief) in enumerate(BRIEFS):
        col, row = divmod(i, 6)
        x = bx + 12 + col * (half + 8)
        y = bot_y + 32 + row * 26
        d.text((x, y), place, font=font(SANS_B, 12), fill=RED)
        pw = d.textlength(place + "  ", font=font(SANS_B, 12))
        text_block(d, x + pw, y, brief, font(SANS, 13), half - pw, leading=15)

    # Date-check footer
    d.rectangle([0, 952, W, H], fill=NAVY)
    d.text((14, 958),
           "DATE CHECK - not 4 December, so left out: Gonzalez lands in Caracas "
           "(3 Dec) - Gaza force announced (3 Dec)",
           font=font(SANS_B, 13), fill=(250, 220, 140))
    d.text((14, 978),
           "Ethiopia presidency vote (3 Dec) - Nvidia Senate hearing (3 Dec) - "
           "Bitcoin plunge (3 Dec) - England flu record (3 Dec)",
           font=font(SANS_B, 13), fill=(250, 220, 140))
    d.text((14, 1000),
           "CONFIRMED 2+ outlets - OFFICIAL government or court record - CLAIM "
           "one side, unverified - drawings are illustrations, not photos",
           font=font(SANS, 12), fill=(220, 226, 238))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
