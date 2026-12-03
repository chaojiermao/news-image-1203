#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up the world news of
Thursday 3 December 2026. All artwork is drawn with Pillow shapes and text;
no downloaded images or external assets. Deterministic: same input, same bytes.

Facts checked against reporting of 2-3 Dec 2026 (Copernicus/AFP, CNN, AP,
Reuters, Yonhap, BBC, Times of India): November 2026 the first month above
2C (2.05C vs 1850-1900; old record Dec 2023, 1.78C; 15 days above 2C, 28 Nov
2.30C); Senate passes Epstein Files Transparency Act II by unanimous
consent, House 419-4; Trump clears Syria for US military aid (determination
dated 20 Nov, published 2 Dec); Kim ends first state visit to China in 44
years; UK to pare back jury trials (backlog ~80,000); Lok Sabha passes
delimitation bills 363-166 (550 to 850 seats, 33% women's quota); 224 dead
in the Mauritania migrant boat sinking (395 aboard, 171 survived).
Markets are Wednesday 2 Dec closes, labelled (WED)."""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 28)
BLUE = (28, 68, 128)
TEAL = (14, 110, 110)
GOLD = (176, 132, 30)
GREY = (96, 92, 84)
LIGHT = (233, 227, 212)
DARKBAND = (24, 24, 28)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns the lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, max_w, leading, color=INK):
    """Draw a wrapped paragraph; return the y after the last line."""
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def rule(d, x0, y, x1, width=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(d, x, y, label, color=RED):
    f = font(SANS_B, 15)
    d.text((x, y), label, font=f, fill=color)
    return y + 21


def headline(d, x, y, text, size, max_w, color=INK, leading=None):
    f = font(SERIF_B, size)
    lead = leading or int(size * 1.12)
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += lead
    return y


def story_box(d, x, y, w, h, tag, head, body, motif):
    """One boxed story: kicker, headline, body, small drawn motif at right."""
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1)
    pad = 12
    tx, ty = x + pad, y + 10
    ty = kicker(d, tx, ty, tag)
    motif(d, x + w - 52, y + 8)
    ty = headline(d, tx, ty, head, 21, w - 2 * pad - 46)
    para(d, tx, ty + 2, body, font(SANS, 14), w - 2 * pad, 18)


def motif_files(d, x, y):
    """A folder of files (Epstein records)."""
    d.rectangle([x + 4, y + 12, x + 36, y + 36], outline=INK, width=2)
    d.polygon([(x + 4, y + 12), (x + 14, y + 4), (x + 24, y + 4), (x + 24, y + 12)], outline=INK)
    for i in range(3):
        d.line([(x + 9, y + 18 + i * 6), (x + 31, y + 18 + i * 6)], fill=INK, width=1)


def motif_crescent(d, x, y):
    """Crescent and star (Syria)."""
    d.ellipse([x + 6, y + 6, x + 34, y + 34], fill=TEAL)
    d.ellipse([x + 13, y + 6, x + 41, y + 34], fill=PAPER)
    d.ellipse([x + 17, y + 17, x + 23, y + 23], fill=RED)


def motif_train(d, x, y):
    """A locomotive (Kim's armoured train)."""
    d.rectangle([x + 4, y + 14, x + 36, y + 32], fill=INK)
    d.rectangle([x + 24, y + 6, x + 36, y + 14], fill=INK)
    d.rectangle([x + 8, y + 18, x + 18, y + 25], fill=PAPER)
    for cx in (x + 12, x + 22, x + 32):
        d.ellipse([cx - 4, y + 32, cx + 4, y + 40], outline=INK, width=2)
    d.line([(x, y + 40), (x + 40, y + 40)], fill=GREY, width=1)


def motif_scales(d, x, y):
    """Scales of justice (UK jury trials)."""
    d.line([(x + 20, y + 4), (x + 20, y + 34)], fill=INK, width=2)
    d.line([(x + 6, y + 10), (x + 34, y + 10)], fill=INK, width=2)
    d.arc([x + 2, y + 10, x + 14, y + 22], 0, 180, fill=INK, width=2)
    d.arc([x + 26, y + 10, x + 38, y + 22], 0, 180, fill=INK, width=2)
    d.line([(x + 12, y + 34), (x + 28, y + 34)], fill=INK, width=2)


def motif_dome(d, x, y):
    """A domed parliament building (India)."""
    d.arc([x + 10, y + 4, x + 30, y + 22], 180, 360, fill=INK, width=2)
    d.line([(x + 20, y + 2), (x + 20, y + 6)], fill=INK, width=2)
    d.rectangle([x + 6, y + 22, x + 34, y + 36], outline=INK, width=2)
    for cx in (x + 12, x + 20, x + 28):
        d.line([(cx, y + 25), (cx, y + 33)], fill=INK, width=2)


def motif_boat(d, x, y):
    """A small boat on waves (Mauritania)."""
    d.polygon([(x + 4, y + 16), (x + 36, y + 16), (x + 30, y + 28), (x + 10, y + 28)], fill=INK)
    d.line([(x + 20, y + 16), (x + 20, y + 4)], fill=INK, width=2)
    d.polygon([(x + 20, y + 4), (x + 20, y + 14), (x + 30, y + 14)], fill=RED)
    for wy in (y + 34, y + 39):
        pts = []
        for i in range(41):
            pts.append((x + i, wy + (3 if i % 10 < 5 else -3)))
        d.line(pts, fill=BLUE, width=1)


def anomaly_chart(d, x, y, w):
    """Bar chart of monthly global temperature anomalies (deg C vs 1850-1900)."""
    f_title = font(SANS_B, 12)
    d.text((x, y), "GLOBAL TEMPERATURE, °C ABOVE 1850–1900", font=f_title, fill=GREY)
    base_y = y + 108
    scale = 38  # px per degree C
    # 2.0C threshold line
    ty = base_y - int(2.0 * scale)
    d.line([(x, ty), (x + w, ty)], fill=RED, width=2)
    lab = "PARIS LIMIT 2.0°C"
    d.text((x + w - d.textlength(lab, font=f_title), ty - 16), lab, font=f_title, fill=RED)
    bars = [("DEC 2023", 1.78, BLUE), ("OCT 2026", 1.75, GREY), ("NOV 2026", 2.05, RED)]
    bw, gap = 62, 26
    bx = x + 8
    for label, val, color in bars:
        bh = int(val * scale)
        d.rectangle([bx, base_y - bh, bx + bw, base_y], fill=color)
        # value label inside the bar top, in white
        f_num = font(SANS_B, 15)
        num = f"{val:.2f}°"
        d.text((bx + bw // 2 - d.textlength(num, font=f_num) // 2, base_y - bh + 6),
               num, font=f_num, fill=(247, 243, 232))
        f_lab = font(SANS_B, 12)
        d.text((bx + bw // 2 - d.textlength(label, font=f_lab) // 2, base_y + 6),
               label, font=f_lab, fill=INK)
        bx += bw + gap
    d.text((x, base_y + 26), "Nov 2026: first month ever above 2°C.",
           font=font(SANS, 13), fill=INK)
    d.text((x, base_y + 44), "28 Nov hit 2.30°C — the hottest day measured.",
           font=font(SANS, 13), fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    X1 = W - M

    # ---- Masthead ----
    d.text((M, 22), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 58), fill=INK)
    rule(d, M, 96, X1, 3)
    d.text((M, 104), "THURSDAY, 3 DECEMBER 2026", font=font(SANS_B, 17), fill=RED)
    d.text((X1 - 330, 104), "ONE DAY  •  ONE PAGE  •  THE WORLD", font=font(SANS_B, 15), fill=GREY)
    rule(d, M, 130, X1, 1)

    # ---- Lead story: the 2C month ----
    ly = 142
    kicker(d, M, ly, "CLIMATE  •  A FIRST IN RECORDED HISTORY")
    y = headline(d, M, ly + 24, "NOVEMBER: THE FIRST MONTH ABOVE 2°C", 40, 952)
    # anomaly chart, right column
    chart_x, chart_w = 668, 284
    anomaly_chart(d, chart_x, ly + 84, chart_w)
    # lead body, left column
    body = ("November 2026 was the first month on record with the global average "
            "temperature more than 2°C above pre-industrial levels, data from the "
            "EU's Copernicus service show: 2.05°C, beating the old record — "
            "December 2023's 1.78°C — by 0.27°C. Fifteen days in the month topped "
            "2°C, and 28 November reached 2.30°C, the hottest day ever measured. "
            "A record-strong El Niño helped drive the heat.")
    para(d, M, y + 4, body, font(SANS, 16), 610, 21)

    rule(d, M, 412, X1, 2)

    # ---- Story grid: 2 columns x 3 rows ----
    gx, gy = M, 420
    cw, ch, gap = 464, 146, 10
    stories = [
        ("UNITED STATES  •  EPSTEIN FILES", "EPSTEIN BILL GOES TO TRUMP",
         "The Senate passed the Epstein Files Transparency Act II unanimously, "
         "a day after the House voted 419-4. It lets survivors and state "
         "attorneys sue the Justice Department for withheld files. Trump has "
         "not said if he will sign.",
         motif_files),
        ("MIDDLE EAST  •  SYRIA", "US MILITARY AID FOR SYRIA",
         "A presidential determination dated 20 November, published on "
         "Wednesday, declares Syria eligible for US military aid, arms and "
         "defence services — another step in normalising ties with Damascus. "
         "It names no weapons and no sums.",
         motif_crescent),
        ("ASIA  •  CHINA – NORTH KOREA", "KIM ENDS CHINA STATE VISIT",
         "Kim Jong Un ended his first state visit to China — the first by a "
         "North Korean leader in 44 years — after talks and tea with Xi Jinping. "
         "His train left Beijing for Tianjin ahead of his expected return home "
         "on Thursday.",
         motif_train),
        ("BRITAIN  •  JUSTICE", "UK TO PARE BACK JURY TRIALS",
         "Britain will cut jury trials to clear a backlog of about 80,000 "
         "cases, the government announced: crimes likely to draw up to three "
         "years in jail will be heard by a judge alone, and magistrates will "
         "be able to jail for up to 18 months.",
         motif_scales),
        ("INDIA  •  PARLIAMENT", "INDIA EXPANDS PARLIAMENT",
         "The Lok Sabha passed delimitation bills 363-166, raising its maximum "
         "strength from 550 to 850 seats, every state's seats up 50% and shares "
         "frozen until 2051 — clearing the way for a 33% women's quota. The "
         "Rajya Sabha is next.",
         motif_dome),
        ("AFRICA  •  MIGRATION", "224 DEAD IN BOAT SINKING",
         "At least 224 people died when a boat carrying 395 migrants from "
         "Senegal to Spain's Canary Islands capsized off Mauritania near "
         "Nouadhibou, officials said; 171 survived. It is one of the "
         "deadliest wrecks on the Atlantic route.",
         motif_boat),
    ]
    for i, (tag, head, body, motif) in enumerate(stories):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + 14)
        story_box(d, x, y, cw, ch, tag, head, body, motif)

    # ---- In brief ----
    by = gy + 3 * ch + 2 * 14 + 10
    rule(d, M, by, X1, 2)
    d.text((M, by + 8), "IN BRIEF", font=font(SANS_B, 15), fill=RED)
    d.text((X1 - 330, by + 10), "Drawn with Pillow — figures as reported 3 Dec 2026.",
           font=font(SANS, 11), fill=GREY)
    brief = ("Steinmeier begins the first German state visit to Britain in 27 years  •  "
             "US Supreme Court split on assault-weapons bans  •  Oxford names “slopaganda” "
             "Word of the Year  •  More Hormuz mine strikes reported  •  Nvidia chief "
             "grilled over chips in China")
    para(d, M, by + 30, brief, font(SANS, 14), 952, 18)

    # ---- Markets strip ----
    my = by + 76
    d.rectangle([M, my, X1, my + 48], fill=DARKBAND)
    d.text((M + 12, my + 7),
           "S&P 500 7,401.26, -0.04% (WED)  •  DOW 51,257.32, +0.63% — SEVENTH STRAIGHT GAIN",
           font=font(SANS_B, 14), fill=(247, 243, 232))
    d.text((M + 12, my + 27),
           "GOLD $3,651.90, +1.43% (WED)  •  BRENT $95.33, +0.57%  •  US 10-YEAR 5.08%",
           font=font(SANS_B, 14), fill=(247, 243, 232))

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
