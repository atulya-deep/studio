"""Film 45: the Eisenhower matrix. Eisenhower, Address at the Second Assembly of the World Council of Churches,
Evanston, Illinois, 19 Aug 1954 (American Presidency Project): quoting an unnamed former college president, 'I have two
kinds of problems, the urgent and the important. The urgent are not important, and the important are never urgent.'
Eisenhower never drew a grid; the urgent/important 2x2 (Quadrant II = important, not urgent) was popularised by
Stephen Covey, The 7 Habits of Highly Effective People (1989), Habit 3. Common quadrant actions: do / schedule /
delegate / delete."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_fresh import calendar
from film_bundle import book
from scenes3 import podium, tie
from scenes4 import _phone
from film_peak import sheet

BLUE = C("3A86FF"); MINT = C("06D6A0"); PURP = C("8338EC"); SUIT = C("7A6A53"); NAVY = C("14213D")
QCOL = [C("E63946"), C("3A86FF"), C("FFBE0B"), C("ADB5BD")]
QLBL = ["DO IT", "SCHEDULE", "DELEGATE", "DELETE"]

def ike(cr, x, y, s, t, mood="smile", **kw):
    """Eisenhower: bald crown, thin fringe, broad grin, brown suit + tie"""
    pose = dict(mouth=mood, blink=(t % 3.0) < .12); pose.update(kw)
    o = person(cr, x, y, s, shirt=SUIT, pants=C("4A3F31"), hair=SKIN, pose=pose)
    hx, hy = o["head"]; u = o["u"]
    for sx in (-1, 1): ell(cr, hx + sx * 11.5 * u, hy - 3 * u, 2.5 * u, 5 * u, C("C9B79C"))
    cr.new_path(); cr.arc(hx, hy - 1 * u, 12.6 * u, math.pi * 1.25, math.pi * 1.75); cr.set_line_width(1 * u); src(cr, C("C9B79C"), .6); cr.stroke()
    if mood == "smile": ell(cr, hx, hy + 6.5 * u, 4.6 * u, 2.6 * u, WHITE)
    tie(cr, o, C("1D3557")); return o

def flame(cr, x, y, s, t, a=1.0):
    f = 1 + .08 * math.sin(t * 18)
    push(cr, x, y, s / 100 * f)
    for col, k in ((C("E63946"), 1.0), (C("FB8500"), .7), (C("FFD23F"), .4)):
        cr.new_path(); cr.move_to(0, -90 * k); cr.curve_to(50 * k, -30 * k, 50 * k, 30 * k, 0, 40 * k); cr.curve_to(-50 * k, 30 * k, -50 * k, -30 * k, 0, -90 * k)
        src(cr, col, a); cr.fill()
    cr.restore()

def bin_(cr, x, y, s, a=1.0, lid=0.0):
    push(cr, x, y, s / 100)
    poly(cr, [(-40, -50), (40, -50), (32, 50), (-32, 50)], C("495057"), a)
    for i in (-1, 0, 1): line(cr, i * 16, -34, i * 13, 36, 5, WHITE, .5 * a)
    cr.save(); cr.translate(-46, -56); cr.rotate(-lid); rrect(cr, 0, -10, 92, 14, 6, C("343A40"), a); rrect(cr, 34, -20, 24, 10, 4, C("343A40"), a); cr.restore()
    cr.restore()

def handoff(cr, x, y, s, t, a=1.0):
    """a task card flying from left hand to right"""
    push(cr, x, y, s / 100)
    ph = (t * .8) % 1
    rrect(cr, -60 + ph * 70, -40 - 30 * math.sin(ph * math.pi), 60, 44, 8, WHITE, a)
    line(cr, -50 + ph * 70, -24 - 30 * math.sin(ph * math.pi), -10 + ph * 70, -24 - 30 * math.sin(ph * math.pi), 5, MUTED, a)
    for sx in (-1, 1): circle(cr, sx * 60, 20, 18, SKIN, a); rrect(cr, sx * 60 - 14 + (sx > 0) * 14 - (sx < 0) * 14, 26, 28, 40, 10, BLUE if sx < 0 else MINT, a)
    cr.restore()

def ringing(cr, x, y, s, t, k=1.0):
    if k <= 0: return
    sh = math.sin(t * 50) * 6
    push(cr, x + sh, y, k, math.sin(t * 40) * .06); _phone(cr, 0, 0, s, 1, C("E63946"))
    text(cr, "!", 0, s * .14, s * .4, WHITE, anchor="c"); cr.restore()
    for i in range(3):
        ph = (t * 2 + i / 3) % 1; r = s * .45 + ph * s * .5
        for sd in (0, math.pi): ring(cr, x, y, r, 8 * (1 - ph) + 2, RED, .8 * (1 - ph), sd - .5, sd + .5)

def plant(cr, x, y, s, t):
    push(cr, x, y, s / 100)
    for i, (ang, l) in enumerate([(-.5, 90), (0, 120), (.5, 90), (-.25, 70), (.25, 70)]):
        a = ang + .05 * math.sin(t * 1.5 + i)
        line(cr, 0, -40, math.sin(a) * l, -40 - math.cos(a) * l, 8, C("2D6A4F"))
        ell(cr, math.sin(a) * l, -40 - math.cos(a) * l, 26, 14, GREEN, rot=a - math.pi / 2)
    poly(cr, [(-50, -40), (50, -40), (38, 50), (-38, 50)], C("BC6C25"))
    cr.restore()

def grid(cr, x, y, s, t, ks=(0, 0, 0, 0), hi=None, axes=1.0, draw=1.0):
    """Covey-style 2x2: cols URGENT | NOT URGENT, rows IMPORTANT | NOT IMPORTANT. ks = fill reveal per quadrant"""
    h = s / 2
    rrect(cr, x - s / 2 + 12, y - s / 2 + 16, s, s, 30, INK, .2 * draw)
    rrect(cr, x - s / 2, y - s / 2, s, s, 30, WHITE, draw)
    for q in range(4):
        k = ks[q]
        if k <= 0: continue
        qx = x - s / 2 + (q % 2) * h; qy = y - s / 2 + (q // 2) * h
        push(cr, qx + h / 2, qy + h / 2, back(k))
        rrect(cr, -h / 2 + 10, -h / 2 + 10, h - 20, h - 20, 22, QCOL[q], 1 if hi in (None, q) else .35)
        sc = 1.08 + .05 * math.sin(t * 8) if hi == q else 1.0
        cr.scale(sc, sc)
        if q == 0: flame(cr, 0, -10, 100, t)
        elif q == 1: calendar(cr, 0, -20, 150, "MON", "7", NAVY, 1)
        elif q == 2: handoff(cr, 0, -10, 120, t)
        else: bin_(cr, 0, -20, 110, 1, .3 + .2 * math.sin(t * 4))
        text(cr, QLBL[q], 0, h / 2 - 50, 46, WHITE if q != 2 else INK, anchor="c")
        cr.restore()
    p = ease(draw)
    line(cr, x, y - s / 2 + 10, x, y - s / 2 + 10 + (s - 20) * p, 8, INK); line(cr, x - s / 2 + 10, y, x - s / 2 + 10 + (s - 20) * p, y, 8, INK)
    if axes > 0:
        a = min(1, axes)
        text(cr, "URGENT", x - h / 2, y - s / 2 - 28, 40, INK, a, anchor="c"); text(cr, "NOT URGENT", x + h / 2, y - s / 2 - 28, 40, INK, a, anchor="c")
        cr.save(); cr.translate(x - s / 2 - 26, y - h / 2); cr.rotate(-math.pi / 2); text(cr, "IMPORTANT", 0, 0, 36, INK, a, anchor="c"); cr.restore()
        cr.save(); cr.translate(x - s / 2 - 26, y + h / 2); cr.rotate(-math.pi / 2); text(cr, "NOT IMPORTANT", 0, 0, 36, INK, a, anchor="c"); cr.restore()

# ---------- scenes ----------
def e_hook(cr, lt, d, t):
    cr.save(); cr.rectangle(0, 0, W, H * .4); cr.clip(); bg(cr, C("FF006E"), C("E63946")); cr.restore()
    cr.save(); cr.rectangle(0, H * .4, W, H); cr.clip(); bg(cr, C("06D6A0"), C("118AB2")); cr.restore()
    line(cr, 0, H * .4, W, H * .4, 10, WHITE)
    sh = math.sin(t * 40) * 8 * max(0, 1 - lt / .7)
    ringing(cr, 300 + sh, 520, 300, t)
    for i in range(3): envelope(cr, 640 + i * 90, 380 + i * 110 + 10 * math.sin(t * 6 + i), 160)
    pill(cr, 780, 700, "URGENT", 60, WHITE, RED, 1 + .05 * math.sin(t * 9), -.05)
    plant(cr, 300, 1150, 200, t)
    book(cr, 600, 1120, 140, PURP, "", -.08); book(cr, 790, 1110, 140, C("FB5607"), "", .06)
    pill(cr, 760, 900, "IMPORTANT", 60, WHITE, C("118AB2"), 1, .04)
    pill(cr, 540, 230, "PICK ONE", 64, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)

def e_ike(cr, lt, d, t):
    bg(cr, C("F1FAEE"), C("A8DADC")); rays(cr, 540, 600, t, WHITE, .3)
    o = ike(cr, 540, 1060, 560, t, "smile", ra=150, ra2=-50, la=30, la2=40)
    podium(cr, 540, 1180, 420, 260, NAVY)
    pill(cr, 540, 1010, "EVANSTON, 1954", 46, YEL, INK, back((lt - .2) / .25), .02)
    bubble(cr, 400, 330, 640, 140, "\u201cTWO KINDS OF PROBLEMS\u201d", 44, back((lt - .4) / .25), WHITE, INK, tail=1)

def e_covey(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("E09F3E"))
    pill(cr, 620, 240, "STEPHEN COVEY, 1989", 56, INK, WHITE, back((lt - .05) / .25), -.03)
    grid(cr, 580, 720, 700, t, (0, 0, 0, 0), None, (lt - .5) / .4, min(1, lt / .9))
    book(cr, 140, 270, 100, C("1D4E89"), "7 HABITS", -.1, back((lt - .7) / .3))

def e_do(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("E09F3E"))
    k1 = (lt - .1) / .4; k2 = (lt - d * .45) / .4
    grid(cr, 580, 720, 700, t, (k1, k2, 0, 0), 0 if lt < d * .45 else 1, 1, 1)

def e_delegate(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("E09F3E"))
    k3 = (lt - .1) / .4; k4 = (lt - d * .45) / .4
    grid(cr, 580, 720, 700, t, (1, 1, k3, k4), 2 if lt < d * .45 else 3, 1, 1)

def e_end(cr, lt, d, t):
    bg(cr, C("3A86FF"), C("8338EC")); rays(cr, 540, 700, t * .6, WHITE, .12)
    pill(cr, 540, 250, "GUARD THIS BOX", 70, YEL, INK, back((lt - .05) / .25), -.03)
    k = back((lt - .1) / .3)
    if k > 0:
        push(cr, 540, 700, k)
        rrect(cr, -330, -330, 660, 660, 40, QCOL[1]); ring(cr, 0, 0, 0, 0, WHITE)
        calendar(cr, 0, -60, 260, "MON", "7", NAVY, 1)
        text(cr, "SCHEDULE", 0, 250, 70, WHITE, anchor="c")
        cr.restore()
    for i, lb in enumerate(["EXERCISE", "LEARNING", "PEOPLE"]):
        pill(cr, 230 + i * 310, 1110, lb, 40, WHITE, INK, back((lt - .5 - i * .2) / .25), (-1) ** i * .04)

BEATS = [
    dict(say="The urgent are not important, and the important are never urgent.", cap="\u201cThe urgent are *not important*, the important are *never urgent*.\u201d", scene=e_hook),
    dict(say="President Eisenhower said that in 1954, quoting a college president.", cap="*Eisenhower*, 1954, quoting a *college president*.", scene=e_ike),
    dict(say="Decades later, Stephen Covey turned the idea into a simple grid.", cap="Later, *Stephen Covey* made it a *grid*.", scene=e_covey),
    dict(say="Urgent and important? Do it now. Important, not urgent? Schedule it.", cap="Urgent + important: *do it*. Important only: *schedule it*.", scene=e_do),
    dict(say="Urgent, not important? Hand it off. Neither? Delete it.", cap="Urgent only: *hand it off*. Neither: *delete it*.", scene=e_delegate),
    dict(say="Guard the schedule box: exercise, learning, people. Nothing in there ever rings. Send this to your always busy friend.", cap="Guard the *schedule* box. Nothing there *ever rings*. Send this to your *always busy* friend.", scene=e_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("45_eisenhower_box", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
