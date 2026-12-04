#!/usr/bin/env python3
"""Render the 3 December 2026 world-news broadsheet as one 1024x1024 PNG.

Everything is drawn with PIL primitives and real fonts: no AI image text,
no network, fully deterministic. Story data below was compiled from
3 December 2026 reporting (Reuters, BBC, AP, WMO, Newsquawk, ABC and
dated news briefs); earlier-day items are named in the DATE CHECK footer.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (26, 24, 22)
RED = (178, 34, 34)
NAVY = (27, 58, 95)
GOLD = (176, 128, 32)
GREY = (96, 92, 86)
RULE = (60, 56, 50)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- stories
# (region, headline, detail, source, confidence)
HEROES = [
    ("EUROPE",
     "Kyiv mall strike kills at least four",
     "Russian hit on Obolon shopping centre; "
     "Zelenskyy presses for interceptors as "
     "60 Patriots await US approval.",
     "BBC/REU", "CONFIRMED"),
    ("MIDDLE EAST",
     "Tanker explodes on mine in Hormuz",
     "IRGC says ship leaving by southern "
     "route caught fire; crude still fell "
     "as markets weighed supply risk.",
     "REU", "CLAIM"),
    ("N. AMERICA",
     "Huang: Nvidia chips likely smuggled",
     "CEO tells senators diversion to China "
     "is real; Bitcoin drops 10% to a "
     "two-year low the same day.",
     "AP/NQ", "CONFIRMED"),
]

STORIES = [
    ("EUROPE", "Germany summons Russian ambassador",
     "Berlin protests Kyiv embassy damage; Pistorius warns of escalation risk.", "REU", "CONFIRMED"),
    ("EUROPE", "Russia claims two cargo ships hit",
     "Moscow says weapons carriers struck SW of Odesa; Kharkiv strike injures nine.", "REU", "CLAIM"),
    ("EUROPE", "Denmark and France sign nuclear pact",
     "Frederiksen and Macron agree deterrence cooperation amid sabotage fears.", "REU", "CONFIRMED"),
    ("EUROPE", "Norway ousts Nobel committee head",
     "Frydnes removed by Labour; first such shuffle in the prize's 125 years.", "BBC", "CONFIRMED"),
    ("EUROPE", "London and Paris call transcript fake",
     "Alleged Macron-Burnham Kaliningrad call dismissed as fabricated.", "REU", "CONFIRMED"),
    ("MIDDLE EAST", "Eisenkot coalition back on track",
     "Bennett's six partners break with him to negotiate with Eisenkot.", "REU", "CONFIRMED"),
    ("MIDDLE EAST", "Gaza storms flood 20,000 tents",
     "Winter rain swamps shelters and hospital wards; a child among victims.", "OC", "REPORTED"),
    ("MIDDLE EAST", "Gaza force: 500 troops in 60 days",
     "Stabilisation commander outlines first deployment from Rafah base.", "REU", "REPORTED"),
    ("MIDDLE EAST", "Houthi strike kills Syrian officers",
     "Officials tell AP Syria's navy chief and three officers died in Saudi.", "AP", "REPORTED"),
    ("N. AMERICA", "Big Tech backs encryption upgrade",
     "Firms echo NSA call to move to post-quantum standards at once.", "BBC", "CONFIRMED"),
    ("N. AMERICA", "38 lawmakers target Ukraine envoy",
     "Bipartisan group urges Trump to remove Witkoff from peace talks.", "OC", "REPORTED"),
    ("N. AMERICA", "Canada concedes 2030 climate miss",
     "Carney admits target out of reach as Bill C-39 clears the Commons.", "OC", "REPORTED"),
    ("N. AMERICA", "Mexico seeks tariff relief",
     "Sheinbaum optimistic on US talks over auto and metals duties.", "OC", "REPORTED"),
    ("ASIA-PACIFIC", "Kim Jong Un ends China visit",
     "Tianjin tour closes state visit; nuclear questions left unresolved.", "OC", "REPORTED"),
    ("ASIA-PACIFIC", "India approves parliament expansion",
     "Reform tied to women's representation and boundary redrawing.", "OC", "REPORTED"),
    ("ASIA-PACIFIC", "Seoul court upholds five-year term",
     "Former first lady's sentence stands in gifts and influence case.", "OC", "REPORTED"),
    ("AFRICA", "Sudan welcomes UAE Quad exit",
     "Khartoum hails Abu Dhabi's withdrawal from mediation group.", "OC", "REPORTED"),
    ("AFRICA", "UN seeks $2.8bn for hunger belt",
     "Appeal covers Sudan, South Sudan and Somalia famine risks.", "OC", "REPORTED"),
    ("AFRICA", "Drone hits UN guesthouse in Nyala",
     "Strike on aid lodging in South Darfur condemned by UN.", "OC", "REPORTED"),
    ("LATIN AMERICA", "Gonzalez prepares Venezuela return",
     "Opposition leader set to leave Spain amid political crisis.", "OC", "REPORTED"),
    ("LATIN AMERICA", "Quake rebuild put at $21.95bn",
     "UN-attributed estimate weighs on Venezuela's recovery.", "OC", "REPORTED"),
    ("LATIN AMERICA", "Crime groups spread in Amazon",
     "Illegal mining and trafficking deepen across municipalities.", "OC", "REPORTED"),
    ("GLOBAL", "Strongest El Nino on record",
     "WMO: November first month over 2C; event runs to March 2027.", "WMO/BBC", "OFFICIAL"),
    ("GLOBAL", "Billionaire wealth hits $19.7tn",
     "UBS figures mark new record on tech and AI gains.", "UBS", "REPORTED"),
]

BRIEFS = [  # (region, text, source)
    ("EUROPE", "Le Pen vows to reverse Palestine recognition if elected in 2027", "OC"),
    ("EUROPE", "Vatican panel faults Church handling of abuse survivors", "REU"),
    ("EUROPE", "EU issues preliminary findings against Meta over scam ads", "OC"),
    ("EUROPE", "Husqvarna cuts 1,000 white-collar jobs worldwide", "MG"),
    ("MIDDLE EAST", "Nvidia chips trained satellite AI sold to IRGC, documents show", "CNBC"),
    ("N. AMERICA", "Salesforce slides 10% after earnings; Snowflake jumps 8.5%", "NQ"),
    ("GLOBAL", "Spotify Wrapped: Bad Bunny most-streamed for record fifth time", "SP"),
    ("N. AMERICA", "Tiger Woods returns after 2.5 years; Fitzpatrick leads in Bahamas", "SKY"),
    ("AFRICA", "UNESCO lists Algeria zellige art, reigniting Morocco row", "AJ"),
    ("GLOBAL", "BNEF sees carbon credits at $29.38 a ton by 2040", "BNEF"),
    ("ASIA-PACIFIC", "Fiji drought deepens as El Nino squeezes water supplies", "OC"),
]

NUMBERS = [
    ("4+", "killed in Kyiv\nmall strike"),
    ("20,000+", "Gaza tents\nflooded"),
    ("-10%", "Bitcoin, two-\nyear low"),
    ("$19.7tn", "billionaire\nwealth, UBS"),
    ("500", "Gaza troops\nwithin 60 days"),
    ("2.05C", "November heat\nabove pre-ind."),
]

TIMELINE = [
    ("MORNING", "Kyiv mall hit;\nKharkiv injured"),
    ("MIDDAY", "Hormuz tanker\nmine claim"),
    ("10:30 GMT", "Markets: BTC -10%,\ngold +1.8%"),
    ("AFTERNOON", "Eisenkot allies\nbreak ranks"),
    ("SENATE", "Huang testifies\non chip diversion"),
    ("EVENING", "Gaza force plan;\nRiyadh debris"),
    ("21:15 GMT", "US crude stocks\nbuild 4th week"),
]

DATE_CHECK = ("DATE CHECK - excluded as earlier-day news: Warren Buffett death (1 Dec) - "
              "yen 161.47 low (2 Dec) - Israel Arrow-4 test (2 Dec) - "
              "Nepal flood death declaration (2 Dec) - Epstein estate $35m settlement (2 Dec)")

PINS = [  # (x, y, label) on the map band, rough world positions
    (0.52, 0.30, "Kyiv"), (0.60, 0.42, "Hormuz"), (0.16, 0.34, "Washington"),
    (0.57, 0.47, "Gaza"), (0.55, 0.62, "Nyala"), (0.27, 0.68, "Venezuela"),
    (0.78, 0.40, "Beijing"), (0.84, 0.72, "Fiji"), (0.47, 0.26, "Oslo"),
    (0.66, 0.55, "Maldives"),
]

ALL_STORIES = HEROES + STORIES
TOTAL = len(ALL_STORIES) + len(BRIEFS)
REGIONS = []
for r, *_ in ALL_STORIES:
    if r not in REGIONS:
        REGIONS.append(r)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_illustration(d, kind, x, y, w, h):
    """Small flat pictograms, drawn from primitives only."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 231, 214), outline=RULE, width=1)
    cx, cy = x + w // 2, y + h // 2
    if kind == 0:  # building / mall
        d.rectangle([cx - 26, cy - 8, cx + 26, cy + 22], fill=NAVY)
        d.polygon([(cx - 30, cy - 8), (cx, cy - 26), (cx + 30, cy - 8)], fill=RED)
        for i in (-16, -5, 6, 17):
            d.rectangle([cx + i - 3, cy + 2, cx + i + 3, cy + 10], fill=GOLD)
        d.rectangle([cx - 4, cy + 12, cx + 4, cy + 22], fill=PAPER)
    elif kind == 1:  # tanker
        d.polygon([(cx - 30, cy + 10), (cx + 30, cy + 10), (cx + 22, cy + 22), (cx - 22, cy + 22)], fill=NAVY)
        d.rectangle([cx - 18, cy - 2, cx + 8, cy + 10], fill=RED)
        d.rectangle([cx + 12, cy - 10, cx + 20, cy + 10], fill=GREY)
        d.arc([cx - 34, cy + 14, cx - 10, cy + 28], 0, 180, fill=NAVY, width=2)
        d.arc([cx + 6, cy + 14, cx + 30, cy + 28], 0, 180, fill=NAVY, width=2)
    elif kind == 2:  # chip
        d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=INK)
        d.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=GOLD)
        for i in (-12, -4, 4, 12):
            d.line([cx + i, cy - 16, cx + i, cy - 24], fill=INK, width=3)
            d.line([cx + i, cy + 16, cx + i, cy + 24], fill=INK, width=3)
            d.line([cx - 16, cy + i, cx - 24, cy + i], fill=INK, width=3)
            d.line([cx + 16, cy + i, cx + 24, cy + i], fill=INK, width=3)
    elif kind == 3:  # globe
        d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], outline=NAVY, width=3)
        d.line([cx - 18, cy, cx + 18, cy], fill=NAVY, width=2)
        d.arc([cx - 9, cy - 18, cx + 9, cy + 18], 90, 270, fill=NAVY, width=2)
        d.arc([cx - 9, cy - 18, cx + 9, cy + 18], 270, 90, fill=NAVY, width=2)
    elif kind == 4:  # sun / heat
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=GOLD)
        for dx, dy in [(-22, 0), (22, 0), (0, -22), (0, 22), (-16, -16), (16, -16), (-16, 16), (16, 16)]:
            d.line([cx + dx * 0.7, cy + dy * 0.7, cx + dx, cy + dy], fill=RED, width=3)
    else:  # chart
        d.line([cx - 22, cy + 18, cx + 22, cy + 18], fill=INK, width=2)
        d.line([cx - 22, cy + 18, cx - 22, cy - 18], fill=INK, width=2)
        pts = [(cx - 18, cy + 10), (cx - 8, cy - 2), (cx + 2, cy + 6), (cx + 12, cy - 12), (cx + 20, cy - 16)]
        d.line(pts, fill=RED, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    inner = W - 2 * M

    # ---- masthead
    y = 14
    d.text((M, y), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 30), fill=INK)
    tag = "THURSDAY EDITION - ALL TIMES UTC"
    tw = d.textlength(tag, font=font(SANS_B, 13))
    d.text((W - M - tw, y + 10), tag, font=font(SANS_B, 13), fill=GREY)
    y += 38
    d.line([M, y, W - M, y], fill=INK, width=3)
    y += 6
    date_txt = "3 DECEMBER 2026"
    f_date = font(SERIF_B, 66)
    dw = d.textlength(date_txt, font=f_date)
    d.text(((W - dw) / 2, y), date_txt, font=f_date, fill=INK)
    y += 74
    lead = "Kyiv mall hit  -  Hormuz tanker burns  -  Huang admits chip smuggling"
    f_lead = font(SANS_B, 21)
    lw = d.textlength(lead, font=f_lead)
    d.text(((W - lw) / 2, y), lead, font=f_lead, fill=RED)
    y += 30
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 8

    # ---- day in numbers
    cell = inner // len(NUMBERS)
    for i, (num, label) in enumerate(NUMBERS):
        x = M + i * cell
        f_n = font(SERIF_B, 26)
        nw = d.textlength(num, font=f_n)
        d.text((x + (cell - nw) / 2, y), num, font=f_n, fill=NAVY)
        for j, ln in enumerate(label.split("\n")):
            f_l = font(SANS, 11)
            tw2 = d.textlength(ln, font=f_l)
            d.text((x + (cell - tw2) / 2, y + 30 + j * 13), ln, font=f_l, fill=GREY)
        if i:
            d.line([x, y + 2, x, y + 52], fill=RULE, width=1)
    y += 62
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 6

    # ---- region bar
    counts = {r: sum(1 for s in ALL_STORIES if s[0] == r) +
              sum(1 for b in BRIEFS if b[0] == r) for r in REGIONS}
    f_r = font(SANS_B, 13)
    parts = [f"{r} {counts[r]}" for r in REGIONS]
    bar = "   |   ".join(parts)
    bw = d.textlength(bar, font=f_r)
    d.text(((W - bw) / 2, y), bar, font=f_r, fill=INK)
    y += 20
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 8

    # ---- timeline
    f_t = font(SANS_B, 12)
    f_td = font(SANS, 11)
    tcell = inner // len(TIMELINE)
    d.line([M + 6, y + 8, W - M - 6, y + 8], fill=NAVY, width=2)
    for i, (when, what) in enumerate(TIMELINE):
        x = M + i * tcell + tcell // 2
        d.ellipse([x - 4, y + 4, x + 4, y + 12], fill=RED)
        ww = d.textlength(when, font=f_t)
        d.text((x - ww / 2, y + 16), when, font=f_t, fill=NAVY)
        for j, ln in enumerate(what.split("\n")):
            tw3 = d.textlength(ln, font=f_td)
            d.text((x - tw3 / 2, y + 32 + j * 13), ln, font=f_td, fill=INK)
    y += 58
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 8

    # ---- heroes
    col_w = (inner - 16) // 3
    hero_top = y
    for i, (region, head, detail, src, conf) in enumerate(HEROES):
        x = M + i * (col_w + 8)
        d.text((x, y), region, font=font(SANS_B, 12), fill=RED)
        draw_illustration(d, i, x, y + 18, col_w, 60)
        yy = y + 84
        for ln in wrap(d, head, font(SERIF_B, 19), col_w):
            d.text((x, yy), ln, font=font(SERIF_B, 19), fill=INK)
            yy += 22
        for ln in wrap(d, detail, font(SANS, 12), col_w):
            d.text((x, yy), ln, font=font(SANS, 12), fill=INK)
            yy += 15
        d.text((x, yy + 2), f"{src} - {conf}", font=font(MONO, 11), fill=GREY)
        if i:
            d.line([x - 4, hero_top, x - 4, hero_top + 168], fill=RULE, width=1)
    y += 176
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 8

    # ---- story grid: 10 illustrated stories
    grid = STORIES[:10]
    gcol = (inner - 4 * 8) // 5
    for row in range(2):
        for c in range(5):
            idx = row * 5 + c
            region, head, detail, src, conf = grid[idx]
            x = M + c * (gcol + 8)
            yy = y + row * 96
            draw_illustration(d, (idx % 6), x, yy, gcol, 30)
            hy = yy + 34
            for ln in wrap(d, head, font(SANS_B, 12), gcol)[:2]:
                d.text((x, hy), ln, font=font(SANS_B, 12), fill=INK)
                hy += 14
            d.text((x, hy + 1), f"{region} - {src}", font=font(MONO, 9), fill=GREY)
    y += 2 * 96 + 4
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 6

    # ---- briefs: remaining stories + one-liners, two columns
    d.text((M, y), "ALSO ON THURSDAY", font=font(SERIF_B, 16), fill=NAVY)
    y += 22
    brief_items = [(f"{h} - {dt}", s) for (_, h, dt, s, _) in STORIES[10:]] + \
                  [(t, s) for (_, t, s) in BRIEFS]
    half = (len(brief_items) + 1) // 2
    bcol_w = (inner - 16) // 2
    f_b = font(SANS, 11)
    f_bs = font(MONO, 9)
    rows = 0
    for c in range(2):
        x = M + c * (bcol_w + 16)
        yy = y
        for text, src in brief_items[c * half:(c + 1) * half]:
            line = text
            while d.textlength(line, font=f_b) > bcol_w - 52 and len(line) > 10:
                line = line.rsplit(" ", 1)[0]
            if line != text:
                line = line.rstrip(" ,;:") + "..."
            d.text((x, yy), "-", font=f_b, fill=RED)
            d.text((x + 10, yy), line, font=f_b, fill=INK)
            d.text((x + bcol_w - 42, yy + 1), src, font=f_bs, fill=GREY)
            yy += 13
            rows = max(rows, yy)
    y = rows + 4
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 6

    # ---- dotted map with pins
    map_h = 52
    d.rectangle([M, y, W - M, y + map_h], outline=RULE, width=1)
    # rough continent dot fields (x0, y0, x1, y1 fractions)
    lands = [(0.03, 0.12, 0.30, 0.52), (0.20, 0.55, 0.33, 0.92), (0.44, 0.10, 0.60, 0.40),
             (0.45, 0.42, 0.62, 0.85), (0.60, 0.08, 0.88, 0.50), (0.78, 0.58, 0.95, 0.88)]
    for (x0, y0, x1, y1) in lands:
        px = M + int(x0 * inner)
        while px < M + int(x1 * inner):
            py = y + int(y0 * map_h)
            while py < y + int(y1 * map_h):
                d.ellipse([px, py, px + 2, py + 2], fill=(150, 142, 128))
                py += 7
            px += 7
    f_pin = font(SANS_B, 10)
    for i, (fx, fy, label) in enumerate(PINS, 1):
        px = M + int(fx * inner)
        py = y + int(fy * map_h)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=PAPER, width=1)
        n = str(i)
        nw = d.textlength(n, font=f_pin)
        d.text((px - nw / 2, py - 6), n, font=f_pin, fill=(255, 255, 255))
    y += map_h + 6

    # ---- footer
    for ln in wrap(d, DATE_CHECK, font(SANS, 10), inner):
        d.text((M, y), ln, font=font(SANS, 10), fill=GREY)
        y += 12
    legend = ("HOW SURE: CONFIRMED = independently verified - OFFICIAL = authority statement - "
              "REPORTED = single-source reporting - CLAIM = asserted by an interested party")
    for ln in wrap(d, legend, font(SANS_B, 10), inner):
        d.text((M, y), ln, font=font(SANS_B, 10), fill=NAVY)
        y += 12
    foot = f"{TOTAL} stories, {len(REGIONS)} regions - drawn by program, no AI image text - sources on page"
    fw = d.textlength(foot, font=font(MONO, 10))
    d.text(((W - fw) / 2, y + 2), foot, font=font(MONO, 10), fill=GREY)

    img.save("image.png")
    print(f"wrote image.png: {TOTAL} stories, {len(REGIONS)} regions, footer y={y}")


if __name__ == "__main__":
    main()
