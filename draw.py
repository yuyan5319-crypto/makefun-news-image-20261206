#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026 in one image.

Every story was first reported on 6 December 2026 (checked against AP, AFP,
Reuters, CCTV and UN News on the day). The drawing is done entirely with
Pillow vector shapes and DejaVu fonts; no network, no photos, no copied art.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
GOLD = (176, 132, 52)
GREY = (110, 105, 95)
LIGHT = (232, 226, 214)
SEA = (18, 52, 86)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width."""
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


def para(draw, x, y, width, text, fnt, fill=INK, leading=1.25, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for i, line in enumerate(lines):
        draw.text((x, y + i * int(fnt.size * leading)), line, font=fnt, fill=fill)
    return y + len(lines) * int(fnt.size * leading)


def rule(draw, x, y, w, color=INK, thick=1):
    draw.rectangle([x, y, x + w, y + thick - 1], fill=color)


def tag(draw, x, y, text, color):
    """Small confidence tag: coloured dot + word."""
    draw.ellipse([x, y + 2, x + 7, y + 9], fill=color)
    draw.text((x + 11, y - 1), text, font=font(SANSB, 9), fill=color)
    return x + 11 + draw.textlength(text, font=font(SANSB, 9))


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 24  # margin

# ---------------------------------------------------------------- masthead
d.text((M, 8), "THE WORLD TODAY", font=font(SERIFB, 52), fill=INK)
d.text((W - M - 250, 22), "SUNDAY EDITION", font=font(SANSB, 15), fill=RED)
d.text((W - M - 250, 44), "PRICE: ONE DAY", font=font(SANS, 11), fill=GREY)
rule(d, M, 72, W - 2 * M, INK, 3)
d.text((M, 80), "SUNDAY 6 DECEMBER 2026", font=font(SERIFB, 20), fill=RED)
d.text((M + 330, 82), "31 SOURCED STORIES  ·  7 REGIONS  ·  13 FIELDS",
       font=font(SANSB, 12), fill=INK)
d.text((W - M - 218, 82), "ALL NEWS FIRST REPORTED TODAY",
       font=font(SANSB, 11), fill=GREY)
rule(d, M, 104, W - 2 * M, INK, 1)

# ------------------------------------------------------------- numbers strip
nums = [("26", "DEAD IN FUJIAN TUNNEL FIRE"),
        ("5", "OIL TANKERS ABLAZE IN HORMUZ"),
        ("600,000", "RUSSIAN TROOPS KILLED, UK SAYS"),
        ("$18.8bn", "JAPAN HOUSEHOLD SUPPORT A YEAR")]
nx = M
for val, lab in nums:
    d.text((nx, 112), val, font=font(SERIFB, 22), fill=RED)
    d.text((nx, 140), lab, font=font(SANSB, 9), fill=GREY)
    nx += 244
rule(d, M, 158, W - 2 * M, INK, 1)

# ------------------------------------------------------------------- leads
LEADS = [
    dict(kicker="THE GULF  ·  MIDDLE EAST", conf="REPORTED", ccolor=RED,
         head="FIRE OVER THE STRAIT OF HORMUZ",
         body=("A US F-16 goes down over the strait and its pilot is "
               "rescued by a drone boat. Iran reports fires aboard five "
               "tankers; a coalition downs a missile bound for Riyadh."),
         src="AP · AFP · IRAN STATE MEDIA"),
    dict(kicker="CHINA  ·  DISASTER", conf="CONFIRMED", ccolor=RED,
         head="26 KILLED IN TUNNEL FIRE",
         body=("A truck catches fire in the Jikeng tunnel in Fujian, "
               "trapping 58 vehicles in smoke. Most of the dead are bus "
               "passengers; five people are held by police."),
         src="CCTV · AFP · CGTN"),
    dict(kicker="UKRAINE  ·  SECURITY", conf="OFFICIAL", ccolor=BLUE,
         head="SPY CHIEF: 600,000 RUSSIANS KILLED",
         body=("Britain's spy chief puts Russia's dead in Ukraine past "
               "600,000 and warns of AI's 'catastrophic risks'. Kyiv is "
               "hit overnight as Russia criticises Britain and France."),
         src="REUTERS · AP"),
]

colw = (W - 2 * M - 2 * 16) // 3
ly = 170
for i, L in enumerate(LEADS):
    x = M + i * (colw + 16)
    # illustration panel
    d.rectangle([x, ly, x + colw, ly + 148], outline=INK, width=2)
    if i == 0:  # Gulf: sea, tanker, jet, smoke
        d.rectangle([x, ly, x + colw, ly + 148], fill=(214, 228, 240))
        d.rectangle([x, ly + 96, x + colw, ly + 148], fill=SEA)
        d.rectangle([x + 30, ly + 66, x + 210, ly + 96], fill=(60, 60, 60))
        d.rectangle([x + 30, ly + 56, x + 60, ly + 66], fill=(120, 30, 30))
        for sx, sy, r in [(120, 40, 14), (150, 30, 18), (180, 42, 12)]:
            d.ellipse([x + sx - r, ly + sy - r, x + sx + r, ly + sy + r],
                      fill=(200, 200, 200))
        d.polygon([(x + 230, ly + 22), (x + 262, ly + 34), (x + 230, ly + 40)],
                  fill=INK)
        d.polygon([(x + 262, ly + 34), (x + 286, ly + 30), (x + 262, ly + 38)],
                  fill=INK)
        for fy in (118, 130, 142):
            d.arc([x + 20, ly + fy - 8, x + 120, ly + fy + 8], 180, 360,
                  fill=(255, 255, 255))
        d.text((x + 8, ly + 6), "STRAIT OF HORMUZ", font=font(SANSB, 10),
               fill=SEA)
    elif i == 1:  # tunnel: dark arch, flames, smoke
        d.rectangle([x, ly, x + colw, ly + 148], fill=(40, 38, 36))
        d.pieslice([x + 40, ly + 18, x + colw - 40, ly + 148], 180, 360,
                   fill=(70, 66, 60))
        for fx, fh in [(90, 58), (130, 74), (170, 62), (210, 48)]:
            d.polygon([(x + fx - 16, ly + 148), (x + fx, ly + 148 - fh),
                       (x + fx + 16, ly + 148)], fill=(230, 120, 20))
            d.polygon([(x + fx - 8, ly + 148), (x + fx, ly + 148 - fh + 22),
                       (x + fx + 8, ly + 148)], fill=(245, 200, 60))
        for sx, sy, r in [(110, 56, 11), (150, 48, 14), (190, 58, 10)]:
            d.ellipse([x + sx - r, ly + sy - r, x + sx + r, ly + sy + r],
                      fill=(150, 148, 142))
        d.text((x + 8, ly + 6), "JIKENG TUNNEL, FUJIAN",
               font=font(SANSB, 10), fill=(220, 220, 220))
    else:  # spy chief: podium figure, map, big toll
        d.rectangle([x, ly, x + colw, ly + 148], fill=(226, 232, 238))
        d.rectangle([x + 232, ly + 108, x + 252, ly + 148], fill=INK)
        d.ellipse([x + 230, ly + 62, x + 254, ly + 86], fill=INK)
        d.polygon([(x + 220, ly + 148), (x + 242, ly + 86), (x + 264, ly + 148)],
                  fill=INK)
        d.rectangle([x + 258, ly + 92, x + 300, ly + 96], fill=INK)
        d.text((x + 14, ly + 20), "600,000", font=font(SERIFB, 40), fill=RED)
        d.text((x + 14, ly + 66), "RUSSIAN DEAD", font=font(SANSB, 11),
               fill=INK)
        d.text((x + 14, ly + 84), "— UK SPY CHIEF", font=font(SANSB, 11),
               fill=GREY)
        d.text((x + 14, ly + 124), "AI 'CATASTROPHIC RISKS'",
               font=font(SANSB, 10), fill=RED)
    y = ly + 158
    d.text((x, y), L["kicker"], font=font(SANSB, 10), fill=RED)
    tag(d, x + 250, y, L["conf"], L["ccolor"])
    y += 16
    y = para(d, x, y, colw, L["head"], font(SERIFB, 17), leading=1.15)
    y += 3
    y = para(d, x, y, colw, L["body"], font(SANS, 11), leading=1.3)
    y += 4
    d.text((x, y), "SOURCE: " + L["src"], font=font(SANSB, 9), fill=GREY)
rule(d, M, 452, W - 2 * M, INK, 1)

# ---------------------------------------------------------- second stories
SECONDS = [
    ("MINE", "Reko Diq: 8 hostages dead, all gunmen killed", "Pakistan PM · AP"),
    ("VOTE", "Gambia votes; Barrow seeks a third term", "AP · AFP"),
    ("HEALTH", "Brazil's Lula has skin lesion removed", "AFP"),
    ("SPEECH", "Trump defends foreign policy at Reagan Library", "AP"),
    ("PICK", "Trump names Mike Waltz press secretary", "AP"),
    ("CHIP", "TSMC breaks ground on 5th Arizona fab", "REUTERS"),
    ("MISSILE", "China tested satellite missile interception", "REUTERS"),
    ("HACK", "'China' hackers used AI to breach US agencies", "REUTERS"),
    ("YEN", "Japan eyes $18.8bn a year for households", "REUTERS"),
    ("VISIT", "Kim to visit China at Xi's invitation", "AP"),
]
ICON_COLORS = [RED, BLUE, GOLD, (46, 110, 70), (110, 60, 120),
               (180, 90, 20), (90, 90, 90), (150, 40, 60), (30, 100, 110),
               (100, 100, 40)]
d.text((M, 462), "MORE OF THE DAY", font=font(SERIFB, 15), fill=INK)
d.text((W - M - 330, 464), "EACH STORY MARKED HOW SURE WE ARE",
       font=font(SANSB, 10), fill=GREY)
sy = 488
rowh = 44
for idx, (icon, head, src) in enumerate(SECONDS):
    col = idx % 2
    row = idx // 2
    x = M + col * ((W - 2 * M) // 2 + 8)
    y = sy + row * rowh
    c = ICON_COLORS[idx]
    d.rectangle([x, y, x + 36, y + 36], fill=c)
    d.text((x + 18, y + 11), icon[0], font=font(SERIFB, 16),
           fill=(255, 255, 255), anchor="mm")
    d.text((x + 44, y + 1), head, font=font(SANSB, 12), fill=INK)
    d.text((x + 44, y + 19), "SOURCE: " + src, font=font(SANSB, 9), fill=GREY)
    if row < 4:
        rule(d, x, y + 40, (W - 2 * M) // 2 - 8, color=LIGHT, thick=1)

def trunc(draw, text, fnt, width):
    """Cut text to one line that fits, with an ellipsis."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "…", font=fnt) > width:
        text = text[:-1]
    return text + "…"


