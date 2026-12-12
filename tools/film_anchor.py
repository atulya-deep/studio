"""Film 41: anchoring with a wheel of fortune. Tversky & Kahneman (1974), 'Judgment under Uncertainty: Heuristics and
Biases', Science 185:1124-1131: a number between 0 and 100 was set by spinning a wheel of fortune in the subjects'
presence; subjects said whether it was higher or lower than the true value, then estimated it. 'The median estimates of
the percentage of African countries in the United Nations were 25 and 45 for groups that received 10 and 65,
respectively, as starting points. Payoffs for accuracy did not reduce the anchoring effect.' (Kahneman, Thinking, Fast
and Slow (2011) ch. 11: the wheel was rigged to stop only at 10 or 65.)"""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill, face
from film_franklin import coin
from film_peak import sheet

BLUE = C("3A86FF"); MINT = C("06D6A0"); NAVY = C("14213D"); SEA = C("4CC9F0")
SEG = [C("FF006E"), C("FFBE0B"), C("3A86FF"), C("06D6A0"), C("8338EC"), C("FB5607")]
NUMS = ["10", "65", "10", "65", "10", "65", "10", "65", "10", "65"]

def wheel(cr, x, y, r, ang, k=1.0, hi=None):
    """wheel of fortune with 10 segments; pointer on top. hi = index of segment highlighted under pointer"""
    if k <= 0: return
    push(cr, x, y, k); n = len(NUMS)
    circle(cr, 8, 14, r + 26, INK, .25); circle(cr, 0, 0, r + 26, C("6E4A2F")); circle(cr, 0, 0, r + 12, GOLD)
    for i in range(n):
        a0 = ang + i * 2 * math.pi / n - math.pi / 2 - math.pi / n; a1 = a0 + 2 * math.pi / n
        cr.new_path(); cr.move_to(0, 0); cr.arc(0, 0, r, a0, a1); cr.close_path(); src(cr, SEG[i % len(SEG)]); cr.fill()
        am = (a0 + a1) / 2
        cr.save(); cr.translate(math.cos(am) * r * .7, math.sin(am) * r * .7); cr.rotate(am + math.pi / 2)
        text(cr, NUMS[i], 0, r * .07, r * .2, WHITE, anchor="c"); cr.restore()
    for i in range(n):
        a = ang + i * 2 * math.pi / n - math.pi / 2 - math.pi / n; circle(cr, math.cos(a) * (r + 12), math.sin(a) * (r + 12), 8, WHITE)
    circle(cr, 0, 0, r * .16, GOLD); circle(cr, 0, 0, r * .08, C("6E4A2F"))
    poly(cr, [(-30, -r - 40), (30, -r - 40), (0, -r + 30)], RED); circle(cr, 0, -r - 40, 22, RED)
    cr.restore()

def wheel_ang(lt, land, spin=9.0, dur=1.6, n=10):
    """angle so the wheel decelerates and lands with segment `land` under the top pointer"""
    target = -land * 2 * math.pi / n + spin * 2 * math.pi
    return target * ease(lt / dur)

def globe(cr, x, y, r, t):
    circle(cr, x + 8, y + 12, r, INK, .2); circle(cr, x, y, r, SEA)
    cr.save(); cr.arc(x, y, r, 0, 2 * math.pi); cr.clip()
    sh = (t * 30) % (r * 2)
    for dx, dy, rx, ry in [(-.3, -.3, .35, .22), (.25, .1, .22, .42), (-.25, .35, .2, .14), (.55, -.4, .2, .12)]:
        for o in (0, -r * 2, r * 2):
            ell(cr, x + dx * r + sh + o - r * .3, y + dy * r, rx * r, ry * r, GREEN)
    cr.restore(); ring(cr, x, y, r, 8, WHITE, .6)

def anchor(cr, x, y, s, col=NAVY, rot=0.0):
    push(cr, x, y, s / 100, rot)
    ring(cr, 0, -86, 14, 7, col); line(cr, 0, -72, 0, 50, 12, col); line(cr, -34, -48, 34, -48, 10, col)
    cr.new_path(); cr.arc(0, 0, 56, .25, math.pi - .25); cr.set_line_width(12); src(cr, col); cr.stroke()
    for sx in (-1, 1): poly(cr, [(sx * 64, 6), (sx * 44, 22), (sx * 60, 34)], col)
    cr.restore()

