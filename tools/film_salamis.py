"""Film 43: Salamis, 480 BC. Herodotus 8.75: Themistocles secretly sent Sicinnus, his household servant and tutor of his
children, by boat to the Persian commanders: the Greeks were afraid and planning to flee, so attack now. 8.76: the
Persians believed it; at midnight they moved ships to close the strait as far as Munychia, 'silently, without rest'.
8.90: Xerxes watched from a seat at the foot of Mount Aegaleos. Herodotus gives the Persian fleet as 1,207 triremes at
the start of the invasion (7.89; Aeschylus, Persians, also says 1,207) and the Greek fleet at Salamis as 378 (8.48;
the listed contingents add up to 366). Modern estimates of the Persian fleet are lower (often ~600-800). In the narrows
the Persian formation broke up and the Greeks won (Diodorus 11.19: 40 Greek ships lost vs over 200 Persian)."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_peak import sheet

GRK = C("1D4E89"); GRK2 = C("4CC9F0"); PERS = C("9D0208"); PERS2 = C("6A040F"); WOOD = C("8B5E3C"); WOOD2 = C("5C3A21")
SEA1 = C("0077B6"); SEA2 = C("023E8A"); NIGHT1 = C("03045E"); NIGHT2 = C("000814"); LAND = C("C9A66B"); LAND2 = C("A98348")

def trireme(cr, x, y, s, t, col=GRK, face=1, row=1.0, sail=True, rock=0.0):
    """side-view trireme; origin at waterline centre, s = length"""
    u = s / 100; push(cr, x, y, 1, rock); cr.scale(face, 1)
    # oars
    for i in range(9):
        ph = math.sin(t * 6 * row + i * .15) * row
        ox = -34 * u + i * 8 * u
        line(cr, ox, -6 * u, ox - 6 * u + ph * 5 * u, 10 * u, 1.6 * u, WOOD2)
    # hull
    cr.new_path(); cr.move_to(-50 * u, -14 * u); cr.line_to(44 * u, -14 * u); cr.line_to(56 * u, 2 * u)  # ram
    cr.line_to(42 * u, 0); cr.curve_to(20 * u, 4 * u, -30 * u, 4 * u, -42 * u, -2 * u); cr.curve_to(-50 * u, -6 * u, -56 * u, -18 * u, -50 * u, -26 * u)
    cr.close_path(); src(cr, WOOD); cr.fill()
    rrect(cr, -44 * u, -14 * u, 86 * u, 4 * u, 1 * u, col)
    circle(cr, 34 * u, -8 * u, 2.4 * u, WHITE); circle(cr, 34.6 * u, -8 * u, 1.2 * u, INK)  # painted eye
    poly(cr, [(48 * u, -2 * u), (58 * u, 2 * u), (48 * u, 4 * u)], BRONZE)
    if sail:
        line(cr, 0, -14 * u, 0, -52 * u, 1.8 * u, WOOD2)
        cr.new_path(); cr.move_to(-16 * u, -48 * u); cr.curve_to(-10 * u, -36 * u, 10 * u, -36 * u, 16 * u, -48 * u); cr.line_to(16 * u, -24 * u)
        cr.curve_to(10 * u, -20 * u, -10 * u, -20 * u, -16 * u, -24 * u); cr.close_path(); src(cr, col); cr.fill()
    cr.restore()

def ship_top(cr, x, y, s, ang, col, t=0.0, row=1.0):
    """top-down trireme heading `ang`"""
    push(cr, x, y, s / 100, ang)
    for i in range(6):
        ph = math.sin(t * 7 * row + i * .5) * 6 * row
        for sx in (-1, 1): line(cr, -26 + i * 10, sx * 10, -28 + i * 10 + ph, sx * 24, 2.5, WOOD2)
    ell(cr, 0, 0, 40, 11, WOOD); ell(cr, 0, 0, 30, 6, col); poly(cr, [(38, -4), (52, 0), (38, 4)], BRONZE)
    cr.restore()

def sea(cr, t, c1=SEA1, c2=SEA2, top=760):
    rrect(cr, -200, top, W + 400, H - top + 200, 0, c1)
    g = cairo.LinearGradient(0, top, 0, H); g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2); cr.rectangle(-200, top, W + 400, H); cr.set_source(g); cr.fill()
    for j in range(5):
        y = top + 40 + j * 90
        pts = [(-100 + i * 40, y + 8 * math.sin(i * .9 + t * 2 + j)) for i in range(32)]
        polyline(cr, pts, 4, WHITE, .18)

def themistocles(cr, x, y, s, t, mood="smile", **kw):
    pose = dict(helmet=BRONZE, crest=GRK2, shield=GRK, cloak=C("1B263B"), la=20, la2=-30, mouth=mood, blink=(t % 3.3) < .12)
    pose.update(kw)
    return person(cr, x, y, s, shirt=GRK, pants=C("0D2C54"), pose=pose)

def xerxes(cr, x, y, s, t, mood="smile", **kw):
    pose = dict(mouth=mood, blink=(t % 2.9) < .12, sit=True); pose.update(kw)
    o = person(cr, x, y, s, shirt=PERS, pants=C("FFD23F"), skin=SKIN2, pose=pose)
    hx, hy = o["head"]; u = o["u"]
    rrect(cr, hx - 11 * u, hy - 26 * u, 22 * u, 12 * u, 3 * u, GOLD)  # tall crown
    for i in range(4): poly(cr, [(hx - 11 * u + i * 7.3 * u, hy - 26 * u), (hx - 7.5 * u + i * 7.3 * u, hy - 33 * u), (hx - 4 * u + i * 7.3 * u, hy - 26 * u)], GOLD)
    return o

def throne(cr, x, y, s):
    u = s / 100
    rrect(cr, x - 30 * u, y - 110 * u, 12 * u, 110 * u, 4 * u, GOLD); rrect(cr, x - 30 * u, y - 48 * u, 60 * u, 10 * u, 3 * u, GOLD)
    rrect(cr, x + 18 * u, y - 48 * u, 8 * u, 48 * u, 3 * u, GOLD); circle(cr, x - 24 * u, y - 114 * u, 8 * u, GOLD)

def servant(cr, x, y, s, t, **kw):
    pose = dict(mouth="flat", blink=(t % 3) < .12, hairstyle="short"); pose.update(kw)
    return person(cr, x, y, s, shirt=C("ADB5BD"), pants=C("6C757D"), pose=pose)

def rowboat(cr, x, y, w, t):
    cr.new_path(); cr.move_to(x - w / 2, y - 30); cr.line_to(x + w / 2, y - 30); cr.curve_to(x + w * .4, y + 10, x - w * .4, y + 10, x - w / 2, y - 30)
    src(cr, WOOD); cr.fill()
    line(cr, x - w * .1, y - 40, x - w * .5, y + 30 + 10 * math.sin(t * 4), 8, WOOD2)

def scroll(cr, x, y, w, h, lines, k=1.0, rot=0.0):
    if k <= 0: return
    push(cr, x, y, k, rot)
    rrect(cr, -w / 2, -h / 2, w, h, 12, C("F1E3C2"))
    for sy in (-1, 1): rrect(cr, -w / 2 - 14, sy * h / 2 - 16, w + 28, 32, 16, C("D4B483"))
    for i, (s_, sz) in enumerate(lines): text(cr, s_, 0, -h / 2 + 80 + i * (sz + 26), sz, INK, anchor="c")
    cr.restore()

def moon(cr, x, y, r):
    glow(cr, x, y, r * 3, C("FFF3B0"), .25); circle(cr, x, y, r, C("FFF3B0")); circle(cr, x + r * .35, y - r * .2, r * .85, NIGHT1)

def stars(cr, t, n=30):
    for i in range(n):
        x = (i * 397) % W; y = 220 + (i * 211) % 520
        circle(cr, x, y, 3 + (i % 3), WHITE, .4 + .4 * abs(math.sin(t * 2 + i)))

def strait_map(cr, t, night=0.0):
    """top-down: mainland on the right, Salamis island on the left, narrow channel between"""
    g = cairo.LinearGradient(0, 0, 0, H); c1 = lerpc(SEA1, NIGHT1, night); c2 = lerpc(SEA2, NIGHT2, night)
    g.add_color_stop_rgb(0, *c1); g.add_color_stop_rgb(1, *c2); cr.rectangle(-200, -200, W + 400, H + 400); cr.set_source(g); cr.fill()
    land = lerpc(LAND, C("3D3522"), night)
    poly(cr, [(-50, 180), (330, 220), (420, 420), (380, 640), (300, 820), (360, 1000), (310, 1250), (-50, 1250)], land)  # Salamis
    poly(cr, [(1130, 180), (760, 230), (660, 420), (700, 640), (780, 830), (720, 1000), (780, 1250), (1130, 1250)], land)  # Attica
    text(cr, "SALAMIS", 150, 700, 40, INK, .55, anchor="c"); text(cr, "MAINLAND", 930, 700, 40, INK, .55, anchor="c")

# ---------- scenes ----------
def s_hook(cr, lt, d, t):
    bg(cr, C("FF6B35"), C("6A040F")); rays(cr, 540, 600, t, YEL, .1)
    sea(cr, t, C("0096C7"), C("03045E"), 980)
    for i in range(4): trireme(cr, 700 + (i % 2) * 230 - lt * 30, 1040 + (i // 2) * 90, 220, t, PERS, -1, 1)
    sh = math.sin(t * 40) * 6 * max(0, 1 - lt / .6)
    o = themistocles(cr, 300 + sh, 1150, 470, t, "smile", ra=160, ra2=-110, look=1)
    scroll(cr, 690, 620, 380, 230, [("WE'RE ABOUT", 48), ("TO RUN!", 64)], 1, .06)
    pill(cr, 540, 290, "IT WAS A TRAP", 76, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)

def s_odds(cr, lt, d, t):
    bg(cr, C("FFD6A5"), C("FFADAD")); sea(cr, t, SEA1, SEA2, 780)
    pill(cr, 540, 250, "480 BC · SALAMIS", 64, INK, WHITE, back((lt - .05) / .25), -.03)
    n = int(min(15, 2 + lt * 8))
    for i in range(n):
        r, c = divmod(i, 4)
        trireme(cr, 600 + c * 130 + (r % 2) * 50, 880 + r * 100, 170, t, PERS, -1, 1)
    for i in range(3): trireme(cr, 130 + (i % 2) * 120, 920 + i * 120, 200, t, GRK, 1, 1)
    k = back((lt - .6) / .3)
    pill(cr, 260, 470, "UNDER 400", 56, GRK, WHITE, k, -.03)
    pill(cr, 800, 470, "1,207?", 64, PERS, WHITE, back((lt - .9) / .3), .03)
    text(cr, "GREEKS", 260, 580, 40, INK, .7 * min(1, max(0, lt - .6) * 3), anchor="c")
    text(cr, "PERSIA (HERODOTUS)", 800, 580, 40, INK, .7 * min(1, max(0, lt - .9) * 3), anchor="c")

def s_message(cr, lt, d, t):
    bg(cr, NIGHT1, NIGHT2); stars(cr, t); moon(cr, 930, 740, 60)
    sea(cr, t, C("023E8A"), NIGHT2, 990)
    bx = 220 + 480 * ease(lt / d)
    servant(cr, bx, 1010, 300, t, ra=150, ra2=-60, look=1)
    rowboat(cr, bx, 1040, 400, t)
    scroll(cr, 540, 500, 640, 300, [("THE GREEKS WILL FLEE.", 50), ("ATTACK NOW!", 66)], back((lt - .4) / .3), -.03)
    pill(cr, 540, 260, "A SECRET MESSAGE", 64, YEL, INK, back((lt - .05) / .25), -.03)

def s_night(cr, lt, d, t):
    strait_map(cr, t, night=1.0); stars(cr, t, 14); moon(cr, 900, 300, 50)
    pill(cr, 540, 240, "ALL NIGHT. NO REST.", 64, YEL, INK, back((lt - .05) / .25), -.03)
    p = ease(lt / d)
    for i in range(10):
        r, c = divmod(i, 2)
        y = 1250 - p * 520 + r * 120; x = 490 + c * 110
        ship_top(cr, x, y, 120, -math.pi / 2, PERS, t, 1.3)
    for i in range(3): ship_top(cr, 470 + i * 70, 360 + (i % 2) * 50, 110, math.pi / 2, GRK2, t, .2)
    for i in range(3):
        ph = (t * .8 + i / 3) % 1; text(cr, "z", 700 + i * 30, 1000 - ph * 160 - p * 300, 50 + i * 10, WHITE, (1 - ph) * .8)

def s_jam(cr, lt, d, t):
    strait_map(cr, t, night=0.0)
    glow(cr, 540, 700, 360, YEL, .25)
    for i in range(12):
        r, c = divmod(i, 3)
        sh = math.sin(t * 25 + i) * 6
        ship_top(cr, 430 + c * 110 + sh, 640 + r * 115, 120, -math.pi / 2 + (i % 3 - 1) * .5 + math.sin(t + i) * .1, PERS, t, .2)
    p = ease((lt - .3) / .8)
    for i in range(4):
        ship_top(cr, 440 + i * 70, 340 + 170 * p + (i % 2) * 40, 115, math.pi / 2 + (i - 1.5) * .15, GRK2, t, 1.2)
    k = (lt - 1.0)
    if k > 0:
        for j, (x, y) in enumerate([(470, 560), (610, 570), (540, 640)]):
            ph = (k * 1.5 + j * .3) % 1; circle(cr, x, y, 20 + ph * 70, WHITE, .7 * (1 - ph))
    pill(cr, 540, 240, "NO ROOM TO MOVE", 64, YEL, INK, back((lt - .05) / .25), -.03)
    # Xerxes inset on the hill
    kx = back((lt - d * .45) / .3)
    if kx > 0:
        push(cr, 890, 1060, kx * 1.2)
        circle(cr, 0, -60, 150, WHITE); circle(cr, 0, -60, 140, C("FFE8A3"))
        poly(cr, [(-140, 40), (0, -60), (140, 40)], LAND2)
        throne(cr, 10, 0, 160); xerxes(cr, 0, 0, 170, t, "frown", la=150, la2=-150, ra=150, ra2=-150)
        cr.restore()

def s_end(cr, lt, d, t):
    bg(cr, C("FFBE0B"), C("FB5607")); rays(cr, 540, 650, t * .6, WHITE, .14)
    sea(cr, t, C("0096C7"), C("023E8A"), 960)
    trireme(cr, 760, 990, 520, t, PERS, -1, 0, rock=.06 * math.sin(t * 3))
    trireme(cr, 220, 1000, 260, t, GRK, 1, 1)
    themistocles(cr, 230, 960, 240, t, "smile", ra=150, ra2=-30)
    pill(cr, 540, 290, "PICK THE GROUND", 78, INK, WHITE, back((lt - .1) / .25), -.03)
    bubble(cr, 760, 560, 380, 100, "TOO BIG TO TURN", 44, back((lt - .5) / .25), WHITE, INK, tail=1)

BEATS = [
    dict(say="He told his enemy: we're about to run. It was a trap.", cap="He told his enemy: *we're about to run*. It was a *trap*.", scene=s_hook),
    dict(say="Four eighty B C. A huge Persian navy had the Greek fleet, under four hundred ships, cornered at Salamis.", cap="*480 BC*: a *huge Persian navy* vs *under 400* Greek ships.", scene=s_odds),
    dict(say="Themistocles secretly sent a servant to the Persians. The Greeks are about to flee. Attack now.", cap="*Themistocles* sent a servant: *the Greeks will flee. Attack now!*", scene=s_message),
    dict(say="The Persians believed it, and rowed through the night to block the strait.", cap="Persia *believed it* and rowed *all night* to block the strait.", scene=s_night),
    dict(say="At dawn, in the narrow water, their numbers were useless. The Greeks rammed them as Xerxes watched from a hill.", cap="In the *narrow strait*, their numbers were useless. The Greeks *rammed* them.", scene=s_jam),
    dict(say="Don't fight on their terms. Pick the ground where their size doesn't matter. Send this to someone facing a giant.", cap="Pick the ground where *their size doesn't matter*. Send this to someone facing a *giant*.", scene=s_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("43_salamis", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