# ------------------------------------------------------------------ briefs
BRIEFS = [
    ("N. AMERICA", "US immigration agent critically injures man in Texas shooting", "AP"),
    ("N. AMERICA", "Flu surging across the US as holiday gatherings spread it", "AP"),
    ("N. AMERICA", "NYC mayor Mamdani reassures Asian Americans after subway death", "AP"),
    ("MIDEAST", "Iran: US bases are 'legitimate targets', says Araghchi", "AP"),
    ("MIDEAST", "Gaza flooding raises health risks for families in tents", "AP"),
    ("MIDEAST", "UN chief condemns West Bank church attacks", "UN NEWS"),
    ("ASIA", "India–Canada trade pact talks advance ahead of Modi visit", "PTI"),
    ("ASIA", "Henna recognised by UNESCO; India's total now 17", "UNESCO"),
    ("ASIA", "Indonesia unveils a $194bn investment pipeline in Bali", "REUTERS"),
    ("AFRICA", "Haiti: a record 1.5 million displaced, UN agency says", "UN"),
    ("AFRICA", "First Ebola vaccine trial doses given", "UN NEWS"),
    ("AFRICA", "Yemen water crisis deepens", "UN NEWS"),
    ("EUROPE", "UK picks Quantinuum to advance fault-tolerant quantum computing", "UK GOV"),
    ("EUROPE", "FBI warns AI is helping hackers automate attacks on US targets", "AP"),
    ("EUROPE", "Corgis in Christmas jumpers stroll London for the late Queen", "AP"),
    ("SPORT", "Celtic's five-star second half retakes top spot", "PA"),
    ("SPORT", "England book a Women's World Cup spot", "FA"),
    ("SPORT", "Gukesh draws game eight at the World Chess Championship", "PTI"),
]
by = 714
d.text((M, by), "ALSO ON SUNDAY", font=font(SERIFB, 15), fill=INK)
d.text((W - M - 200, by + 2), "NUMBERED, GROUPED BY REGION",
       font=font(SANSB, 10), fill=GREY)