def bar(cr, x, y0, w, hmax, v, lbl, col, k):
    h = hmax * v * ease(k)
    rrect(cr, x - w / 2, y0 - h, w, h, 18, col)
    if k > .3: text(cr, lbl, x, y0 - h - 26, 76, INK, min(1, (k - .3) * 3), anchor="c")

def scientist(cr, x, y, s, t, shirt, **kw):
    pose = dict(mouth="smile", blink=(t % 3.1) < .12); pose.update(kw)
    o = person(cr, x, y, s, shirt=WHITE, pants=C("4A4E69"), pose=pose)
    hx, hy = o["head"]; u = o["u"]; rrect(cr, x - 4 * u, y - 82 * u, 8 * u, 26 * u, 2 * u, shirt)  # tie
    return o

# ---------- scenes ----------
def a_hook(cr, lt, d, t):
    bg(cr, C("FF006E"), C("8338EC")); rays(cr, 540, 720, t, WHITE, .1)
    sh = math.sin(t * 40) * 6 * max(0, 1 - lt / .6)
    wheel(cr, 540 + sh, 760, 330, t * 7.5)
    pill(cr, 540, 280, "A RANDOM SPIN...", 72, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)
    pill(cr, 230, 1170, "10?", 70, WHITE, INK, back((lt - .1) / .25), -.1)
    pill(cr, 850, 1170, "65?", 70, WHITE, INK, back((lt - .25) / .25), .1)

def a_rig(cr, lt, d, t):
    bg(cr, C("E0FBFC"), C("98C1D9"))
    pill(cr, 540, 250, "1974 · TVERSKY & KAHNEMAN", 52, INK, WHITE, back((lt - .05) / .25), -.03)
    half = d * .5; first = lt < half
    land = 0 if first else 1; ll = lt if first else lt - half
    wheel(cr, 540, 640, 230, wheel_ang(ll, land, 5, 1.1))
    if ll > 1.1:
        pill(cr, 540, 960, "STOPPED AT " + NUMS[land], 60, RED if first else BLUE, WHITE, back((ll - 1.1) / .25), .03)
    scientist(cr, 170, 1190, 380, t, RED, ra=140, ra2=-30, look=1)
    o = scientist(cr, 910, 1190, 380, t, BLUE, la=150, la2=-30, look=-1, mouth="o")
    glasses(cr, o)
    bubble(cr, 880, 420, 230, 86, "RIGGED", 44, back((lt - .5) / .25), YEL, INK, tail=-1)

def a_question(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("E09F3E"))
    globe(cr, 540, 620, 250, t)
    text(cr, "?", 800, 470, 220, RED, back((lt - .2) / .3) if lt > .2 else 0, anchor="c")
    pill(cr, 540, 260, "% OF UN COUNTRIES THAT ARE AFRICAN?", 42, INK, WHITE, back((lt - .05) / .25), -.02)
    for i, (x, sh) in enumerate([(200, PINK), (540, MINT), (880, BLUE)]):
        o = person(cr, x, 1200, 300, shirt=sh, pants=INK, pose=dict(mouth="flat", ra=150, ra2=-150, look=(-1, 0, 1)[i] * .5, blink=(t % 2.7 + i * .3) < .12))
        for j in range(3):
            ph = (t * 1.4 + j * .33 + i * .2) % 1
            circle(cr, o["head"][0] + 50 + ph * 30, o["head"][1] - 50 - ph * 60, 6 + j * 3, WHITE, .9 * (1 - ph))

