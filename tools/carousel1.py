"""Carousel 1: 5 mind tricks backed by real studies. 1080x1350 JPEG slides."""
import cairo, math, os
from chars import C, rrect, text, circle, src, rr_path
from kit2 import YEL, RED, INK, WHITE, GREEN

W, H = 1080, 1350
OUT = "/home/claude/reels/carousel1"; os.makedirs(OUT, exist_ok=True)

def wrap(cr, s, size, face, maxw):
    cr.select_font_face(face, 0, 1); cr.set_font_size(size)
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if cr.text_extents(t).x_advance > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines

def para(cr, s, x, y, size, col, face="Inter", maxw=880, lh=1.3, anchor="l"):
    for i, l in enumerate(wrap(cr, s, size, face, maxw)): text(cr, l, x, y + i * size * lh, size, col, face=face, anchor=anchor)
    return y + len(wrap(cr, s, size, face, maxw)) * size * lh

def base(c1, c2):
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(sf)
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2); cr.set_source(g); cr.paint()
    for i in range(14):
        a = i * math.pi / 7; cr.move_to(W * .85, H * .1); cr.line_to(W * .85 + math.cos(a) * 2000, H * .1 + math.sin(a) * 2000)
        cr.line_to(W * .85 + math.cos(a + .12) * 2000, H * .1 + math.sin(a + .12) * 2000); cr.close_path(); src(cr, WHITE, .04); cr.fill()
    text(cr, "@mind_shap", W - 60, 70, 30, WHITE, .75, anchor="r")
    return sf, cr

def save(sf, n):
    p = f"{OUT}/s{n}.png"; sf.write_to_png(p)
    os.system(f"ffmpeg -loglevel error -y -i {p} -q:v 2 {OUT}/s{n}.jpg")

SLIDES = [
    ("01", "PEAK-END RULE", "You remember the peak and the ending, not the average.",
     "Kahneman, 1993: people held a hand in cold water twice. Most chose to repeat the LONGER trial, because it ended slightly warmer.",
     "End meetings, dates and trips on a high.", C("7C3AED"), C("DB2777")),
    ("02", "BEN FRANKLIN EFFECT", "We like the people we do favours for.",
     "Jecker & Landy, 1969: people asked to return their winnings as a personal favour liked the researcher more than those who weren't asked.",
     "Want a rival on your side? Ask for something small.", C("0EA5E9"), C("1E3A8A")),
    ("03", "FRESH START EFFECT", "New beginnings make goals feel easier.",
     "Dai, Milkman & Riis, 2014: Google searches for 'diet' rose 14.4% at the start of a week and 82.1% at the new year.",
     "Pick a 'day one' — a Monday, a birthday, January 1.", C("F97316"), C("B91C1C")),
    ("04", "ONE ALLY BREAKS CONFORMITY", "It takes just one person to free the room.",
     "Asch, 1951: 3 in 4 people went along with an obviously wrong group answer at least once. One truthful partner made conformity collapse.",
     "Speak up first. You make it safe for others.", C("059669"), C("064E3B")),
    ("05", "IKEA EFFECT", "We overvalue what we build ourselves.",
     "Norton, Mochon & Ariely, 2012: people paid about 63% more for IKEA boxes they had assembled themselves.",
     "Let your team or client build part of the solution.", C("2563EB"), C("FACC15")),
]

# cover
sf, cr = base(C("111827"), C("4C1D95"))
rrect(cr, 70, 170, 330, 80, 40, YEL); text(cr, "SAVE THIS", 235, 225, 38, INK, anchor="c")
y = para(cr, "5 mind tricks", 70, 420, 120, WHITE, "Lora", 940, 1.05)
y = para(cr, "backed by real studies", 70, y + 10, 76, YEL, "Lora", 940, 1.1)
for i, (_, t, *_r) in enumerate(SLIDES): text(cr, f"{i + 1}.  {t.title().replace("Ikea","IKEA")}", 90, y + 90 + i * 70, 40, WHITE, .9)
text(cr, "SWIPE →", W - 70, H - 60, 38, YEL, anchor="r")
save(sf, 0)

for n, (num, title, hook, study, tip, c1, c2) in enumerate(SLIDES, 1):
    sf, cr = base(c1, c2)
    text(cr, num, 70, 250, 160, WHITE, .25, face="Lora")
    y = para(cr, title, 70, 360, 70, WHITE, "Lora", 940, 1.1)
    y = para(cr, hook, 70, y + 40, 50, YEL, "Inter", 920, 1.25)
    nl = len(wrap(cr, study, 40, "Inter", 880)); ch = 150 + nl * 54
    rrect(cr, 50, y + 30, 980, ch, 36, WHITE, .95)
    text(cr, "THE STUDY", 100, y + 100, 30, C("6B7280"))
    para(cr, study, 100, y + 160, 40, INK, "Inter", 880, 1.35)
    ty = y + 30 + ch + 30
    nt = len(wrap(cr, tip, 38, "Inter", 880)); th = 110 + nt * 50
    rrect(cr, 50, ty, 980, th, 36, INK, .85)
    text(cr, "TRY IT", 100, ty + 55, 28, YEL)
    para(cr, tip, 100, ty + 108, 38, WHITE, "Inter", 880, 1.3)
    assert ty + th < H - 20, (num, ty + th)
    save(sf, n)

sf, cr = base(C("111827"), C("4C1D95"))
y = para(cr, "Which one will you try this week?", 70, 480, 86, WHITE, "Lora", 940, 1.15)
para(cr, "Comment the number", 70, y + 40, 54, YEL, "Inter", 940)
rrect(cr, 70, y + 160, 700, 90, 45, YEL); text(cr, "Follow @mind_shap", 420, y + 220, 44, INK, anchor="c")
para(cr, "One idea a day, with the study behind it.", 70, y + 340, 40, WHITE, "Inter", 940)
save(sf, 6)
print("ok")
