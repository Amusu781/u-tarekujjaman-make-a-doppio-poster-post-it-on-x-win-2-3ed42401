#!/usr/bin/env python3
"""Build the Doppio poster for the make.fun bounty
u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.

1080x1350 PNG for X. Uses only the facts in the kit's RULES.txt
(which match heydoppio.com): AI note taker for meetings, classes and
calls; 60+ languages incl. Bangla-English mid-sentence; no bot;
audio not kept; summary + action items right after; speaker labels;
Ask Doppio with timestamped answers; free 2 hours a month, no card.
Logo drawn from the official SVG in RULES.txt, unaltered geometry,
dark-background variant (#3B2C56 -> #F3EEE9). Outfit 700 from Google Fonts.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
OUT = "/home/hatch/workspace/goals/make-fun-additional-bounty-entries/files/makefun-doppio-poster/doppio-poster.png"
FONT = "/home/hatch/workspace/goals/make-fun-additional-bounty-entries/hidden_files/makefun-doppio-poster/Outfit-Variable.ttf"

DARK_TOP = (34, 20, 49)       # #221431
DARK_BOT = (59, 44, 86)       # #3B2C56
CREAM = (243, 238, 233)       # #F3EEE9
CORAL = (240, 102, 74)        # #F0664A
PEACH = (244, 164, 126)       # #F4A47E
MUTED = (198, 184, 214)
DARK_TEXT = (59, 44, 86)
GREY_TEXT = (110, 96, 130)


def font(size, weight=400):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_axes([weight])
    return f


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


def vgrad(size, top, bottom):
    img = Image.new("RGB", size)
    d = ImageDraw.Draw(img)
    for y in range(size[1]):
        t = y / max(1, size[1] - 1)
        d.line([(0, y), (size[0], y)],
               fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img


img = vgrad((W, H), DARK_TOP, DARK_BOT)
d = ImageDraw.Draw(img, "RGBA")

# --- soft decorative circles (echo the logo mark) ---
deco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dd = ImageDraw.Draw(deco)
dd.ellipse([880, -140, 1240, 220], fill=CORAL + (26,))
dd.ellipse([-160, 1080, 260, 1500], fill=PEACH + (22,))
dd.ellipse([930, 620, 1120, 810], fill=(255, 255, 255, 14))
deco = deco.filter(ImageFilter.GaussianBlur(2))
img.paste(deco, (0, 0), deco)
d = ImageDraw.Draw(img, "RGBA")

# --- official Doppio logo, dark-background variant ---
# SVG viewBox 330x100, scale 2.0 -> 660x200, top-left at ((1080-660)//2, 56)
S = 2.0
lx, ly = (W - int(330 * S)) // 2, 56
logo = Image.new("RGBA", (int(330 * S), int(100 * S)), (0, 0, 0, 0))
ld = ImageDraw.Draw(logo)
cx1, cy1, r1 = 42 * S, 46 * S, 26 * S
cx2, cy2, r2 = 62 * S, 58 * S, 22 * S
ld.ellipse([cx1 - r1, cy1 - r1, cx1 + r1, cy1 + r1], fill=CREAM + (255,))
ld.ellipse([cx2 - r2, cy2 - r2, cx2 + r2, cy2 + r2], fill=CORAL + (255,))
# peach overlap clipped to the first circle
clip = Image.new("L", logo.size, 0)
cd = ImageDraw.Draw(clip)
cd.ellipse([cx1 - r1, cy1 - r1, cx1 + r1, cy1 + r1], fill=255)
peach = Image.new("RGBA", logo.size, (0, 0, 0, 0))
pd = ImageDraw.Draw(peach)
pd.ellipse([cx2 - r2, cy2 - r2, cx2 + r2, cy2 + r2], fill=PEACH + (255,))
logo.paste(peach, (0, 0), clip)
# "Doppio" — Outfit 700, 50px * S; second "p" in coral
tf = font(int(50 * S), 700)
x0, baseline = 100 * S, 68 * S
parts = [("Dop", CREAM), ("p", CORAL), ("io", CREAM)]
x = x0
for txt, col in parts:
    ld.text((x, baseline), txt, font=tf, fill=col + (255,), anchor="ls")
    x += ld.textlength(txt, font=tf)
img.paste(logo, (lx, ly), logo)

y = ly + int(100 * S) + 34  # 290

# --- headline ---
hf = font(84, 700)
for line, accent in [("Never take", None), ("notes again.", "notes")]:
    if accent:
        pre, _, post = line.partition(accent)
        w_pre = d.textlength(pre, font=hf)
        w_acc = d.textlength(accent, font=hf)
        w_post = d.textlength(post, font=hf)
        x = (W - (w_pre + w_acc + w_post)) // 2
        d.text((x, y), pre, font=hf, fill=CREAM)
        d.text((x + w_pre, y), accent, font=hf, fill=CORAL)
        d.text((x + w_pre + w_acc, y), post, font=hf, fill=CREAM)
    else:
        d.text((W // 2, y), line, font=hf, fill=CREAM, anchor="ma")
    y += 96
y += 8

# --- subhead ---
sf = font(38, 500)
sub = "Doppio listens, transcribes & summarises in 60+ languages \u2014 even Bangla + English, mid-sentence."
for line in wrap(d, sub, sf, 900):
    d.text((W // 2, y), line, font=sf, fill=PEACH, anchor="ma")
    y += 50
y += 24

# --- notes card (cream) ---
# Height computed from the fixed content steps, background pasted first.
card_x, card_w = 80, W - 160
card_y = y
card_h = 28 + 60 + 22 + 30 + 52 + 30 + 42 + 48 + 30 + 42 + 42 + 28  # 454
card = Image.new("RGBA", (card_w, card_h), (0, 0, 0, 0))
cd = ImageDraw.Draw(card)
cd.rounded_rectangle([0, 0, card_w - 1, card_h - 1], radius=28, fill=CREAM + (255,))
img.paste(card, (card_x, card_y), card)
d = ImageDraw.Draw(img, "RGBA")

cx = card_x + 36
cy = card_y + 28
# header: coral dot + meeting title + "notes ready" pill
d.ellipse([cx, cy + 6, cx + 18, cy + 24], fill=CORAL)
tf_title = font(40, 700)
d.text((cx + 30, cy), "Q4 launch planning", font=tf_title, fill=DARK_TEXT)
pill = "NOTES READY"
pf = font(22, 700)
pw = d.textlength(pill, font=pf) + 28
px = card_x + card_w - 36 - pw
d.rounded_rectangle([px, cy + 2, px + pw, cy + 40], radius=19, fill=CORAL)
d.text((px + pw // 2, cy + 21), pill, font=pf, fill=(255, 255, 255), anchor="mm")
cy += 60
d.line([(cx, cy), (card_x + card_w - 36, cy)], fill=(210, 200, 220), width=2)
cy += 22

lab_f = font(22, 700)
body_f = font(31, 500)
small_f = font(27, 400)
d.text((cx, cy), "S U M M A R Y", font=lab_f, fill=CORAL)
cy += 30
d.text((cx, cy), "Payment flow gets a week of testing before 15 November.",
       font=body_f, fill=DARK_TEXT)
cy += 42 + 10
d.text((cx, cy), "A S K   D O P P I O", font=lab_f, fill=CORAL)
cy += 30
d.text((cx, cy), "\u201cWhat did we decide about payments?\u201d",
       font=body_f, fill=DARK_TEXT)
cy += 42
d.text((cx, cy), "Testing before 15 November.  \u00b7  Source: Product sync \u00b7 12:38",
       font=small_f, fill=GREY_TEXT)
cy += 38 + 10
d.text((cx, cy), "A C T I O N   I T E M S", font=lab_f, fill=CORAL)
cy += 30
d.text((cx, cy), "\u2713  Ready right after the meeting \u2014 who does what,",
       font=body_f, fill=DARK_TEXT)
cy += 42
d.text((cx, cy), "with names and dates.", font=body_f, fill=DARK_TEXT)

y = card_y + card_h + 34

# --- feature chips ---
chip_f = font(32, 700)
chips = ["60+ languages", "No bot joins", "Audio never kept"]
widths = [d.textlength(c, font=chip_f) + 44 for c in chips]
gap = 18
x = (W - (sum(widths) + gap * (len(chips) - 1))) // 2
for c, w in zip(chips, widths):
    d.rounded_rectangle([x, y, x + w, y + 62], radius=31, outline=CREAM, width=2)
    d.text((x + w // 2, y + 31), c, font=chip_f, fill=CREAM, anchor="mm")
    x += w + gap
y += 62 + 30

# --- CTA ---
cta_f = font(44, 700)
cta = "Try free \u2014 heydoppio.com"
cw = d.textlength(cta, font=cta_f) + 72
cx0 = (W - cw) // 2
d.rounded_rectangle([cx0, y, cx0 + cw, y + 88], radius=44, fill=CORAL)
d.text((cx0 + cw // 2, y + 44), cta, font=cta_f, fill=DARK_TEXT, anchor="mm")
y += 88 + 22

ff = font(30, 500)
d.text((W // 2, y), "Free 2 hours a month  \u00b7  No card needed", font=ff, fill=CREAM, anchor="ma")

img.convert("RGB").save(OUT, "PNG")
print("saved", OUT)
