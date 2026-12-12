"""Film 42: the planning fallacy. Buehler, Griffin & Ross (1994), 'Exploring the "planning fallacy": Why people
underestimate their task completion times', JPSP 67(3):366-381, Study 1: psychology honours students predicted when
they would submit their thesis. Average best-guess prediction 33.9 days; 'worst case, if everything went as poorly as
it possibly could' 48.6 days; actual average 55.5 days (n = 33 who finished). Only 29.7% finished by their predicted
time. The authors' account: people focus on plan-based scenarios for the task at hand and neglect past experience."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_fresh import calendar
from film_franklin import storm
from film_peak import sheet

BLUE = C("3A86FF"); MINT = C("06D6A0"); PURP = C("8338EC")

def thesis(cr, x, y, s, n=4, rot=0.0, k=1.0):
    """stack of papers / bound thesis"""
    if k <= 0: return
    push(cr, x, y, k * s / 100, rot)
    for i in range(n): rrect(cr, -60 + i * 2, -i * 9, 120, 150, 6, WHITE if i % 2 else C("EDEDE9"));
    rrect(cr, -60 + n * 2, -n * 9, 120, 150, 6, C("1D4E89"))
    rrect(cr, -40 + n * 2, -n * 9 + 30, 80, 18, 4, GOLD); rrect(cr, -30 + n * 2, -n * 9 + 60, 60, 8, 3, WHITE, .7)
    cr.restore()

def student(cr, x, y, s, t, shirt, mood="smile", **kw):
    pose = dict(mouth=mood, blink=(t % 3.2) < .12); pose.update(kw)
    return person(cr, x, y, s, shirt=shirt, pants=INK, pose=pose)

def sweat(cr, o, t):
    hx, hy = o["head"]; u = o["u"]
    for i in range(2):
        ph = (t * 1.6 + i * .5) % 1
        ell(cr, hx + (14 + i * 4) * u, hy - 8 * u + ph * 20 * u, 2.5 * u, 4 * u, C("90E0EF"), 1 - ph)

def hbar(cr, x0, y, w, h, lbl, val, col, k, tag):
    if k <= 0: return
    ww = w * ease(k); rrect(cr, x0, y - h / 2, ww, h, h / 2, col)
    text(cr, tag, x0, y - h / 2 - 18, 38, INK, .75)
    if k > .5: text(cr, val, x0 + ww - 20, y + h * .2, h * .55, WHITE, anchor="r")

def tiny(cr, x, y, s, col, a=1.0):
    u = s / 100; circle(cr, x, y - 78 * u, 16 * u, col, a); rrect(cr, x - 20 * u, y - 58 * u, 40 * u, 58 * u, 16 * u, col, a)

# ---------- scenes ----------
def p_hook(cr, lt, d, t):
    bg(cr, C("3A86FF"), C("8338EC")); rays(cr, 540, 700, t, WHITE, .1)
    sh = math.sin(t * 40) * 6 * max(0, 1 - lt / .6)
    calendar(cr, 320 + sh, 720, 420, "DONE IN", "34", RED, 1, -.05)
    text(cr, "DAYS", 320 + sh, 920, 50, INK, anchor="c")
    o = student(cr, 790, 1190, 430, t, MINT, "smile", ra=150, ra2=-60, look=-1)
    thesis(cr, o["rh"][0] + 10, o["rh"][1] - 60, 90, 4, .1)
    pill(cr, 540, 290, "HOW LONG WILL IT TAKE?", 64, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)

def p_worst(cr, lt, d, t):
    bg(cr, C("ADB5BD"), C("2B2D42"))
    cr.save(); cr.translate(540, 470); cr.scale(2.2, 2.2); storm(cr, 0, 0, t, back((lt - .05) / .3)); cr.restore()
    pill(cr, 540, 230, "WORST CASE?", 66, YEL, INK, back((lt - .05) / .25), -.03)
    calendar(cr, 300, 780, 330, "WORST", "49", PURP, back((lt - .3) / .3), .06)
    o = student(cr, 780, 1190, 420, t, MINT, "o", la=150, la2=-150, ra=150, ra2=-150)
    sweat(cr, o, t)

def p_real(cr, lt, d, t):
    bg(cr, C("F8F9FA"), C("DEE2E6"))
    pill(cr, 540, 260, "THE REAL AVERAGE", 62, INK, WHITE, back((lt - .05) / .25), -.03)
    x0, w0 = 110, 860; s = w0 / 60
    hbar(cr, x0, 480, 33.9 * s, 110, "GUESS", "34", MINT, (lt - .15) / .4, "THEIR GUESS")
    hbar(cr, x0, 690, 48.6 * s, 110, "WORST", "49", PURP, (lt - .5) / .4, "THEIR WORST CASE")
    hbar(cr, x0, 900, 55.5 * s, 110, "REAL", "55", RED, (lt - d * .45) / .5, "REALITY")
    k = (lt - d * .45 - .5)
    if k > 0:
        xw = x0 + 48.6 * s; line(cr, xw, 420, xw, 980, 6, INK, .7, dash=[14, 10])
        pill(cr, 600, 1060, "LONGER THAN WORST CASE", 42, RED, WHITE, back(k / .25), .03)

def p_three(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("E09F3E"))
    pill(cr, 540, 260, "FINISHED BY THEIR GUESS", 54, INK, WHITE, back((lt - .05) / .25), -.03)
    for i in range(10):
        x = 150 + (i % 5) * 195; y = 640 + (i // 5) * 300
        k = back((lt - .1 - i * .07) / .2)
        if k <= 0: continue
        col = GREEN if i < 3 else C("ADB5BD")
        push(cr, x, y, k); tiny(cr, 0, 0, 200, col)
        cr.restore()
        if i < 3: check(cr, x + 40, y - 170, 50, GREEN, back((lt - 1.0 - i * .1) / .2))
        else: cross(cr, x + 40, y - 170, 46, RED, back((lt - 1.3 - i * .05) / .2))
    pill(cr, 540, 1060, "ONLY 3 IN 10", 66, RED, WHITE, back((lt - d * .5) / .25), .03)

def p_why(cr, lt, d, t):
    bg(cr, C("06D6A0"), C("118AB2")); rays(cr, 540, 700, t, WHITE, .08)
    pill(cr, 540, 250, "THE PLANNING FALLACY", 62, YEL, INK, back((lt - .05) / .25), -.03)
    o = student(cr, 300, 1190, 420, t, PINK, "smile", look=1, hairstyle="bun")
    # thought bubble: smooth plan arrow (bright) vs messy past (faded)
    circle(cr, 400, 700, 18, WHITE); circle(cr, 440, 640, 26, WHITE)
    rrect(cr, 430, 360, 560, 260, 60, WHITE)
    p = ease((lt - .2) / .8)
    if p > 0:
        pts = [(480 + 430 * i / 20 * p, 560 - 140 * i / 20 * p) for i in range(21)]
        polyline(cr, pts, 16, GREEN); text(cr, "THE PLAN", 500, 420, 40, GREEN)
    k = ease((lt - d * .5) / .5)
    if k > 0:
        pts = [(480 + i * 21, 560 - 60 * math.sin(i * 1.3) - i * 3) for i in range(21)]
        polyline(cr, pts, 10, MUTED, .7 * k, dash=[12, 10]); text(cr, "THE PAST", 760, 600, 36, MUTED, k)
        cross(cr, 900, 470, 60, RED, back((lt - d * .65) / .25))
    pill(cr, 760, 1040, "BUEHLER ET AL. 1994", 38, INK, WHITE, back((lt - .4) / .25), .03)

def p_end(cr, lt, d, t):
    bg(cr, C("FFBE0B"), C("FB5607")); rays(cr, 540, 700, t * .6, WHITE, .14)
    pill(cr, 540, 280, "PLAN FROM YOUR PAST", 70, INK, WHITE, back((lt - .1) / .25), -.03)
    # notebook of past tasks
    push(cr, 330, 720, back((lt - .2) / .3), -.05)
    rrect(cr, -200, -260, 400, 520, 24, WHITE); rrect(cr, -200, -260, 40, 520, 0, C("E63946"))
    text(cr, "LAST TIME", -130, -190, 40, INK)
    for i, (a, b) in enumerate([("REPORT", "9 DAYS"), ("MOVE", "3 WKS"), ("ESSAY", "12 DAYS")]):
        text(cr, a, -130, -100 + i * 110, 36, MUTED); text(cr, b, 170, -100 + i * 110, 40, INK, anchor="r")
        line(cr, -140, -80 + i * 110, 170, -80 + i * 110, 3, MUTED, .4)
    cr.restore()
    o = student(cr, 800, 1190, 420, t, MINT, "smile", ra=140, ra2=-70, look=-1)
    check(cr, 800, 620, 110, GREEN, back((lt - .7) / .3))

BEATS = [
    dict(say="Students guessed they'd finish their thesis in thirty four days.", cap="Students guessed: thesis done in *34 days*.", scene=p_hook),
    dict(say="They also gave a worst case, if everything went wrong. Forty nine days.", cap="Worst case, if *everything* went wrong: *49 days*.", scene=p_worst),
    dict(say="The real average? Fifty five days. Longer than their worst case.", cap="Real average: *55 days*. Longer than their *worst case*.", scene=p_real),
    dict(say="Only about three in ten finished by the date they predicted.", cap="Only *3 in 10* finished by their own date.", scene=p_three),
    dict(say="It's called the planning fallacy. We picture the plan going well, and forget how long things took before.", cap="The *planning fallacy*: we picture the plan, and forget our *past*.", scene=p_why),
    dict(say="So check how long a similar task really took last time, and plan for that. Send this to your most optimistic friend.", cap="Plan from how long it *really took last time*. Send this to your most *optimistic* friend.", scene=p_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("42_planning_fallacy", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