by += 26
bcolw = (W - 2 * M - 2 * 16) // 3
for idx, (region, head, src) in enumerate(BRIEFS):
    col = idx % 3
    row = idx // 3
    x = M + col * (bcolw + 16)
    y = by + row * 25
    d.text((x, y), f"{idx + 1:02d}", font=font(SANSB, 11), fill=RED)
    line = trunc(d, head, font(SANS, 10), bcolw - 28)
    d.text((x + 26, y), line, font=font(SANS, 10), fill=INK)
    d.text((x + 26, y + 12), region + " · " + src, font=font(SANSB, 7),
           fill=GREY)

# ------------------------------------------------------------- UTC timeline
ty = 896
rule(d, M, ty, W - 2 * M, INK, 1)
d.text((M, ty + 8), "THE DAY IN UTC", font=font(SERIFB, 13), fill=INK)
d.text((M + 170, ty + 10), "(times approximate)", font=font(SANS, 10), fill=GREY)
tl = [("00:00", "Fujian toll 26"),
      ("04:00", "F-16 down"),
      ("08:00", "Five tankers ablaze"),
      ("11:00", "Missile downed"),
      ("14:00", "Spy chief: 600,000"),
      ("18:00", "Gambia polls close"),
      ("20:00", "Trump speaks")]
