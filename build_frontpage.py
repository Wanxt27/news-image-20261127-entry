#!/usr/bin/env python3
"""Draw the 27 November 2026 front page: masthead, six big stories, 94 in brief.

One hundred real stories, first reported 26-27 November 2026, drawn with PIL
and system DejaVu fonts onto a 1024x1024 newspaper page. Deterministic: no
timestamps, no randomness, no network. Run: python3 build_frontpage.py
writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
RED = (163, 18, 18)
BLUE = (28, 61, 110)
GREY = (90, 86, 78)
RULE = (60, 58, 52)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines):
    """Wrap text, cap at max_lines, ellipsis on the last line if cut."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    lines = lines[:max_lines]
    while lines and draw.textlength(lines[-1] + " ...", font=fnt) > max_w:
        lines[-1] = lines[-1].rsplit(" ", 1)[0] if " " in lines[-1] else lines[-1][:-1]
    lines[-1] += " ..."
    return lines


BIG = [
    ("MARKETS",
     "Dow reclaims 50,000 after erasing 1,100-point plunge",
     "Wall Street shut for Thanksgiving; futures point to a strong Black Friday reopen."),
    ("SPACE",
     "FCC clears SpaceX to launch 1m satellites for AI data centres",
     "Starmind constellation approved; astronomers warn it will wreck the night sky."),
    ("UKRAINE",
     "Zelenskyy warns Russia may strike the power grid again",
     "EU leaders split on a \u20ac45bn loan to fund Kyiv into next year."),
    ("WEATHER",
     "Thanksgiving storm halts Macy's 100th parade",
     "First postponement ever; 500,000+ without power as 80m Americans travel."),
    ("TRADE",
     "Trump's new tariff salvo rattles Asia",
     "Vietnam races to close a US deal; China reserves the right to hit back."),
    ("CRICKET",
     "India eye first Test series win in New Zealand since 2009",
     "Second Test starts at Christchurch after Wellington ends in a draw."),
]

