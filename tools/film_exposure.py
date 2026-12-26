"""Film 47: the mere exposure effect in a real classroom. Moreland & Beach (1992), 'Exposure effects in the classroom:
The development of affinity among students', Journal of Experimental Social Psychology 28:255-276. Four women, similar
in appearance, posed as students in a large lecture course (100+ students) and attended 0, 5, 10 or 15 sessions over
a semester, never interacting with anyone. At term's end students saw slides of the women: recognition was low for all
of them and did not depend on attendance, but liking (and other positive ratings) rose with the number of visits.
Sources: Reis et al. 2011 JPSP (summary), Stangor, Principles of Social Psychology (open textbook)."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_habit66 import stamp
from film_peak import sheet

BLUE = C("3A86FF"); MINT = C("06D6A0"); PURP = C("8338EC"); TEAL = C("2A9D8F")
WALL1 = C("FFF1D6"); WALL2 = C("F4D6A6"); BOARD = C("2F5D50"); DESK = C("A0704A")
WOMEN = [C("E63946"), C("F4A261"), C("2A9D8F"), C("8338EC")]
HAIRS = [C("2A2633"), C("6F4518"), C("A0522D"), C("1B1B1B")]
CROWD = [BLUE, MINT, ORANGE, PURP, C("FF006E"), C("06AED5"), C("8AC926")]

def woman(cr, x, y, s, t, i=0, mood="smile", **kw):
    pose = dict(sit=True, mouth=mood, hairstyle="long", la=60, la2=-60, ra=60, ra2=-60, blink=((t + i * .8) % 3.4) < .12); pose.update(kw)
    return person(cr, x, y, s, shirt=WOMEN[i % 4], pants=INK, hair=HAIRS[i % 4], pose=pose)

def kid(cr, x, y, s, t, i, mood="flat", **kw):
    pose = dict(sit=True, mouth=mood, la=60, la2=-60, ra=60, ra2=-60, look=kw.pop("look", 0), blink=((t + i * .53) % 3.1) < .12,
                hairstyle=["short", "bun", "short", "long"][i % 4]); pose.update(kw)
    return person(cr, x, y, s, shirt=CROWD[i % len(CROWD)], pants=INK, hair=[HAIR, C("6F4518"), C("1B1B1B"), C("A0522D")][i % 4], pose=pose)

def hall(cr, t):
    """lecture hall from the front: board, then three tiers of seated students"""
    bg(cr, WALL1, WALL2)
    rrect(cr, 120, 230, 840, 260, 18, C("6E4A2F")); rrect(cr, 140, 250, 800, 220, 12, BOARD)
    for j, w in enumerate([520, 380, 460]): line(cr, 200, 300 + j * 55, 200 + w, 300 + j * 55, 8, WHITE, .5)
    rrect(cr, -20, 1120, W + 40, 900, 0, C("7A5C45"))

def tier(cr, y, n, t, s, seed=0, skip=()):
    for k in range(n):
        if k in skip: continue
        x = 90 + k * (900 / (n - 1)); kid(cr, x, y, s, t, k + seed, "flat" if (k + seed) % 3 else "smile", look=math.sin(t * .7 + k) * .6)
    rrect(cr, 20, y - s * .42, W - 40, 28, 8, DESK)

def photo(cr, x, y, w, i, t, k=1.0, rot=0.0, q=0.0, n=None):
    """polaroid of one of the four women; q = question-mark overlay, n = visits label"""
    if k <= 0: return
    push(cr, x, y, k, rot); h = w * 1.22
    rrect(cr, -w / 2 + 8, -h / 2 + 12, w, h, 14, INK, .25); rrect(cr, -w / 2, -h / 2, w, h, 14, WHITE)
    rrect(cr, -w / 2 + 16, -h / 2 + 16, w - 32, w - 32, 8, C("CDE7F0"))
    cr.save(); rr_path(cr, -w / 2 + 16, -h / 2 + 16, w - 32, w - 32, 8); cr.clip()
    person(cr, 0, -h / 2 + 16 + (w - 32) * 1.55, w * 1.3, shirt=WOMEN[i], pants=INK, hair=HAIRS[i],
           pose=dict(hairstyle="long", mouth="smile", blink=((t + i) % 3.3) < .12))
    cr.restore()
    if n is not None: text(cr, n, 0, h / 2 - 22, w * .2, INK, anchor="c")
    if q > 0:
        circle(cr, w * .3, -h * .3, w * .2 * q, YEL); text(cr, "?", w * .3, -h * .3 + w * .09, w * .27 * q, INK, anchor="c")
    cr.restore()

# ---------- scenes ----------
def m_hook(cr, lt, d, t):
    hall(cr, t)
    tier(cr, 760, 6, t, 260, 0)
    tier(cr, 1110, 5, t, 320, 3, skip=(2,))
    # the silent woman, front row centre, in a spotlight with hearts floating up
    glow(cr, 540, 960, 260, C("FFF3B0"), .55)
    sh = math.sin(t * 40) * 6 * max(0, 1 - lt / .7)
    o = woman(cr, 540 + sh, 1110, 340, t, 0, "flat")
    rrect(cr, 20, 1110 - 340 * .42, W - 40, 28, 8, DESK)
    hx, hy = o["head"]
    ring(cr, hx, hy + 60, 150, 10, YEL, .9)
    poly(cr, [(hx, hy - 100), (hx - 26, hy - 140), (hx + 26, hy - 140)], YEL)
    for i in range(5):
        ph = (t * .7 + i / 5) % 1
        heart(cr, 200 + i * 170 + 30 * math.sin(t * 2 + i), 1000 - ph * 620, .6 + .1 * math.sin(t * 5 + i), PINK, 1 - ph)
    pill(cr, 540, 300, "LIKED MORE. WHY?!", 66, PINK, WHITE, 1 + .05 * math.sin(t * 9), -.04)
    pill(cr, 540, 1190, "0 WORDS SPOKEN", 52, YEL, INK, 1 + .04 * math.sin(t * 8 + 1), .03)

def m_setup(cr, lt, d, t):
    hall(cr, t)
    pill(cr, 540, 300, "MORELAND & BEACH, 1992", 54, INK, WHITE, back((lt - .05) / .25), -.03)
    tier(cr, 760, 6, t, 260, 2)
    # four women walk in from the right, one after another
    for i in range(4):
        k = ease((lt - .2 - i * .25) / .6)
        if k <= 0: continue
        x = 1250 - k * (1250 - (180 + i * 240)); walking = k < 1
        person(cr, x, 1130, 330, shirt=WOMEN[i], pants=INK, hair=HAIRS[i],
               pose=dict(hairstyle="long", mouth="smile", swing=math.sin(t * 10 + i) if walking else 0, look=-1 if walking else 0, blink=((t + i) % 3.2) < .12))
    pill(cr, 540, 420, "100+ STUDENTS", 48, YEL, INK, back((lt - .4) / .25), .06)
    pill(cr, 540, 1180, "4 WOMEN. NO TALKING.", 50, WHITE, INK, back((lt - d * .5) / .25), -.02)

def m_visits(cr, lt, d, t):
    bg(cr, C("06D6A0"), C("118AB2"))
    pill(cr, 540, 260, "CLASSES ATTENDED", 62, WHITE, INK, back((lt - .05) / .25), -.03)
    for i, n in enumerate([0, 5, 10, 15]):
        x = 150 + i * 260; k = back((lt - .15 - i * .18) / .3)
        photo(cr, x, 620, 210, i, t, k, (i - 1.5) * .04)
        kk = (lt - .4 - i * .18) / .6
        if kk > 0:
            text(cr, str(n), x, 930, 130, WHITE, min(1, kk * 2), anchor="c")
            rrect(cr, x - 110, 990, 220, 110, 16, WHITE, .9 * min(1, kk * 2))
            if n == 0: text(cr, "NEVER", x, 1062, 46, RED, anchor="c")
            else:
                for j in range(int(n * min(1, kk))):
                    g, r = divmod(j, 5); gx = x - 92 + g * 62
                    if r < 4: line(cr, gx + r * 12, 1018, gx + r * 12, 1074, 6, INK)
                    else: line(cr, gx - 8, 1068, gx + 46, 1024, 6, RED)

def m_recog(cr, lt, d, t):
    bg(cr, C("ADB5BD"), C("495057"))
    pill(cr, 540, 260, "END OF TERM: WHO'S THIS?", 54, YEL, INK, back((lt - .05) / .25), -.03)
    for i in range(4):
        x = 160 + i * 253; k = back((lt - .1 - i * .12) / .3)
        photo(cr, x, 560, 200, i, t, k, (i - 1.5) * .05, q=back((lt - .7 - i * .1) / .3))
    o = kid(cr, 540, 1150, 420, t, 4, "o", sit=False, la=150, la2=-150, ra=12, ra2=8, look=math.sin(t * 3))
    hx, hy = o["head"]
    for i in range(3):
        ph = (t * 1.3 + i / 3) % 1; text(cr, "?", hx + 70 + i * 50, hy - 40 - ph * 120, 70, WHITE, 1 - ph, anchor="c")
    pill(cr, 540, 1180, "BARELY RECOGNISED", 52, RED, WHITE, back((lt - d * .45) / .25), .03)

def m_liking(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("F7A072"))
    pill(cr, 540, 260, "HOW MUCH THEY LIKED HER", 52, INK, WHITE, back((lt - .05) / .25), -.03)
    base = 1060
    for i, v in enumerate([.28, .45, .62, .85]):
        x = 150 + i * 260; k = ease((lt - .2 - i * .2) / .5); h = 560 * v * max(0, k)
        rrect(cr, x - 80, base - h, 160, h + 10, 22, WOMEN[i])
        if k > 0:
            photo(cr, x, base - h - 90, 130, i, t, min(1, k * 1.5))
            for j in range(i + 1):
                heart(cr, x - 40 * i / 2 + j * 40 - 10 * (i == 0), base - h - 210 - 20 * math.sin(t * 4 + j), .22 * min(1, k), PINK)
        text(cr, ["0", "5", "10", "15"][i], x, base + 80, 64, INK, anchor="c")
    text(cr, "VISITS", 540, base + 150, 40, INK, .7, anchor="c")

def m_end(cr, lt, d, t):
    bg(cr, C("FF006E"), C("8338EC")); rays(cr, 540, 700, t * .6, WHITE, .12)
    pill(cr, 540, 260, "MERE EXPOSURE EFFECT", 66, YEL, INK, back((lt - .05) / .25), -.03)
    k = back((lt - .15) / .3)
    if k > 0:
        push(cr, 540, 700, k)
        photo(cr, -170, 0, 260, 2, t, 1, -.08); photo(cr, 170, 0, 260, 3, t, 1, .08)
        heart(cr, 0, -40, .9 + .08 * math.sin(t * 6), PINK)
        cr.restore()
    pill(cr, 540, 1080, "FAMILIAR = FRIENDLY", 58, WHITE, INK, back((lt - d * .3) / .25), .03)

BEATS = [
    dict(say="She never said a word in class. Yet the students liked her more, and had no idea why.", cap="She never spoke in class. They *liked her more*.", scene=m_hook),
    dict(say="In a 1992 study, four women quietly sat in on a big college lecture.", cap="1992: *four women* quietly join a lecture.", scene=m_setup),
    dict(say="One never came. The others came five, ten, or fifteen times.", cap="*0, 5, 10* or *15* classes.", scene=m_visits),
    dict(say="At the end of term, students saw their photos, and barely recognised any of them.", cap="Students *barely recognised* them.", scene=m_recog),
    dict(say="But the more often a woman had shown up, the more they liked her.", cap="More visits, *more liking*.", scene=m_liking),
    dict(say="That's the mere exposure effect: familiar feels friendly. Send this to the friend who always shows up.", cap="Familiar feels *friendly*. Send this to the friend who always *shows up*.", scene=m_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("47_mere_exposure", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