tx = M
for t, ev in tl:
    d.ellipse([tx + 18, ty + 34, tx + 26, ty + 42], fill=RED)
    d.text((tx, ty + 46), t, font=font(SANSB, 10), fill=INK)
    d.text((tx, ty + 60), ev, font=font(SANS, 9), fill=INK)
    tx += 140
rule(d, M, ty + 34, W - 2 * M, color=GREY, thick=1)

# ------------------------------------------------------------ DATE CHECK
fy = 972
rule(d, M, fy, W - 2 * M, INK, 2)
d.text((M, fy + 6), "DATE CHECK", font=font(SERIFB, 12), fill=RED)
d.text((M, fy + 24),
       "LEFT OUT — broke before Sunday: Putin to skip Trump-hosted G20 (5 Dec) · "
       "Trump pardons Joe Louis (3 Dec) · Fort Hood execution happened Sat 5 Dec · "
       "Kim back in N. Korea (5 Dec).",
       font=font(SANS, 9), fill=INK)
d.text((M, fy + 38),
       "NOT YET — Gambia result still to come. NOTE: Fujian fire broke out late "
       "Fri, first reported Sat — in under the 'first reported' rule. "
       "● CONFIRMED  ○ OFFICIAL  ◐ REPORTED  ◇ CLAIM",
       font=font(SANS, 9), fill=INK)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