# (category, headline) — 94 more stories, in brief.
BRIEF = [
    ("EU", "EU leaders debate \u20ac1.6tn budget for 2028-34"),
    ("UKRAINE", "N. Korea halts missile shipments to Russia"),
    ("MIDEAST", "Two Italians killed in Iranian drone strike in Kuwait"),
    ("GAZA", "Fresh Israeli strikes in Gaza test the ceasefire"),
    ("NATO", "NATO intern held in Belgium on spying suspicion"),
    ("CHINA", "Beijing: India-China border 'generally stable'"),
    ("CHINA", "China tells Japan to stop 'stirring up' sea disputes"),
    ("N. KOREA", "Kim vows to build more nuclear weapons"),
    ("ALLIANCE", "Pakistan, Saudi, Turkey to meet in Islamabad"),
    ("S. AFRICA", "Ramaphosa wins bid to overturn impeachment report"),
    ("USA", "BBC appeals in Trump's Florida defamation case"),
    ("USA", "Army destroys lead-explosives stockpile in Iowa"),
    ("YEMEN", "Yemen's humanitarian crisis deepens"),
    ("NZ", "NZ final election count due today"),
    ("VIETNAM", "Vietnam seeks to finish US trade deal"),
    ("INDONESIA", "Indonesia sees silver lining in US tariffs"),
    ("INDIA", "Tata Trusts to fight Chandrasekaran reappointment"),
    ("MALAYSIA", "Sarawak troubles cloud state polls"),
    ("MALAYSIA", "New Negeri Sembilan exco sworn in today"),
    ("S. KOREA", "Unification minister nominee pledges realism"),
    ("INDIA", "Kharge: UP voters taught BJP a lesson in 2024"),
    ("INDIA", "India marks Constitution Day, 77 years on"),
    ("MARKETS", "S&P 500 ends at 7,183; Nasdaq at 23,586"),
    ("MARKETS", "Futures rise into Black Friday"),
    ("MARKETS", "Asia and Europe rally on Thursday"),
    ("MARKETS", "Gold $3,593; Brent $91.70"),
    ("RETAIL", "Black Friday: shoppers buy essentials first"),
    ("RETAIL", "Half of Black Friday deals 'no cheaper'"),
    ("BUSINESS", "Flipkart CEO to step down next month"),
    ("SHIPPING", "Singapore and CMA CGM test cleaner fuel"),
    ("INDIA", "EPFO plans major digital upgrade in Feb 2027"),
    ("INDIA", "US tariff plan worries Indian business"),
    ("WEATHER", "56-mph gusts batter LaGuardia"),
    ("WEATHER", "Second storm hits Pacific Northwest"),
    ("THAILAND", "Nine hurt in Bangkok refinery blast"),
    ("EGYPT", "31 killed in fuel tanker fire near Cairo"),
    ("INDONESIA", "Search goes on in illegal gold mine"),
    ("THAILAND", "Lead and arsenic found in river shellfish"),
    ("CHINA", "China shuts golf courses in new clampdown"),
    ("USA", "500,000+ homes lose power in storm"),
    ("SPACE", "Starmind: 1m satellites, first by 2033"),
    ("SPACE", "Astronomers 'dismayed' by satellite ruling"),
    ("AI", "GPT-6.2 designs proteins in the lab"),
    ("AUSTRALIA", "Australia passes AI duty-of-care law"),
    ("TECH", "Microsoft declares Code Red on Exchange"),
    ("AI", "Claude Opus 5.6 leads AI release week"),
    ("SPACE", "ESA's Hera asteroid mission in focus"),
]
BRIEF += [
    ("INDIA", "IITs add 6,000 seats in AI and robotics"),
    ("SPACE", "Pakistan to send astronaut to China's station"),
    ("INDIA", "Supreme Court wants stronger food labels"),
    ("KOREA", "Police raid top exam scorer in AI-cheating probe"),
    ("KOREA", "Arrest sought for tax-exam top scorer"),
    ("JAPAN", "School absenteeism hits record 359,000"),
    ("INDIA", "SBI Clerk mains result declared"),
    ("NFL", "Steelers cut Aaron Rodgers"),
    ("FOOTBALL", "Batumi game halted after fan clashes"),
    ("TENNIS", "Sinner out of Australian Open 2027"),
    ("CRICKET", "Sri Lanka A stun India A in Rising Stars semi"),
    ("CRICKET", "Unadkat sets T20 No. 11 record"),
    ("CHESS", "Gukesh holds Sindarov to draw in game 3"),
    ("CRICKET", "England beat Australia by 8 wickets"),
    ("CRICKET", "South Africa crush Bangladesh by innings"),
    ("SNOOKER", "Advani wins historic Crucible Cup"),
    ("SQUASH", "Vaziralli reaches QSF 5 final"),
    ("PARA", "Asian Para Games close in Nagoya"),
    ("HOCKEY", "India women beat Japan 4-0"),
    ("RUGBY", "Barrett to captain All Blacks first time"),
    ("NEPAL", "Army win men's football 3-0"),
    ("FOOTBALL", "Sethu FC crush HOPS 5-1"),
    ("FOOTBALL", "East Bengal beat Al Hussein"),
    ("CRICKET", "Priyansh Arya smashes SMAT records"),
    ("FOOTBALL", "Saudi PIF eyes 25% of Newcastle"),
    ("FOOTBALL", "FIFA eyes $20bn World Cup rights deal"),
    ("OLYMPICS", "India presents 2036 Olympics roadmap"),
    ("HOCKEY", "India women climb to world No. 4"),
    ("CRICKET", "Ireland to tour Pakistan for first time"),
    ("CRICKET", "Sooryavanshi, 15, still the talk of cricket"),
    ("CRICKET", "India A lose semi despite Abhishek's 78"),
    ("GOLF", "Kibori tied 2nd at Australian PGA"),
    ("FOOTBALL", "NorthEast United held 1-1 by SC Delhi"),
    ("CRICKET", "Kerala beat Himachal by 67 runs"),
    ("CRICKET", "Rajasthan beat Bengal by 6 wickets"),
    ("INDIA", "400,000 guests at one Indian wedding"),
    ("NZ", "English curriculum on hold"),
    ("NZ", "Licence test waits hit 80 days"),
    ("PHILIPPINES", "Romance blooms beyond Tinder"),
    ("KOREA", "Student suspended over tumbler prank"),
    ("USA", "80m Americans travel for Thanksgiving"),
    ("INDIA", "NCRTC admit card out"),
    ("CRICKET", "Bengal crash out of SMAT"),
    ("CRICKET", "Mumbai beat Uttarakhand by 86 runs"),
    ("CRICKET", "Vidarbha beat Chhattisgarh by 34 runs"),
    ("CRICKET", "Delhi beat Railways by 8 wickets"),
    ("MARKETS", "Bond markets close early Friday"),
]


