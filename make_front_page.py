"""Draw a one-page newspaper front for Sunday 29 November 2026.

The page is a single 1024x1024 image: a masthead, a lead story with a
small ballot-box drawing, four shorter stories in two rows of two, and
a dark strip at the foot with the day's remaining headlines. Pillow
draws everything, so running this script twice gives identical bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 46

CREAM = (248, 243, 232)
INK = (24, 22, 18)
GREY = (96, 89, 76)
RED = (148, 30, 22)
NAVY = (22, 28, 42)
SKY = (203, 213, 224)
OFFWHITE = (240, 236, 224)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, width):
    """Break text into as few lines as fit inside width pixels."""
    lines, line = [], ""
    for word in text.split(" "):
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def story_block(draw, x, y, width, kicker, headline, deck, head_size=34):
    """Draw one story: red kicker, bold headline, serif deck."""
    draw.text((x, y), kicker, font=font("DejaVuSans-Bold.ttf", 19), fill=RED)
    y += 30
    head_font = font("DejaVuSerif-Bold.ttf", head_size)
    for line in wrap(draw, headline, head_font, width):
        draw.text((x, y), line, font=head_font, fill=INK)
        y += head_size + 7
    y += 4
    deck_font = font("DejaVuSerif.ttf", 20)
    for line in wrap(draw, deck, deck_font, width):
        draw.text((x, y), line, font=deck_font, fill=INK)
        y += 27
    return y


def ballot_box(draw, x, y, size):
    """A ballot box with a paper slip going in, drawn beside the lead."""
    draw.rounded_rectangle((x, y, x + size, y + size), radius=14,
                           fill=SKY, outline=INK, width=3)
    # The paper slip, tilted as it slides into the slot.
    draw.polygon([(x + 62, y + 18), (x + 96, y + 14), (x + 92, y + 62),
                  (x + 58, y + 66)], fill=OFFWHITE, outline=INK)
    for ly in (30, 40, 50):
        draw.line((x + 66, y + ly, x + 90, y + ly - 2), fill=INK, width=2)
    # The box, with a slot on top and a red cross on its face.
    draw.rectangle((x + 28, y + 66, x + 122, y + 128), fill=NAVY,
                   outline=INK, width=3)
    draw.rectangle((x + 52, y + 66, x + 98, y + 72), fill=CREAM)
    draw.line((x + 66, y + 82, x + 76, y + 96), fill=RED, width=5)
    draw.line((x + 88, y + 80, x + 72, y + 108), fill=RED, width=5)
    # Three ticks underneath, one for each ballot counted.
    for tx in (44, 75, 106):
        draw.line((x + tx, y + 136, x + tx + 6, y + 142), fill=INK, width=3)
        draw.line((x + tx + 6, y + 142, x + tx + 16, y + 128), fill=INK,
                  width=3)


LEAD_STORY = {
    "kicker": "SPAIN",
    "headline": "SPAIN VOTES IN SNAP ELECTION",
    "deck": ("Spaniards vote on Sunday in a snap general election "
             "called by Prime Minister Pedro Sanchez. Polls put the "
             "conservative People's Party and the far-right Vox on "
             "course for a majority if they govern together."),
    "head_size": 44,
}

STORY_GRID = [
    [
        {"kicker": "TAIWAN",
         "headline": "KMT HOLDS TAIPEI IN LOCAL VOTE",
         "deck": ("Taiwan voted for mayors and county chiefs on "
                  "Saturday. The opposition Kuomintang held Taipei "
                  "and New Taipei, though the ruling party gained "
                  "seats elsewhere."),
         "head_size": 34},
        {"kicker": "NEW ZEALAND",
         "headline": "COALITION LOSES ITS MAJORITY",
         "deck": ("New Zealand's ruling coalition fell short of a "
                  "majority in the election and is seeking support "
                  "from a centrist party to stay in government."),
         "head_size": 34},
    ],
    [
        {"kicker": "NORTH KOREA",
         "headline": "SEOUL WATCHES FOR KIM CHINA TRIP",
         "deck": ("South Korea is monitoring signs of a possible "
                  "visit to China by North Korean leader Kim Jong "
                  "Un, Seoul said on Saturday."),
         "head_size": 31},
        {"kicker": "PERU",
         "headline": "FLOODS SWAMP CITIES; 8 DIE IN CRASH",
         "deck": ("El Nino-linked flooding swamped cities in Peru, "
                  "and eight people were killed in a military "
                  "helicopter crash in the same country."),
         "head_size": 31},
    ],
]

STRIP_TOP = ("ALSO TODAY  India widens bottled-water crackdown · "
             "UK net migration lowest since 1997")
STRIP_BOTTOM = ("Erdogan approves Mecca defence pact · China tests "
                "Taiwan landing tactics · Lyon dropped by Australia")


def centred(draw, y, text, fnt, fill):
    width = draw.textlength(text, font=fnt)
    draw.text(((PAGE_W - width) / 2, y), text, font=fnt, fill=fill)


def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), CREAM)
    draw = ImageDraw.Draw(page)
    right = PAGE_W - MARGIN

    # Masthead.
    centred(draw, 30, "THE WORLD IN ONE PAGE",
            font("DejaVuSerif-Bold.ttf", 64), INK)
    draw.line((MARGIN, 118, right, 118), fill=INK, width=4)
    draw.line((MARGIN, 126, right, 126), fill=INK, width=1)
    centred(draw, 136, "Sunday, 29 November 2026  ·  One image, "
            "the whole day", font("DejaVuSans.ttf", 19), GREY)

    # Lead story, with the ballot drawing on its right.
    ballot_box(draw, right - 168, 184, 150)
    caption = "Madrid, Spain"
    caption_font = font("DejaVuSans.ttf", 15)
    draw.text((right - draw.textlength(caption, font=caption_font), 340),
              caption, font=caption_font, fill=GREY)
    y = story_block(draw, MARGIN, 178, 730, LEAD_STORY["kicker"],
                    LEAD_STORY["headline"], LEAD_STORY["deck"],
                    LEAD_STORY["head_size"])

    # Four stories in two rows of two columns.
    col_width = 448
    for row in STORY_GRID:
        rule_y = y + 12
        draw.line((MARGIN, rule_y, right, rule_y), fill=INK, width=2)
        top = rule_y + 18
        left_end = story_block(draw, MARGIN, top, col_width, row[0]["kicker"],
                               row[0]["headline"], row[0]["deck"],
                               row[0]["head_size"])
        right_end = story_block(draw, right - col_width, top, col_width,
                                row[1]["kicker"], row[1]["headline"],
                                row[1]["deck"], row[1]["head_size"])
        y = max(left_end, right_end)
    assert y <= 946, "stories overflow the page"

    # Dark strip with the remaining headlines.
    draw.rectangle((0, 958, PAGE_W, PAGE_H), fill=NAVY)
    draw.line((0, 956, PAGE_W, 956), fill=RED, width=2)
    centred(draw, 966, STRIP_TOP,
            font("DejaVuSans-Bold.ttf", 18), (240, 236, 224))
    centred(draw, 996, STRIP_BOTTOM,
            font("DejaVuSans.ttf", 17), (196, 200, 210))

    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(here, "entry.png")
    page.save(out_path, format="PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    print(build_page())
