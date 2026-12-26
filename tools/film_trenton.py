"""Film 49: Trenton, 26 December 1776. After months of defeats, Washington crossed the Delaware at McConkey's Ferry on
the night of 25 December with about 2,400 men, in a nor'easter (sleet, ice), and marched about nine miles to Trenton.
Two other columns (Ewing at Trenton Ferry, Cadwalader near Bristol) could not get across the icy river. At daybreak on
26 December the Americans struck about 1,500 Hessians under Col. Rall: 22 Hessians killed, 83 wounded, about 800
captured (905 in all); American losses about 5 wounded, none killed in the fighting. Rall was mortally wounded.
Sources: American Battlefield Trust (battlefields.org), History.com, Wikipedia 'Battle of Trenton'."""
import sys, math, random
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_franklin import tricorn
from film_habit66 import stamp
from film_salamis import moon, stars
from film_peak import sheet

NIGHT1 = C("0B1D3A"); NIGHT2 = C("02040F"); RIVER = C("355C7D"); ICE = C("E8F4FA"); SNOW = C("F1F5F9")
CONT = C("1D3557"); BUFF = C("E9D8A6"); HESS = C("264653"); BRASS = C("D4A72C"); WOOD = C("8B5E3C"); WOOD2 = C("5C3A21")
PA = C("8FA88A"); NJ = C("A3B18A"); SKYD = C("F4A261"); SKYD2 = C("6D597A")

def sleet(cr, t, a=.6, n=70):
    for i in range(n):
        x = ((i * 137) % 1300 - 100 + t * 380) % 1300 - 100; y = ((i * 263) % 2000 + t * 1300 + i * 7) % 2000 - 40
        line(cr, x, y, x - 16, y + 46, 3, WHITE, a * (.4 + .6 * ((i * 7) % 5) / 4))

def washington(cr, x, y, s, t, mood="flat", **kw):
    """blue coat, buff waistcoat, white hair queue, tricorn"""
    pose = dict(mouth=mood, blink=(t % 3.3) < .12); pose.update(kw)
    o = person(cr, x, y, s, shirt=CONT, pants=BUFF, hair=C("E5E5E5"), pose=pose)
    u = o["u"]; rrect(cr, x - 6 * u, y - 80 * u, 12 * u, 36 * u, 3 * u, BUFF)
    for k in range(3): circle(cr, x + 9 * u, y - 74 * u + k * 10 * u, 1.6 * u, GOLD)
    rrect(cr, x - 17 * u, y - 82 * u, 8 * u, 4 * u, 2 * u, GOLD); rrect(cr, x + 9 * u, y - 82 * u, 8 * u, 4 * u, 2 * u, GOLD)  # epaulettes
    tricorn(cr, o, INK)
    return o

def continental(cr, x, y, s, t, i=0, mood="flat", **kw):
    pose = dict(mouth=mood, blink=((t + i * .6) % 3.1) < .12); pose.update(kw)
    o = person(cr, x, y, s, shirt=[C("6B4F3A"), CONT, C("5B6B3A")][i % 3], pants=[BUFF, C("8D8D8D"), BUFF][i % 3], pose=pose)
    tricorn(cr, o, INK); return o

def hessian(cr, x, y, s, t, i=0, mood="o", **kw):
    """dark coat, tall brass mitre cap"""
    pose = dict(mouth=mood, blink=False, la=170, la2=-10, ra=170, ra2=10); pose.update(kw)
    o = person(cr, x, y, s, shirt=HESS, pants=C("F2E8CF"), hair=C("6F4518"), pose=pose)
    hx, hy = o["head"]; u = o["u"]
    poly(cr, [(hx - 13 * u, hy - 6 * u), (hx + 13 * u, hy - 6 * u), (hx + 4 * u, hy - 40 * u), (hx - 4 * u, hy - 40 * u)], BRASS)
    circle(cr, hx, hy - 40 * u, 3.5 * u, WHITE)
    return o

def boat(cr, x, y, w, t, k=1.0):
    """Durham boat: long flat dark hull with oars"""
    if k <= 0: return
    bob = 6 * math.sin(t * 2.4)
    push(cr, x, y + bob, k, .02 * math.sin(t * 1.7))
    for j in range(4):
        ox = -w * .3 + j * w * .2; sw = math.sin(t * 3 + j * .4)
        line(cr, ox, -20, ox - 50 - sw * 25, 60, 9, WOOD2)
    cr.new_path(); cr.move_to(-w / 2, -40); cr.line_to(w / 2, -40); cr.line_to(w / 2 - 40, 20); cr.line_to(-w / 2 + 40, 20); cr.close_path(); src(cr, WOOD); cr.fill()
    line(cr, -w / 2, -40, w / 2, -40, 10, WOOD2)
    cr.restore()

def floes(cr, t, top, n=9, a=1.0):
    for i in range(n):
        x = ((i * 233 + t * 40 * (1 + i % 3)) % 1300) - 110; y = top + 50 + (i * 97) % 380
        ell(cr, x, y, 70 + (i % 3) * 30, 18 + (i % 2) * 8, ICE, .85 * a, rot=(i % 4 - 1.5) * .1)