def section_head(draw, y, text):
    draw.line([(24, y + 8), (W - 24, y + 8)], fill=RULE, width=1)
    draw.text((W // 2, y + 16), text, font=SANS_B(13), fill=INK, anchor="ma")
    draw.line([(24, y + 30), (W - 24, y + 30)], fill=RULE, width=1)
    return y + 34


def draw_big(draw, x, y, w, h, kicker, headline, deck):
    draw.line([(x, y), (x + w, y)], fill=RED, width=2)
    draw.text((x, y + 6), kicker, font=SANS_B(10), fill=RED)
    lines = fit_lines(draw, headline, SERIF_B(15), w, 3)
    yy = y + 22
    for ln in lines:
        draw.text((x, yy), ln, font=SERIF_B(15), fill=INK)
        yy += 18
    deck_lines = fit_lines(draw, deck, SANS(11), w, 2)
    for ln in deck_lines:
        draw.text((x, yy), ln, font=SANS(11), fill=GREY)
        yy += 14
    return yy


def draw_brief(draw, x, y, w, idx, cat, headline):
    """One brief item; returns the y after it."""
    bold = SANS_B(9)
    plain = SANS(9)
    prefix = "%d. %s: " % (idx, cat)
    full = prefix + headline
    lines = fit_lines(draw, full, plain, w, 2)
    yy = y
    # First line carries the bold category prefix.
    pre_w = draw.textlength(prefix, font=bold)
    first = lines[0]
    if first.startswith(prefix):
        draw.text((x, yy), prefix, font=bold, fill=RED)
        draw.text((x + pre_w, yy), first[len(prefix):], font=plain, fill=INK)
    else:
        # Prefix wrapped: draw whole first line plain, bold prefix may split.
        draw.text((x, yy), first, font=plain, fill=INK)
    yy += 11
    for ln in lines[1:]:
        draw.text((x, yy), ln, font=plain, fill=INK)
        yy += 11
    return yy + 3


def build():
    assert len(BIG) == 6, len(BIG)
    assert len(BRIEF) == 94, len(BRIEF)
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Outer frame.
    draw.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
    draw.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=1)

    # Masthead.
    draw.text((W // 2, 30), "THE WORLD IN ONE DAY", font=SERIF_B(44),
              fill=INK, anchor="ma")
    draw.line([(24, 82), (W - 24, 82)], fill=INK, width=2)
    draw.text((W // 2, 90), "FRIDAY 27 NOVEMBER 2026",
              font=SANS_B(17), fill=RED, anchor="ma")
    draw.text((W // 2, 112),
              "100 verified stories from every continent  \u2022  First reported 26\u201327 November 2026",
              font=SANS(12), fill=GREY, anchor="ma")

    y = section_head(draw, 126, "THE SIX BIGGEST STORIES OF THE DAY")
    col_w = 317
    row_h = 106
    for i, (kicker, head, deck) in enumerate(BIG):
        cx = 24 + (i % 3) * (col_w + 12)
        cy = y + (i // 3) * (row_h + 6)
        draw_big(draw, cx, cy, col_w, row_h, kicker, head, deck)
    y = y + 2 * row_h + 14

    y = section_head(draw, y, "IN BRIEF \u2014 94 MORE STORIES FROM THE DAY")
    brief_w = 235
    per_col = 24
    max_y = y
    for c in range(4):
        cx = 24 + c * (brief_w + 12)
        yy = y
        for j in range(per_col):
            idx = c * per_col + j
            if idx >= len(BRIEF):
                break
            cat, head = BRIEF[idx]
            yy = draw_brief(draw, cx, yy, brief_w, idx + 1, cat, head)
        max_y = max(max_y, yy)
    assert max_y <= 988, "brief overflow: %d" % max_y

    draw.line([(24, 994), (W - 24, 994)], fill=RULE, width=1)
    draw.text((W // 2, 999),
              "Sources: Reuters, AP, BBC, AFP, The Hindu, WSJ, Bloomberg and others",
              font=SANS(9), fill=GREY, anchor="ma")
    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG")
    size = os.path.getsize(out)
    print("wrote %s (%d bytes), briefs end at y=%d" % (out, size, max_y))
    assert size <= 1048576, "entry.png over 1 MiB"


if __name__ == "__main__":
    build()
