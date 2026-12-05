"""Film 39: 66 days, not 21. Lally, van Jaarsveld, Potts & Wardle (2010), 'How are habits formed', European Journal of
Social Psychology 40(6):998-1009 (UCL). 96 volunteers picked one daily eating/drinking/exercise behaviour (e.g. fruit with
lunch, a bottle of water, a 15-minute run) and logged it for 12 weeks; 82 gave usable data. Median time to reach 95% of
peak automaticity: 66 days (model fit in 39 people), range 18-254 days. Missing one opportunity did not materially affect
the process. The '21 days' figure traces to plastic surgeon Maxwell Maltz's 1960 book Psycho-Cybernetics ('a minimum of
about 21 days' to get used to a changed face)."""
import sys, math
from kit2 import *
from scenes import walk_pose
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_fresh import calendar
from film_bundle import book
from film_peak import sheet

BLUE = C("3A86FF"); MINT = C("06D6A0"); COATW = C("F8F9FA")

def stamp(cr, x, y, txt, k, col=RED, rot=-.2):
    if k <= 0: return
    push(cr, x, y, 1 + 1.5 * (1 - k), rot); cr.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(110)
    w = cr.text_extents(txt).x_advance + 70
    rr_path(cr, -w / 2, -85, w, 170, 24); cr.set_line_width(14); src(cr, col, min(1, k)); cr.stroke()
    text(cr, txt, 0, 40, 110, col, min(1, k), anchor="c"); cr.restore()

def apple(cr, x, y, r):
    circle(cr, x - r * .35, y, r * .8, RED); circle(cr, x + r * .35, y, r * .8, RED)
    line(cr, x, y - r * .7, x + r * .15, y - r * 1.1, r * .14, DBROWN); ell(cr, x + r * .35, y - r * .95, r * .3, r * .15, GREEN, rot=-.4)

def bottle(cr, x, y, h):
    u = h / 100; rrect(cr, x - 18 * u, y - 80 * u, 36 * u, 80 * u, 10 * u, C("90E0EF"), .9); rrect(cr, x - 9 * u, y - 96 * u, 18 * u, 18 * u, 4 * u, BLUE)
    rrect(cr, x - 18 * u, y - 50 * u, 36 * u, 20 * u, 0, WHITE, .6)

def mirror(cr, x, y, w, h):
    rrect(cr, x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, 30, GOLD); rrect(cr, x - w / 2, y - h / 2, w, h, 22, C("CAF0F8"))
    line(cr, x - w * .3, y - h * .3, x - w * .1, y - h * .42, 8, WHITE, .7)

def surgeon(cr, x, y, s, t, **kw):
    pose = dict(mouth="smile", blink=(t % 3.3) < .12); pose.update(kw)
    o = person(cr, x, y, s, shirt=COATW, pants=C("4A4E69"), hair=C("8D99AE"), pose=pose)
    hx, hy = o["head"]; u = o["u"]; ring(cr, hx + 10 * u, hy + 30 * u, 6 * u, 2 * u, INK, a0=0, a1=math.pi)  # stethoscope hint
    return o

def bandage(cr, o, k=1.0):
    hx, hy = o["head"]; u = o["u"]
    for dy in (-6, 3):
        rrect(cr, hx - 14 * u, hy + dy * u, 28 * u, 5 * u, 2 * u, WHITE, .95 * k)

def curve(cr, x0, y0, w, h, prog, days=84, half=22.0, miss=None):
    """automaticity: rises and plateaus; x-axis in days"""
    line(cr, x0, y0, x0 + w, y0, 6, INK, .5); line(cr, x0, y0, x0, y0 - h, 6, INK, .5)
    pts = []
    for i in range(0, int(days * prog) + 1):
        v = 1 - math.exp(-i / half)
        if miss and i >= miss: v -= .06 * math.exp(-(i - miss) / 2.0)
        pts.append((x0 + i / days * w, y0 - v * h))
    if len(pts) > 1: polyline(cr, pts, 12, BLUE)
    return pts

# ---------- scenes ----------
def h_hook(cr, lt, d, t):
    bg(cr, C("FF006E"), C("8338EC")); rays(cr, 540, 640, t, WHITE, .1)
    sh = math.sin(t * 40) * 6 * max(0, 1 - lt / .6)
    calendar(cr, 540 + sh, 760, 520, "HABIT IN", "21", RED, 1, -.04)
    text(cr, "DAYS", 540 + sh, 1010, 54, INK, anchor="c")
    stamp(cr, 560, 800, "MYTH", ease(lt / .5))
    pill(cr, 540, 290, "21 DAYS? MADE UP.", 70, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)

def h_maltz(cr, lt, d, t):
    bg(cr, C("E0FBFC"), C("98C1D9"))
    pill(cr, 540, 250, "1960 · A SURGEON'S BOOK", 54, INK, WHITE, back((lt - .05) / .25), -.03)
    book(cr, 200, 540, 170, C("7B2CBF"), "1960", -.08, back((lt - .2) / .3))
    mirror(cr, 760, 760, 260, 380)
    o = person(cr, 640, 1180, 380, shirt=C("2A9D8F"), pants=INK, pose=dict(mouth="o", look=1, face=1))
    bandage(cr, o, 1 - ease((lt - d * .5) / .6))
    # reflection face in the mirror
    from film_voice import face
    face(cr, 770, 740, 70, t, "smile" if lt > d * .55 else "shock", look=-.5)
    surgeon(cr, 280, 1180, 400, t, ra=150, ra2=-20, look=1)