def river_scene(cr, t, top=980):
    bg(cr, NIGHT1, NIGHT2); stars(cr, t, 20)
    rrect(cr, -200, top, W + 400, H, 0, RIVER)
    for j in range(5):
        y = top + 40 + j * 90; polyline(cr, [(-100 + i * 40, y + 8 * math.sin(i * .9 + t * 2 + j)) for i in range(32)], 4, WHITE, .14)
    floes(cr, t, top)

MAPR = [(470 + 60 * math.sin(i * .5), 330 + i * 60) for i in range(15)]   # Delaware, north at top

def tmap(cr, t):
    bg(cr, PA, C("6A8A68"))
    cr.new_path(); cr.move_to(MAPR[0][0], -50)
    for p in MAPR: cr.line_to(*p)
    cr.line_to(MAPR[-1][0], H); cr.line_to(W + 100, H); cr.line_to(W + 100, -50); cr.close_path(); src(cr, NJ); cr.fill()
    polyline(cr, [(MAPR[0][0], 250)] + MAPR + [(MAPR[-1][0], 1260)], 70, RIVER)
    for i, (x, y) in enumerate(MAPR[::2]): ell(cr, x + 6 * math.sin(t + i), y, 22, 7, ICE, .8)
    text(cr, "PENNSYLVANIA", 60, 1220, 36, INK, .55); text(cr, "NEW JERSEY", 1020, 1220, 36, INK, .55, anchor="r")
    text(cr, "DELAWARE R.", 220, 840, 30, C("1D3557"), .7)

def camp(cr, x, y, k=1.0):
    if k <= 0: return
    push(cr, x, y, k)
    for j in range(3): poly(cr, [(-70 + j * 55, 20), (-45 + j * 55, -30), (-20 + j * 55, 20)], C("F2E8CF")); line(cr, -45 + j * 55, -30, -45 + j * 55, 20, 3, INK, .5)
    text(cr, "TRENTON", 0, 80, 44, INK, anchor="c"); cr.restore()

