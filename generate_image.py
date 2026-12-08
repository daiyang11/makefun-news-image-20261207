#!/usr/bin/env python3
"""Build output/entry.png: a 1024x1024 newspaper-style front page summing up
the world news of Monday 7 December 2026. Written fresh for this entry.
Uses Pillow only as a local build tool; the submitted main.py is stdlib-only
and simply copies the finished PNG."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 24, 34)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
TEAL = (14, 110, 105)
GOLD = (176, 124, 24)
GREEN = (27, 94, 52)
GREY = (90, 88, 82)
CARD = (255, 255, 255)
LINE = (200, 192, 175)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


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


def tag(draw, x, y, label, color):
    fnt = font(SANS_B, 15)
    tw = draw.textlength(label, font=fnt)
    draw.rounded_rectangle([x, y, x + tw + 20, y + 26], radius=4, fill=color)
    draw.text((x + 10, y + 4), label, font=fnt, fill=(255, 255, 255))


def card(draw, box, accent, label, headline, body, source):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=CARD, outline=LINE, width=1)
    draw.rectangle([x0, y0, x0 + 7, y1], fill=accent)
    tx = x0 + 22
    inner = x1 - tx - 18
    ty = y0 + 14
    tag(draw, tx, ty, label, accent)
    yy = ty + 36
    for ln in wrap(draw, headline, font(SANS_B, 24), inner):
        draw.text((tx, yy), ln, font=font(SANS_B, 24), fill=INK)
        yy += 28
    yy += 5
    for ln in wrap(draw, body, font(SANS, 18), inner):
        draw.text((tx, yy), ln, font=font(SANS, 18), fill=(52, 52, 52))
        yy += 22
    draw.text((tx, yy + 5), source, font=font(SANS, 14), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((28, 12), "THE WORLD IN ONE PAGE", font=font(SANS_B, 16),
           fill=(214, 178, 90))
    d.text((28, 34), "7 DECEMBER 2026", font=font(SERIF_B, 54), fill=(255, 255, 255))
    d.text((28, 102), "MONDAY  ·  WORLD NEWS IN ONE IMAGE",
           font=font(SANS, 16), fill=(190, 198, 214))
    d.text((W - 28, 102), "FIVE STORIES + SPORT", font=font(SANS_B, 14),
           fill=(214, 178, 90), anchor="ra")

    # --- lead story: Israel ---
    card(d, (28, 146, 996, 330), RED, "ISRAEL  ·  LEAD",
         "Eisenkot forms government — Netanyahu's 19-year rule on the brink",
         "Ex-army chief Gadi Eisenkot told President Herzog on Sunday he has formed "
         "Israel's 38th government. The Knesset votes within a week; if it passes, "
         "Netanyahu leaves after 19 years in power.",
         "Source: Al Jazeera, 7 Dec 2026")

    # --- 2x2 grid ---
    card(d, (28, 344, 506, 542), TEAL, "SAUDI ARABIA",
         "Houthi drone hits Riyadh's Faisaliah Tower",
         "A drone exploded against the tower's east facade on Sunday night. "
         "Limited damage, no injuries — the fifth such strike since November.",
         "Source: Reuters, 7 Dec 2026")
    card(d, (518, 344, 996, 542), NAVY, "UNITED STATES",
         "Schumer: no re-election bid in 2028",
         "Senate Democratic leader Chuck Schumer, 76, will retire when his term "
         "ends in January 2029, closing a near five-decade career.",
         "Source: The Wall Street Journal, 7 Dec 2026")
    card(d, (28, 556, 506, 754), RED, "UKRAINE",
         "Russian strikes kill at least 33 in Ukraine",
         "Weekend attacks hit Kyiv and Zaporizhzhia; fresh strikes on Monday "
         "morning killed two women in Izium, officials said.",
         "Source: UN / situ.news live updates, 7 Dec 2026")
    card(d, (518, 556, 996, 754), GOLD, "UNITED NATIONS",
         "UN seeks $37bn to aid 2027's crises",
         "The UN's humanitarian agency appealed for $37 billion for 2027 as wars, "
         "Ebola and extreme weather drive record needs.",
         "Source: UN OCHA / The National, 7 Dec 2026")

    # --- sport strip ---
    d.rounded_rectangle([28, 768, 996, 864], radius=10, fill=GREEN)
    d.text((48, 782), "SPORT", font=font(SANS_B, 15), fill=(190, 230, 200))
    d.text((48, 802), "Black Ferns Sevens 41–10 Australia",
           font=font(SANS_B, 26), fill=(255, 255, 255))
    d.text((48, 836), "New Zealand win the Cape Town final for their 50th World Series title.",
           font=font(SANS, 15), fill=(214, 235, 218))
    d.text((976, 836), "RNZ, 7 Dec 2026", font=font(SANS, 13),
           fill=(190, 230, 200), anchor="ra")

    # --- footer ---
    d.line([28, 890, 996, 890], fill=LINE, width=2)
    d.text((28, 904), "Sources: Al Jazeera · Reuters · The Wall Street Journal · UN OCHA · RNZ — all reported 7 December 2026.",
           font=font(SANS, 15), fill=GREY)
    d.text((28, 928), "Full story summaries and a dated source table are in README.md. Image compiled from reported news; no events invented.",
           font=font(SANS, 15), fill=GREY)
    d.text((512, 960), "THE WORLD IN ONE PAGE · 7 DECEMBER 2026",
           font=font(SANS_B, 13), fill=GREY, anchor="ma")

    img.save("output/entry.png", optimize=True)
    print("saved output/entry.png")


if __name__ == "__main__":
    main()