def h_study(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("E09F3E"))
    pill(cr, 540, 250, "UCL STUDY · 96 PEOPLE", 56, INK, WHITE, back((lt - .05) / .25), -.03)
    pill(cr, 540, 370, "ONE DAILY HABIT · 12 WEEKS", 42, WHITE, INK, back((lt - .3) / .25), .03)
    # three people, three habits
    o = person(cr, 220, 1160, 340, shirt=PINK, pants=INK, pose=dict(mouth="smile", ra=150, ra2=-70))
    apple(cr, o["rh"][0] + 10, o["rh"][1] - 20, 34)
    o = person(cr, 540, 1160, 340, shirt=BLUE, pants=INK, pose=dict(mouth="smile", ra=160, ra2=-40, hairstyle="bun"))
    bottle(cr, o["rh"][0], o["rh"][1] + 10, 110)
    person(cr, 860, 1160, 340, shirt=MINT, pants=INK, pose=dict(walk_pose(t * 1.6, 12), mouth="o"))
    for i in range(3):
        k = back((lt - .6 - i * .25) / .25); check(cr, 220 + i * 320, 640, 70, GREEN, k)

def h_curve(cr, lt, d, t):
    bg(cr, C("F8F9FA"), C("DEE2E6"))
    x0, y0, w, h = 120, 1060, 840, 480
    text(cr, "FEELS AUTOMATIC", x0, y0 - h - 30, 34, MUTED)
    text(cr, "DAYS →", x0 + w - 150, y0 + 60, 34, MUTED)
    p = ease(lt / (d * .6)); pts = curve(cr, x0, y0, w, h, p, days=90)
    if pts: circle(cr, *pts[-1], 16, BLUE)
    k = back((lt - d * .45) / .3)
    if k > 0:
        x66 = x0 + 66 / 90 * w; line(cr, x66, y0, x66, y0 - h * .95, 6, RED, .8, dash=[16, 12])
        pill(cr, x66 - 60, 470, "66 DAYS", 76, RED, WHITE, k, -.03)
    k2 = back((lt - d * .7) / .3)
    if k2 > 0:
        pill(cr, 300, 300, "FASTEST: 18", 38, INK, WHITE, k2, .02)
        pill(cr, 760, 300, "SLOWEST: 254", 38, INK, WHITE, k2, -.02)

def h_miss(cr, lt, d, t):
    bg(cr, C("06D6A0"), C("118AB2")); rays(cr, 540, 700, t, WHITE, .08)
    pill(cr, 540, 270, "MISSED A DAY?", 70, YEL, INK, back((lt - .05) / .25), -.03)
    for i in range(14):
        x = 150 + (i % 7) * 130; y = 520 + (i // 7) * 150
        rrect(cr, x - 54, y - 54, 108, 108, 18, WHITE)
        k = back((lt - .15 - i * .06) / .2)
        if i == 9: cross(cr, x, y, 70, RED, k)
        else: check(cr, x, y, 70, GREEN, k)
    o = person(cr, 540, 1190, 300, shirt=PINK, pants=INK, pose=dict(mouth="smile", ra=130, ra2=-20, la=130, la2=-20))
    k = back((lt - d * .55) / .3)
    if k > 0: pill(cr, 540, 770, "STILL ON TRACK", 56, INK, WHITE, k, .03)

def h_end(cr, lt, d, t):
    bg(cr, C("FFBE0B"), C("FB5607")); rays(cr, 540, 700, t * .6, WHITE, .14)
    calendar(cr, 300, 700, 300, "DAY", "22", BLUE, back((lt - .05) / .3), -.08)
    person(cr, 720, 1180, 400, shirt=MINT, pants=INK, pose=dict(walk_pose(t * 1.4, 12), mouth="smile"))
    bubble(cr, 760, 640, 330, 96, "NOT DONE YET", 40, back((lt - .4) / .25), WHITE, INK, tail=1)
    pill(cr, 540, 290, "GIVE IT 2 MONTHS", 80, INK, WHITE, back((lt - .1) / .25), -.03)

BEATS = [
    dict(say="Twenty one days to build a habit? That number is made up.", cap="*21 days* to build a habit? That number is *made up*.", scene=h_hook),
    dict(say="It traces back to a 1960 book by a plastic surgeon, about patients getting used to their new faces.", cap="It traces to a *1960 book* by a *plastic surgeon*, about patients getting used to new faces.", scene=h_maltz),
    dict(say="A real study at U C L followed ninety six people, each building one daily habit for twelve weeks.", cap="A *UCL study* followed *96 people* building one daily habit for 12 weeks.", scene=h_study),
    dict(say="Typically, it took sixty six days to feel automatic. One took eighteen. Another was on track for two hundred fifty four.", cap="Typical: *66 days* to feel automatic. One took *18*. Another, about *254*.", scene=h_curve),
    dict(say="And missing a single day didn't break it.", cap="And missing *one day* didn't break it.", scene=h_miss),
    dict(say="So give it two months, not three weeks. Send this to a friend on day twenty two.", cap="Give it *two months*, not three weeks. Send this to a friend on *day 22*.", scene=h_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("39_66_days", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