def arrow(cr, pts, k, col, w=16):
    """animated arrow along a polyline, k 0..1"""
    if k <= 0: return
    L = [0.0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    tot = L[-1] * min(1, k); out = [pts[0]]
    for i in range(1, len(pts)):
        if L[i] <= tot: out.append(pts[i])
        else:
            a, b = pts[i - 1], pts[i]; f = (tot - L[i - 1]) / (L[i] - L[i - 1]); out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); break
    polyline(cr, out, w, col)
    (x1, y1), (x2, y2) = out[-2] if len(out) > 1 else out[0], out[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    poly(cr, [(x2 + math.cos(ang) * 30, y2 + math.sin(ang) * 30), (x2 + math.cos(ang + 2.4) * 30, y2 + math.sin(ang + 2.4) * 30), (x2 + math.cos(ang - 2.4) * 30, y2 + math.sin(ang - 2.4) * 30)], col)

# ---------- scenes ----------
def t_hook(cr, lt, d, t):
    river_scene(cr, t, 900)
    moon(cr, 900, 480, 60)
    sh = math.sin(t * 40) * 6 * max(0, 1 - lt / .7)
    bx = 520 + sh
    for i, xx in enumerate([-260, -150, 130, 240]): continental(cr, bx + xx, 920, 230, t, i, "flat", sit=True, la=70, la2=-40, ra=70, ra2=-40)
    washington(cr, bx - 10, 900, 330, t, "flat", ra=150, ra2=-10, look=1)
    boat(cr, bx, 960, 760, t)
    floes(cr, t + 3, 960, 5)
    sleet(cr, t, .55)
    pill(cr, 540, 300, "CHRISTMAS NIGHT, 1776", 62, YEL, INK, 1 + .05 * math.sin(t * 9), -.04)
    pill(cr, 540, 1190, "ATTACK? IN THIS?!", 54, RED, WHITE, 1 + .04 * math.sin(t * 8 + 1), .03)

def t_plan(cr, lt, d, t):
    tmap(cr, t)
    pill(cr, 540, 260, "MONTHS OF DEFEATS", 60, INK, WHITE, back((lt - .05) / .25), -.03)
    camp(cr, 760, 980, back((lt - .2) / .3))
    k = back((lt - .4) / .3)
    if k > 0:
        hessian(cr, 960, 900, 190 * k, t, 0, "smile", la=12, la2=8, ra=12, ra2=8)
        text(cr, "HESSIANS", 960, 950, 34, INK, min(1, k), anchor="c")
    washington(cr, 230, 640, 220 * back((lt - .1) / .3), t, "flat", look=1)
    arrow(cr, [(320, 520), (560, 520), (650, 740), (720, 900)], (lt - .9) / 1.6, YEL)
    pill(cr, 700, 600, "SURPRISE", 52, YEL, INK, back((lt - 1.6) / .25), .06)

def t_ice(cr, lt, d, t):
    tmap(cr, t)
    camp(cr, 760, 980)
    pill(cr, 540, 260, "3 CROSSINGS PLANNED", 60, INK, WHITE, back((lt - .05) / .25), -.03)
    arrow(cr, [(320, 520), (560, 520), (650, 740), (720, 900)], (lt - .2) / .8, YEL)
    for j, (y, k0) in enumerate([(1040, .3), (1150, .45)]):
        kk = (lt - k0) / .6
        arrow(cr, [(200, y), (MAPR[-1][0] - 60 if y > 1100 else 420, y)], min(kk, 1), WHITE, 14)
        if kk > 1: cross(cr, 480, y, 46, RED, back((kk - 1) / .4))
    pill(cr, 250, 900, "ICE!", 60, ICE, INK, back((lt - 1.3) / .25), -.08)
    pill(cr, 820, 560, "1 GOT ACROSS", 46, YEL, INK, back((lt - 1.6) / .25), .05)

def t_march(cr, lt, d, t):
    bg(cr, C("1B263B"), C("0D1B2A"))
    ell(cr, 300, 1040, 800, 220, SNOW); rrect(cr, -50, 1040, W + 100, 900, 0, SNOW)
    for i in range(7):
        x = (i * 190 + t * 70) % 1400 - 200
        continental(cr, x, 1150 - (i % 2) * 40, 300, t, i, "flat", swing=math.sin(t * 6 + i), look=1)
    sleet(cr, t, .7, 90)
    pill(cr, 300, 320, "2,400 MEN", 66, YEL, INK, back((lt - .1) / .25), -.04)
    pill(cr, 760, 470, "9 MILES", 66, WHITE, INK, back((lt - d * .45) / .25), .05)

def t_dawn(cr, lt, d, t):
    bg(cr, SKYD, SKYD2)
    circle(cr, 540, 900, 160, C("FFD166"), .9)
    rrect(cr, -50, 900, W + 100, 1100, 0, SNOW)
    for i in range(4): hessian(cr, 560 + i * 120, 1120, 230, t, i, "o")
    continental(cr, 200, 1150, 320, t, 0, "smile", la=100, la2=-10, look=1)
    continental(cr, 340, 1170, 300, t, 1, "smile", la=100, la2=-10, look=1)
    k1 = back((lt - .1) / .3); k2 = back((lt - d * .45) / .3)
    if k1 > 0:
        push(cr, 290, 470, k1, -.03); rrect(cr, -230, -130, 460, 260, 34, INK, .92)
        text(cr, "~900", 0, 30, 120, C("FF6B6B"), anchor="c"); text(cr, "HESSIANS LOST", 0, 95, 34, WHITE, anchor="c"); cr.restore()
    if k2 > 0:
        push(cr, 790, 470, k2, .03); rrect(cr, -230, -130, 460, 260, 34, INK, .92)
        text(cr, "0", 0, 30, 120, GREEN, anchor="c"); text(cr, "AMERICANS KILLED", 0, 95, 34, WHITE, anchor="c"); cr.restore()
    pill(cr, 540, 260, "DAWN, DEC 26", 58, WHITE, INK, back((lt - .05) / .25), -.02)

def t_end(cr, lt, d, t):
    bg(cr, C("E63946"), C("1D3557")); rays(cr, 540, 700, t * .6, WHITE, .1)
    pill(cr, 540, 260, "THE TRENTON MOVE", 70, YEL, INK, back((lt - .05) / .25), -.03)
    k = back((lt - .15) / .3)
    if k > 0:
        push(cr, 540, 1060, k); washington(cr, 0, 0, 640, t, "smile", ra=150, ra2=-20); cr.restore()
    pill(cr, 540, 1180, "STRIKE WHEN NO ONE EXPECTS IT", 46, WHITE, INK, back((lt - d * .3) / .25), .02)

BEATS = [
    dict(say="Christmas night, 1776. A freezing storm. Who would attack in this?", cap="Christmas night, 1776. Who attacks *in this*?", scene=t_hook),
    dict(say="After months of defeats, George Washington planned a surprise on the Hessian troops at Trenton.", cap="After months of defeats, Washington plans a *surprise*.", scene=t_plan),
    dict(say="Three columns were meant to cross the Delaware. Ice stopped two of them.", cap="Three crossings planned. *Ice stopped two*.", scene=t_ice),
    dict(say="He went anyway: about 2,400 men, through sleet, then a nine-mile march.", cap="He went anyway: *2,400 men*, *9 miles* of sleet.", scene=t_march),
    dict(say="At dawn they struck. About 900 Hessians were killed, wounded, or captured. No Americans died in the fight.", cap="About *900* Hessians lost. *Zero* Americans killed in the fight.", scene=t_dawn),
    dict(say="Strike when the other side is sure nobody would. Send this to someone planning a comeback.", cap="Strike when they're sure *nobody would*. Send this to someone planning a *comeback*.", scene=t_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("49_trenton", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