def a_result(cr, lt, d, t):
    bg(cr, C("F8F9FA"), C("DEE2E6"))
    y0 = 1100
    line(cr, 100, y0, 980, y0, 6, INK, .4)
    wheel(cr, 300, 340, 110, -0 * 2 * math.pi / 10, back((lt - .0) / .3))
    wheel(cr, 780, 340, 110, -1 * 2 * math.pi / 10, back((lt - .5) / .3))
    pill(cr, 300, 500, "SAW 10", 46, RED, WHITE, back((lt - .1) / .25))
    pill(cr, 780, 500, "SAW 65", 46, BLUE, WHITE, back((lt - .6) / .25))
    bar(cr, 300, y0, 220, 1000, .25, "25%", RED, (lt - .4) / .7)
    bar(cr, 780, y0, 220, 1000, .45, "45%", BLUE, (lt - d * .5) / .7)
    text(cr, "MEDIAN GUESS", 540, y0 + 70, 40, MUTED, anchor="c")

def a_drag(cr, lt, d, t):
    bg(cr, C("06D6A0"), C("118AB2")); rays(cr, 540, 700, t, WHITE, .08)
    pill(cr, 540, 260, "A MEANINGLESS NUMBER", 62, YEL, INK, back((lt - .05) / .25), -.03)
    # anchor on the right pulls a guess tag across via a chain
    p = ease(lt / (d * .6)); gx = 260 + 300 * p
    anchor(cr, 860, 760 + 10 * math.sin(t * 3), 260, NAVY, .1 * math.sin(t * 2))
    pts = [(gx + 80, 680)] + [(gx + 80 + (780 - gx - 80) * i / 8, 680 + 40 * math.sin(i / 8 * math.pi)) for i in range(1, 9)]
    polyline(cr, pts, 10, INK, .8, dash=[20, 10])
    rrect(cr, gx - 110, 610, 200, 140, 26, WHITE); text(cr, "GUESS", gx - 10, 660, 36, MUTED, anchor="c")
    text(cr, f"{int(25 + 20 * p)}%", gx - 10, 730, 64, INK, anchor="c")
    k = back((lt - d * .5) / .3)
    if k > 0:
        coin(cr, 230, 1000, 70 * k); coin(cr, 330, 1030, 60 * k)
        cross(cr, 280, 1010, 170, RED, back((lt - d * .65) / .25))
        pill(cr, 700, 1020, "PAYING DIDN'T HELP", 44, INK, WHITE, k, .03)

def a_end(cr, lt, d, t):
    bg(cr, C("FFBE0B"), C("FB5607")); rays(cr, 540, 700, t * .6, WHITE, .14)
    desk(cr, 160, 1010, 760, BROWN, 170)
    person(cr, 250, 1190, 400, shirt=MINT, pants=INK, pose=dict(mouth="smile", ra=120, ra2=-40, look=1, blink=(t % 3) < .12))
    person(cr, 830, 1190, 400, shirt=C("4A4E69"), pants=INK, pose=dict(mouth="o", look=-1, hairstyle="bun", la=20, la2=10))
    bubble(cr, 380, 620, 340, 120, "MY NUMBER: 90", 50, back((lt - .2) / .25), WHITE, INK, tail=-1)
    anchor(cr, 620, 860, 150 * back((lt - .6) / .3) if lt > .6 else 0.01, NAVY)
    pill(cr, 540, 290, "SAY YOUR NUMBER FIRST", 66, INK, WHITE, back((lt - .05) / .25), -.03)

BEATS = [
    dict(say="Can a random spin of a wheel change your answer? In this experiment, it did.", cap="Can a *random wheel* change your *answer*?", scene=a_hook),
    dict(say="Psychologists Tversky and Kahneman spun a wheel of fortune that only stopped at ten or sixty five.", cap="*Tversky & Kahneman* spun a wheel that only stopped at *10* or *65*.", scene=a_rig),
    dict(say="Then they asked: what percentage of United Nations countries are African?", cap="Then: what *% of UN countries* are *African*?", scene=a_question),
    dict(say="People who saw ten guessed twenty five percent. People who saw sixty five guessed forty five.", cap="Saw *10*: guessed *25%*. Saw *65*: guessed *45%*.", scene=a_result),
    dict(say="A meaningless number pulled their guesses. Even paying for accuracy didn't fix it.", cap="A *meaningless number* pulled their guess. Paying for accuracy *didn't fix it*.", scene=a_drag),
    dict(say="So in a negotiation, say your number first. Send this to a friend before their salary talk.", cap="In a negotiation, say *your number first*. Send this before a *salary talk*.", scene=a_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("41_anchor_wheel", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
