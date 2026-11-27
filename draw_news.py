#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

One-page newspaper: navy masthead, one lead storm story with a drawn
rain cloud, two mid cards and three bottom cards. All text is wrapped by
measured pixel width, and every card asserts its text stays inside it.
Deterministic: no randomness, no network, no timestamps in the image.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (246, 241, 230)
INK = (24, 28, 36)
NAVY = (16, 38, 66)
GOLD = (198, 148, 52)
RED = (168, 38, 30)
TEAL = (18, 96, 104)
CARD = (255, 255, 255)
GREY = (92, 96, 104)
RULE = (210, 200, 178)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by measured width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_card(draw, box, tag, tag_color, title, body, title_size=30, body_size=19):
    """A white card with a coloured tag, wrapped title and body.
    Returns the y just below the body. Asserts nothing leaves the box."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=CARD, outline=RULE, width=2)
    tf = font(SANS_B, 16)
    tag_w = draw.textlength(tag, font=tf) + 18
    draw.rounded_rectangle([x0 + 16, y0 + 14, x0 + 16 + tag_w, y0 + 40],
                           radius=5, fill=tag_color)
    draw.text((x0 + 25, y0 + 18), tag, font=tf, fill=(255, 255, 255))
    tfnt = font(SANS_B, title_size)
    bfnt = font(SANS, body_size)
    inner = x1 - x0 - 32
    tlines = wrap(draw, title, tfnt, inner)
    y = y0 + 54
    for line in tlines:
        draw.text((x0 + 16, y), line, font=tfnt, fill=INK)
        y += title_size + 6
    y += 2
    for line in wrap(draw, body, bfnt, inner):
        draw.text((x0 + 16, y), line, font=bfnt, fill=GREY)
        y += body_size + 5
    assert y <= y1 - 8, f"card overflow: {tag} ends at y={y}, box ends {y1}"
    return y


def draw_cloud(draw, cx, cy, scale, color):
    """A simple rain cloud: three overlapping discs plus a flat base."""
    r = 34 * scale
    for dx, dy, rr in [(-52, 6, 30), (-14, -14, 38), (28, 2, 32), (56, 12, 24)]:
        draw.ellipse([cx + dx * scale - rr * scale, cy + dy * scale - rr * scale,
                      cx + dx * scale + rr * scale, cy + dy * scale + rr * scale],
                     fill=color)
    draw.rectangle([cx - 82 * scale, cy + 8 * scale, cx + 80 * scale,
                    cy + 30 * scale], fill=color)


def draw_plane(draw, x, y, scale, color):
    """A tiny side-view jet silhouette, drawn from polygons."""
    s = scale
    draw.polygon([(x, y), (x + 64 * s, y - 10 * s), (x + 78 * s, y - 4 * s),
                  (x + 64 * s, y + 2 * s), (x + 20 * s, y + 6 * s),
                  (x + 8 * s, y + 16 * s), (x, y + 14 * s)], fill=color)
    draw.polygon([(x + 30 * s, y - 2 * s), (x + 44 * s, y - 22 * s),
                  (x + 52 * s, y - 20 * s), (x + 44 * s, y)], fill=color)
    draw.polygon([(x + 52 * s, y + 2 * s), (x + 64 * s, y + 12 * s),
                  (x + 58 * s, y + 14 * s), (x + 48 * s, y + 4 * s)],
                 fill=color)


def draw_flame(draw, x, y, scale, outer, inner):
    """A small flame: outer teardrop plus a lighter inner teardrop."""
    s = scale
    draw.polygon([(x, y - 46 * s), (x + 20 * s, y - 10 * s),
                  (x + 14 * s, y + 14 * s), (x - 14 * s, y + 14 * s),
                  (x - 20 * s, y - 10 * s)], fill=outer)
    draw.ellipse([x - 20 * s, y - 6 * s, x + 20 * s, y + 16 * s], fill=outer)
    draw.polygon([(x, y - 24 * s), (x + 10 * s, y - 2 * s),
                  (x + 7 * s, y + 12 * s), (x - 7 * s, y + 12 * s),
                  (x - 10 * s, y - 2 * s)], fill=inner)
    draw.ellipse([x - 10 * s, y + 2 * s, x + 10 * s, y + 14 * s], fill=inner)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- masthead -------------------------------------------------------
    draw.rectangle([0, 0, W, 118], fill=NAVY)
    draw.text((32, 18), "THE WORLD IN ONE PAGE",
              font=font(SERIF_B, 52), fill=(255, 255, 255))
    draw.rectangle([32, 92, W - 32, 95], fill=GOLD)
    draw.text((32, 102), "THURSDAY  ·  26 NOVEMBER 2026  ·  SIX STORIES, ONE DAY",
              font=font(SANS_B, 17), fill=(232, 196, 110))

    # --- lead story: Thanksgiving storm ---------------------------------
    lx0, ly0, lx1, ly1 = 32, 134, 992, 396
    draw.rounded_rectangle([lx0, ly0, lx1, ly1], radius=10, fill=CARD,
                           outline=RULE, width=2)
    draw.rounded_rectangle([lx0 + 16, ly0 + 14, lx0 + 16 + 96, ly0 + 40],
                           radius=5, fill=NAVY)
    draw.text((lx0 + 25, ly0 + 18), "LEAD", font=font(SANS_B, 16),
              fill=(255, 255, 255))
    draw.text((lx0 + 16, ly0 + 54), "STORM POSTPONES",
              font=font(SANS_B, 44), fill=INK)
    draw.text((lx0 + 16, ly0 + 104), "MACY'S 100th PARADE",
              font=font(SANS_B, 44), fill=INK)
    body = ("New York calls off the centenary Thanksgiving parade as a "
            "severe storm batters the US East Coast — the first "
            "postponement in the parade's 100-year history.")
    y = ly0 + 168
    for line in wrap(draw, body, font(SANS, 20), 560):
        draw.text((lx0 + 16, y), line, font=font(SANS, 20), fill=GREY)
        y += 26
    assert y <= ly1 - 10, "lead body overflow"
    # rain cloud + balloon on the right of the lead card
    draw_cloud(draw, 830, 220, 1.0, (70, 90, 120))
    for i, xx in enumerate(range(770, 910, 28)):
        draw.line([(xx, 268), (xx - 8, 296)], fill=(70, 110, 150), width=3)
    draw.ellipse([800, 300, 872, 344], fill=RED)
    draw.line([(818, 344), (828, 366)], fill=INK, width=2)
    draw.line([(854, 344), (844, 366)], fill=INK, width=2)
    draw.polygon([(824, 366), (848, 366), (844, 380), (828, 380)], fill=(120, 70, 40))

    # --- middle row ------------------------------------------------------
    draw_card(draw, (32, 412, 504, 648), "TRADE", RED,
              "US TARIFFS HIT BRAZIL",
              "Washington proposes a 10% duty on finished Brazilian "
              "aircraft among surprise new import tariffs; Brazil "
              "protests the move.", title_size=28)
    draw_card(draw, (520, 412, 992, 648), "ASIA", (176, 92, 12),
              "BANGKOK OIL DEPOT BLAST",
              "Flames and black smoke engulf a Bangkok oil depot after "
              "a huge explosion; nine people are hurt, three of them "
              "critically.", title_size=28)
    draw_plane(draw, 400, 600, 0.9, (150, 158, 170))
    draw_flame(draw, 940, 632, 0.65, (214, 96, 20), (244, 178, 44))

    # --- bottom row ------------------------------------------------------
    draw_card(draw, (32, 664, 344, 928), "UK", TEAL,
              "UK MIGRATION AT 30-YEAR LOW",
              "Net migration falls to 77,000 — the lowest since 1997 "
              "outside the Covid years.", title_size=26, body_size=18)
    draw_card(draw, (360, 664, 672, 928), "MIDDLE EAST", (122, 54, 96),
              "IRAN DRONE STRIKE KILLS 2 IN KUWAIT",
              "Two Italians are killed by debris from an Iranian drone "
              "strike in Kuwait, Italy says.", title_size=26, body_size=18)
    draw_card(draw, (688, 664, 992, 928), "SPACE", (24, 68, 120),
              "CHINA LAUNCHES SHENZHOU-24",
              "China launches the Shenzhou-24 crewed spaceship with "
              "three astronauts aboard.", title_size=26, body_size=18)

    # --- footer ----------------------------------------------------------
    draw.rectangle([32, 946, W - 32, 949], fill=RULE)
    draw.text((32, 960), "Six stories reported on 26 November 2026  ·  "
              "Sources: public news wires (AP, Reuters, BBC, Xinhua)",
              font=font(SANS, 16), fill=GREY)
    draw.text((32, 984), "THE WORLD IN ONE PAGE — 26 NOVEMBER 2026",
              font=font(SANS_B, 14), fill=(150, 144, 128))

    img.save(OUT, "PNG")
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()
