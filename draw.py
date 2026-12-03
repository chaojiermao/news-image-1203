#!/usr/bin/env python3
"""Draw the 3 December 2026 front page and save it as entry.png.

A single 1024x1024 newspaper page: masthead, lead climate story with a
small bar chart, six further stories, an in-brief column and a markets
strip. Everything is drawn with Pillow; no outside images or fonts beyond
the system DejaVu faces are used.
"""

import os
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 42
CONTENT = PAGE - 2 * MARGIN

PAPER = (248, 244, 234)
INK = (26, 26, 26)
FADED = (92, 88, 80)
RULE = (26, 26, 26)
ACCENT = (140, 47, 27)
BAR_GREY = (150, 146, 136)
BAND = (24, 32, 48)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    """Load a TrueType face, falling back to Pillow's built-in font."""
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def wrap(draw, text, face, width):
    """Split text into lines that fit inside width pixels."""
    lines = []
    for chunk in text.split("\n"):
        words = chunk.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = current + " " + word
            if draw.textlength(trial, font=face) <= width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def para(draw, x, y, text, face, width, leading):
    """Draw a wrapped paragraph; return the y just below its last line."""
    for line in wrap(draw, text, face, width):
        draw.text((x, y), line, font=face, fill=INK)
        y += leading
    return y


def rule(draw, x0, x1, y, weight=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=weight)


