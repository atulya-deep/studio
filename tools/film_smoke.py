"""Film 38: the smoke-filled room (Latane & Darley 1968, 'Group inhibition of bystander intervention in emergencies',
J. Personality & Social Psychology 10(3):215-221). Columbia students filling out a questionnaire; smoke puffed in through
a wall vent. Alone: 75% reported it. With two passive confederates who ignored it: 10% (1 of 10).
Three naive participants: at least one person reported in 38% of groups."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_peak import sheet

SMOKE = C("8E93A3"); WALL1 = C("FFF1D6"); WALL2 = C("F2C98B"); FLOOR = C("7A5C45")
SHIRTS = [C("3A86FF"), C("2A9D8F"), C("E76F51")]

def vent(cr, x, y, w=140):
    rrect(cr, x - w / 2 - 8, y - w * .35 - 8, w + 16, w * .7 + 16, 12, C("6C757D"))
    rrect(cr, x - w / 2, y - w * .35, w, w * .7, 8, C("343A40"))
    for i in range(5): line(cr, x - w / 2 + 10, y - w * .28 + i * w * .14, x + w / 2 - 10, y - w * .28 + i * w * .14, 6, C("ADB5BD"))

def smoke(cr, vx, vy, t, dens, top=260, a=.55, n=26):
    """puffs pour from the vent and spread across the upper room; dens 0..1 grows the cloud downward"""
    for i in range(n):
        ph = (t * .22 + i / n) % 1
        x = vx + math.sin(i * 2.3) * 420 * ph + math.sin(t * .7 + i) * 30 * ph
        y = vy - 40 * ph + math.cos(i * 1.7) * 160 * ph * dens
        circle(cr, x, y, 40 + 130 * ph, SMOKE, a * (1 - ph * .5) * min(1, .4 + dens))
    if dens > 0:
        g = cairo.LinearGradient(0, top, 0, top + 1100 * dens); g.add_color_stop_rgba(0, *SMOKE, .85 * dens); g.add_color_stop_rgba(1, *SMOKE, 0)
        cr.rectangle(0, top, W, 1100 * dens); cr.set_source(g); cr.fill()

def lab(cr):
    bg(cr, WALL1, WALL2)
    rrect(cr, 800, 520, 220, 630, 10, C("8D6E63")); circle(cr, 830, 840, 12, GOLD)  # door
    rrect(cr, 840, 440, 140, 56, 10, C("2B9348")); text(cr, "EXIT", 910, 482, 38, WHITE, anchor="c")
    rrect(cr, -20, 1150, W + 40, 800, 0, FLOOR)

def student(cr, x, y, s, t, shirt, mood="flat", look=0, i=0, **kw):
    pose = dict(sit=True, mouth=mood, look=look, la=60, la2=-60, ra=60, ra2=-60, blink=((t + i * .7) % 3.1) < .12); pose.update(kw)
    return person(cr, x, y, s, shirt=shirt, pants=INK, hair=[HAIR, C("6F4518"), C("1B1B1B")][i % 3], pose=pose)

def table(cr, x, y, w):
    rrect(cr, x - w / 2, y, w, 22, 8, BROWN); rrect(cr, x - w / 2 + 20, y + 22, 18, 120, 4, DBROWN); rrect(cr, x + w / 2 - 38, y + 22, 18, 120, 4, DBROWN)

def form(cr, x, y, k=1.0, rot=0.0):
    if k <= 0: return
    push(cr, x, y, k, rot); rrect(cr, -50, -64, 100, 128, 8, WHITE)
    for j in range(5): line(cr, -32, -40 + j * 20, 32 - (j == 4) * 24, -40 + j * 20, 5, MUTED)
    cr.restore()

def bignum(cr, x, y, n, lbl, col, k):
    if k <= 0: return
    push(cr, x, y, k, -.03); rrect(cr, -250, -150, 500, 300, 40, INK, .92)
    text(cr, n, 0, 40, 150, col, anchor="c"); text(cr, lbl, 0, 110, 34, WHITE, anchor="c"); cr.restore()

# ---------- scenes ----------
def s_hook(cr, lt, d, t):
    lab(cr); vent(cr, 200, 470)
    smoke(cr, 200, 470, t + 3, .45 + .25 * min(1, lt / d))
    sh = math.sin(t * 44) * 6 * max(0, 1 - lt / .7)
    table(cr, 480, 1000, 360)
    student(cr, 420 + sh, 1150, 380, t, SHIRTS[0], "o", look=-1, ra=130, ra2=-20)
    form(cr, 560, 960, 1, .1)
    pill(cr, 540, 270, "WOULD YOU REPORT IT?", 64, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)

def s_setup(cr, lt, d, t):
    lab(cr); vent(cr, 200, 470)
    smoke(cr, 200, 470, t, .25 * ease((lt - .6) / 1.2))
    pill(cr, 540, 250, "1968 · COLUMBIA UNIVERSITY", 52, INK, WHITE, back((lt - .05) / .25), -.03)
    table(cr, 480, 1000, 360)
    p = (t * 2) % 1
    student(cr, 420, 1150, 380, t, SHIRTS[0], "smile", look=.6, ra=80 + 10 * math.sin(t * 9), ra2=-70)
    form(cr, 560, 960, 1, .1)
    k = back((lt - .3) / .25)
    if k > 0: bubble(cr, 360, 560, 300, 90, "JUST A SURVEY", 38, k, WHITE, INK, tail=-1)

def s_alone(cr, lt, d, t):
    lab(cr); vent(cr, 200, 470)
    smoke(cr, 200, 470, t + 5, .5)
    p = ease((lt - .3) / (d * .7))
    if p <= 0:
        student(cr, 420, 1150, 380, t, SHIRTS[0], "o", look=-1)
    else:
        from scenes import walk_pose
        person(cr, 420 + p * 400, 1150, 400, shirt=SHIRTS[0], pants=INK, pose=dict(walk_pose(t, 9), mouth="o", la=40, ra=150, ra2=-10))
    bignum(cr, 380, 560, "75%", "ALONE: REPORTED IT", C("06D6A0"), back((lt - .2) / .3))

def s_group(cr, lt, d, t):
    lab(cr); vent(cr, 200, 470)
    smoke(cr, 200, 470, t + 9, .55 + .35 * min(1, lt / d))
    table(cr, 540, 1000, 700)
    student(cr, 300, 1150, 340, t, C("6C757D"), "smile", look=1, i=1, ra=80, ra2=-70)
    student(cr, 780, 1150, 340, t, C("6C757D"), "smile", look=-1, i=2, ra=80, ra2=-70)
    student(cr, 540, 1150, 380, t, SHIRTS[0], "o", look=math.sin(t * 3), ra=120 + 10 * math.sin(t * 8), ra2=-40)
    for x in (300, 780):
        k = back((lt - .1) / .25)
        if k > 0: bubble(cr, x, 760, 190, 76, "*shrug*", 34, k, WHITE, INK)
    bignum(cr, 540, 500, "10%", "WITH 2 CALM STRANGERS", RED, back((lt - d * .4) / .3))

def s_why(cr, lt, d, t):
    bg(cr, C("3A0CA3"), C("7209B7")); rays(cr, 540, 700, t, WHITE, .08)
    from film_voice import face
    xs = [230, 540, 850]
    for i, x in enumerate(xs):
        lk = math.sin(t * 2.5 + i * 2.1)
        face(cr, x, 820, 120, t + i, "smile" if i != 1 else "shock", skin=[SKIN, SKIN2, SKIN][i], look=lk)
    for i, x in enumerate(xs):
        k = back((lt - .2 - i * .25) / .25)
        if k > 0: bubble(cr, x, 590, 160, 110, "?", 80, k, YEL, INK, tail=1)
    pill(cr, 540, 300, "EVERYONE WAITS FOR A CLUE", 50, WHITE, INK, back((lt - .05) / .25), -.03)
    k = back((lt - d * .5) / .3)
    if k > 0: pill(cr, 540, 1080, "CALM = SAFE?", 64, RED, WHITE, k, .03)

def s_end(cr, lt, d, t):
    bg(cr, C("FFBE0B"), C("FB5607")); rays(cr, 540, 700, t * .6, WHITE, .14)
    smoke(cr, 140, 420, t, .2, top=200, a=.35)
    k = ease((lt - .3) / .4)
    person(cr, 270, 1180, 330, shirt=C("6C757D"), pants=INK, pose=dict(mouth="smile" if k > .5 else "flat", look=1))
    person(cr, 810, 1180, 330, shirt=C("6C757D"), pants=INK, pose=dict(mouth="smile" if k > .5 else "flat", look=-1))
    person(cr, 540, 1180, 400, shirt=SHIRTS[0], pants=INK, pose=dict(mouth="o", ra=170 * k + 12 * (1 - k), ra2=0, la=20))
    pill(cr, 540, 300, "BE THE FIRST", 86, INK, WHITE, back((lt - .1) / .25), -.03)
    pill(cr, 540, 440, "TO SAY IT", 64, WHITE, INK, back((lt - .35) / .25), .03)

BEATS = [
    dict(say="Smoke starts filling the room. Would you report it?", cap="*Smoke* fills the room. Would *you* report it?", scene=s_hook),
    dict(say="1968. Students fill out a survey, while smoke pours in through a wall vent.", cap="*1968.* Students fill out a survey. Then *smoke* pours from a vent.", scene=s_setup),
    dict(say="Alone, three in four got up and reported it.", cap="Alone, *3 in 4* got up and reported it.", scene=s_alone),
    dict(say="But sitting with two strangers told to ignore it, only one in ten did.", cap="Next to two strangers told to ignore it? Only *1 in 10*.", scene=s_group),
    dict(say="We read danger off other people's faces. If they look calm, we stay seated.", cap="We read danger off *other faces*. If they look calm, we *stay seated*.", scene=s_why),
    dict(say="So if something feels wrong, be the first to say it. Send this to the friend who always speaks up.", cap="Feels wrong? *Be the first* to say it. Send this to the friend who *speaks up*.", scene=s_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("38_smoke_room", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