def masthead(draw):
    """Title, dateline and the double rule underneath."""
    draw.rectangle([14, 14, PAGE - 15, PAGE - 15], outline=INK, width=3)
    rule(draw, MARGIN, PAGE - MARGIN, 30, 3)
    title = font(SERIF_BOLD, 56)
    draw.text((PAGE // 2, 44), "THE WORLD IN ONE PAGE",
              font=title, fill=INK, anchor="ma")
    date = font(SERIF, 20)
    draw.text((PAGE // 2, 108), "Thursday, 3 December 2026",
              font=date, fill=INK, anchor="ma")
    rule(draw, MARGIN, PAGE - MARGIN, 138, 2)
    rule(draw, MARGIN, PAGE - MARGIN, 143, 1)


def lead(draw):
    """Headline across the page, then body left and chart right."""
    kicker = font(SANS_BOLD, 15)
    draw.text((MARGIN, 152), "LEAD STORY  ·  CLIMATE",
              font=kicker, fill=ACCENT)
    head = font(SERIF_BOLD, 40)
    draw.text((MARGIN, 172), "NOVEMBER: THE FIRST MONTH",
              font=head, fill=INK)
    draw.text((MARGIN, 216), "ABOVE 2°C",
              font=head, fill=ACCENT)
    body = (
        "November 2026 averaged 2.05\u00b0C above the 1850\u20131900 average, "
        "Copernicus data show \u2014 the first month ever measured above "
        "2\u00b0C, beating December 2023's 1.78\u00b0C by 0.27\u00b0C. Fifteen days "
        "topped 2\u00b0C; 28 November, at 2.30\u00b0C, was the hottest day on "
        "record. A record-strong El Ni\u00f1o helped drive the heat."
    )
    body_face = font(SERIF, 18)
    para(draw, MARGIN, 272, body, body_face, 578, 25)
    caption = font(SANS, 13)
    draw.text((MARGIN, 428),
              "Source: Copernicus Climate Change Service.",
              font=caption, fill=FADED)
    chart(draw, 648, 272, 334, 180)


def chart(draw, x, y, width, height):
    """Bar chart of the three warmest monthly anomalies."""
    draw.rectangle([x, y, x + width, y + height], outline=INK, width=2)
    title = font(SANS_BOLD, 13)
    draw.text((x + width // 2, y + 10), "WARMEST MONTHS ON RECORD",
              font=title, fill=INK, anchor="ma")
    sub = font(SANS, 12)
    draw.text((x + width // 2, y + 30), "Anomaly vs 1850\u20131900, \u00b0C",
              font=sub, fill=FADED, anchor="ma")
    base = y + height - 38
    top = y + 70
    scale = (base - top) / 2.4
    limit_y = base - int(2.0 * scale)
    # Legend row: a dashed sample plus its meaning, kept clear of the bars.
    for dx in range(0, 28, 8):
        draw.line([(x + 52 + dx, y + 54), (x + 52 + dx + 5, y + 54)],
                  fill=ACCENT, width=2)
    legend = font(SANS, 12)
    draw.text((x + 88, y + 46), "dashed line = 2.0\u00b0C Paris limit",
              font=legend, fill=ACCENT)
    # Paris-limit line, dashed.
    for dx in range(0, width - 20, 12):
        draw.line([(x + 10 + dx, limit_y), (x + 10 + dx + 7, limit_y)],
                  fill=ACCENT, width=2)
    entries = [("Dec 2023", 1.78, BAR_GREY),
               ("Oct 2026", 1.75, BAR_GREY),
               ("Nov 2026", 2.05, ACCENT)]
    slot = width // 3
    bar_w = 58
    for i, (name, value, colour) in enumerate(entries):
        cx = x + slot * i + slot // 2
        bar_h = int(value * scale)
        draw.rectangle([cx - bar_w // 2, base - bar_h,
                        cx + bar_w // 2, base], fill=colour)
        # Value inside the top of its bar, clear of the limit line.
        val = font(SANS_BOLD, 13)
        val_fill = (248, 244, 234) if colour == ACCENT else INK
        draw.text((cx, base - bar_h + 6), "%.2f" % value,
                  font=val, fill=val_fill, anchor="ma")
        name_face = font(SANS, 12)
        draw.text((cx, base + 6), name, font=name_face, fill=INK,
                  anchor="ma")
    rule(draw, x + 10, x + width - 10, base, 2)


def stories(draw):
    """Six further stories in two columns and three rows."""
    head = font(SANS_BOLD, 15)
    draw.text((MARGIN, 470), "MORE OF THE DAY",
              font=head, fill=INK)
    rule(draw, MARGIN, PAGE - MARGIN, 492, 2)
    items = [
        ("EPSTEIN FILES BILL PASSES SENATE",
         "A day after the House voted 419\u20134, the Senate passed the "
         "Epstein Files Transparency Act II unanimously, sending the "
         "bill to President Trump."),
        ("US OPENS MILITARY AID TO SYRIA",
         "Washington has opened military assistance to Syria under a "
         "presidential determination dated 20 November, published on "
         "Wednesday."),
        ("KIM ENDS FIRST CHINA STATE VISIT IN 44 YEARS",
         "Kim Jong Un ended the first state visit to China by a North "
         "Korean leader in 44 years, after talks and tea with "
         "Xi Jinping."),
        ("BRITAIN TO PARE BACK JURY TRIALS",
         "Britain plans to pare back jury trials to clear a backlog of "
         "about 80,000 cases waiting to be heard."),
        ("INDIA VOTES TO EXPAND PARLIAMENT",
         "The Lok Sabha passed delimitation bills 363\u2013166, lifting "
         "seats from 550 to 850, with a 33% quota for women."),
        ("224 DEAD AS MIGRANT BOAT SINKS",
         "A migrant boat sank off Mauritania with 395 people aboard. "
         "Only 171 survived; 224 died."),
    ]
    col_w = (CONTENT - 24) // 2
    row_h = 94
    title_face = font(SANS_BOLD, 16)
    body_face = font(SERIF, 14)
    for index, (headline, body) in enumerate(items):
        col = index % 2
        row = index // 2
        x = MARGIN + col * (col_w + 24)
        y = 506 + row * row_h
        # Shorten the one headline that would spill past its column.
        while draw.textlength(headline, font=title_face) > col_w:
            headline = headline.rsplit(" ", 1)[0]
        draw.text((x, y), headline, font=title_face, fill=INK)
        para(draw, x, y + 24, body, body_face, col_w, 19)


def briefs(draw):
    """The in-brief list, five short items."""
    head = font(SANS_BOLD, 15)
    draw.text((MARGIN, 800), "IN BRIEF", font=head, fill=INK)
    rule(draw, MARGIN, PAGE - MARGIN, 822, 2)
    notes = [
        "Steinmeier begins the first German state visit to Britain in 27 years.",
        "US Supreme Court split over assault-weapons bans.",
        "Oxford names \u201cslopaganda\u201d its Word of the Year.",
        "More mine strikes reported near the Strait of Hormuz.",
        "Nvidia chief grilled over chips in China.",
    ]
    face = font(SERIF, 14)
    y = 832
    for note in notes:
        draw.text((MARGIN, y), "\u2022  " + note, font=face, fill=INK)
        y += 20


def markets(draw):
    """Dark strip with Wednesday's closing prices."""
    top = 936
    draw.rectangle([MARGIN, top, PAGE - MARGIN, top + 40], fill=BAND)
    text = (
        "MARKETS \u00b7 WED 2 DEC   "
        "S&P 500  7,401.26  \u22120.04%      "
        "DOW  51,257.32  +0.63%  (7TH STRAIGHT GAIN)      "
        "GOLD  $3,651.90  +1.43%      "
        "BRENT  $95.33  +0.57%      "
        "US 10-YR  5.08%"
    )
    # Shrink the strip until it fits inside the band.
    size = 13
    strip = font(SANS_BOLD, size)
    while size > 9 and draw.textlength(text, font=strip) > CONTENT - 16:
        size -= 1
        strip = font(SANS_BOLD, size)
    draw.text((PAGE // 2, top + 20), text, font=strip,
              fill=(248, 244, 234), anchor="mm")
    foot = font(SANS, 11)
    draw.text((PAGE // 2, 994),
              "All events 3 December 2026  ·  Market closes Wednesday 2 December 2026",
              font=foot, fill=FADED, anchor="ma")


def main():
    page = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(page)
    masthead(draw)
    lead(draw)
    stories(draw)
    briefs(draw)
    markets(draw)
    here = os.path.dirname(os.path.abspath(__file__))
    page.save(os.path.join(here, "entry.png"))


if __name__ == "__main__":
    main()
