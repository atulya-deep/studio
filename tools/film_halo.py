"""Film 44: the halo effect. Nisbett & Wilson (1977), 'The halo effect: Evidence for unconscious alteration of
judgments', JPSP 35(4):250-256. 118 University of Michigan students watched one of two videotaped interviews with the
same instructor, a native French-speaking Belgian with a fairly pronounced accent: in one he was warm and friendly, in
the other cold and distrustful. Warm-condition subjects mostly rated his appearance and mannerisms as appealing;
cold-condition subjects mostly rated them as irritating, and an overwhelming majority rated his accent irritating
(about half of the warm group found the accent appealing). Subjects denied that liking affected their ratings, and
cold-condition subjects said the reverse: that his appearance, mannerisms and accent lowered their liking."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_habit66 import stamp
from film_peak import sheet

BLUE = C("3A86FF"); MINT = C("06D6A0"); PURP = C("8338EC"); SUIT = C("3D405B"); TIE = C("E63946")
HAIRB = C("5C4033")

def tface(cr, x, y, r, t, warm=True, talk=0.0):
    """the Belgian lecturer, close-up: specs, side-parted hair, moustache. warm = smile/soft brows, else stern"""
    u = r / 100
    rrect(cr, x - 150 * u, y + 80 * u, 300 * u, 220 * u, 80 * u, SUIT)           # shoulders
    poly(cr, [(x - 40 * u, y + 82 * u), (x + 40 * u, y + 82 * u), (x, y + 150 * u)], WHITE)
    poly(cr, [(x - 12 * u, y + 95 * u), (x + 12 * u, y + 95 * u), (x + 16 * u, y + 190 * u), (x, y + 210 * u), (x - 16 * u, y + 190 * u)], TIE)
    circle(cr, x - 98 * u, y + 5 * u, 20 * u, SKIN); circle(cr, x + 98 * u, y + 5 * u, 20 * u, SKIN)
    circle(cr, x, y, r, SKIN)
    cr.new_path(); cr.arc(x, y - 12 * u, 104 * u, math.pi * 1.02, math.pi * 1.98); cr.close_path(); src(cr, HAIRB); cr.fill()
    poly(cr, [(x - 30 * u, y - 112 * u), (x + 100 * u, y - 60 * u), (x + 20 * u, y - 70 * u)], HAIRB)
    ex, ey = 38 * u, -8 * u; blink = (t % 2.9) < .12
    for sx in (-1, 1):
        if blink: line(cr, x + sx * ex - 14 * u, y + ey, x + sx * ex + 14 * u, y + ey, 8 * u, INK)
        else: circle(cr, x + sx * ex, y + ey, 13 * u, INK); circle(cr, x + sx * ex + 4 * u, y + ey - 4 * u, 4 * u, WHITE)
        ring(cr, x + sx * ex, y + ey, 28 * u, 6 * u, INK)
        if warm: line(cr, x + sx * (ex - 20 * u), y + ey - 44 * u, x + sx * (ex + 20 * u), y + ey - 48 * u, 8 * u, HAIRB)
        else: line(cr, x + sx * (ex - 22 * u), y + ey - 34 * u, x + sx * (ex + 20 * u), y + ey - 52 * u, 9 * u, HAIRB)
    line(cr, x - 10 * u, y + ey, x + 10 * u, y + ey, 6 * u, INK)
    poly(cr, [(x - 40 * u, y + 32 * u), (x + 40 * u, y + 32 * u), (x + 30 * u, y + 44 * u), (x - 30 * u, y + 44 * u)], HAIRB)  # moustache
    if talk > .5 and math.sin(t * 22) > 0: ell(cr, x, y + 60 * u, 18 * u, 12 * u, C("5A1F2B"))
    elif warm:
        cr.new_path(); cr.arc(x, y + 40 * u, 36 * u, .3, math.pi - .3); cr.set_line_width(9 * u); cr.set_line_cap(cairo.LINE_CAP_ROUND); src(cr, INK); cr.stroke()
        for sx in (-1, 1): ell(cr, x + sx * 64 * u, y + 34 * u, 18 * u, 11 * u, PINK, .45)
    else:
        cr.new_path(); cr.arc(x, y + 90 * u, 34 * u, math.pi + .6, 2 * math.pi - .6); cr.set_line_width(9 * u); cr.set_line_cap(cairo.LINE_CAP_ROUND); src(cr, INK); cr.stroke()

def tv(cr, x, y, w, h, warm, t, k=1.0, talk=1.0):
    """old CRT set showing the lecturer"""
    if k <= 0: return
    push(cr, x, y, k)
    rrect(cr, -w / 2 + 10, -h / 2 + 14, w, h, 30, INK, .25)
    rrect(cr, -w / 2, -h / 2, w, h, 30, C("6E4A2F")); rrect(cr, -w / 2 + 24, -h / 2 + 24, w - 48, h - 48, 22, C("FFF1D6") if warm else C("C9D6EA"))
    cr.save(); rr_path(cr, -w / 2 + 24, -h / 2 + 24, w - 48, h - 48, 22); cr.clip()
    tface(cr, 0, 10, (h - 48) * .3, t, warm, talk)
    for i in range(0, int(h), 8): line(cr, -w / 2, -h / 2 + i, w / 2, -h / 2 + i, 2, INK, .05)
    cr.restore()
    for sx in (-1, 1): line(cr, sx * 40, -h / 2, sx * 110, -h / 2 - 90, 6, INK)
    rrect(cr, -w / 2 + 40, h / 2, 40, 30, 6, INK); rrect(cr, w / 2 - 80, h / 2, 40, 30, 6, INK)
    cr.restore()

def zap(cr, x, y, s, a=1.0):
    poly(cr, [(x, y - s), (x - s * .45, y + s * .1), (x - s * .05, y + s * .1), (x - s * .2, y + s), (x + s * .45, y - s * .15), (x + s * .05, y - s * .15)], YEL, a)

def viewer(cr, x, y, s, t, shirt, mood="smile", i=0, **kw):
    pose = dict(mouth=mood, blink=((t + i * .7) % 3.3) < .12, sit=True); pose.update(kw)
    return person(cr, x, y, s, shirt=shirt, pants=INK, pose=pose)

def meter(cr, x, y, w, v, lbl, k):
    """horizontal appealing <-> irritating slider; v from -1 (irritating) to +1 (appealing)"""
    if k <= 0: return
    a = min(1, k * 2)
    text(cr, lbl, x, y - 60, 56, INK, a)
    rrect(cr, x, y - 22, w / 2, 44, 22, RED, a); rrect(cr, x + w / 2, y - 22, w / 2, 44, 22, GREEN, a)
    px = x + w / 2 + v * w / 2 * ease(k); circle(cr, px, y, 42, WHITE, a); ring(cr, px, y, 42, 10, INK, a)
    text(cr, "IRRITATING", x, y + 70, 30, RED, a * .85); text(cr, "APPEALING", x + w, y + 70, 30, C("2D6A4F"), a * .85, anchor="r")

# ---------- scenes ----------
def h_hook(cr, lt, d, t):
    # split frame: same man, warm (left) vs cold (right)
    cr.save(); cr.rectangle(0, 0, W / 2, H); cr.clip(); bg(cr, C("FFBE0B"), C("FB5607")); rays(cr, 270, 700, t, WHITE, .12); cr.restore()
    cr.save(); cr.rectangle(W / 2, 0, W / 2, H); cr.clip(); bg(cr, C("4361EE"), C("14213D")); cr.restore()
    sh = math.sin(t * 40) * 8 * max(0, 1 - lt / .7)
    cr.save(); cr.rectangle(0, 0, W / 2, H); cr.clip(); tface(cr, 270 + sh, 760, 190, t, True, 1.0); cr.restore()
    cr.save(); cr.rectangle(W / 2, 0, W / 2, H); cr.clip(); tface(cr, 810 - sh, 760, 190, t, False, 1.0); cr.restore()
    line(cr, W / 2, 0, W / 2, H, 10, WHITE)
    for i in range(3): heart(cr, 90 + i * 150, 420 + 30 * math.sin(t * 4 + i), .5 + .1 * math.sin(t * 6 + i), PINK)
    for i in range(3): zap(cr, 650 + i * 150, 430 + 20 * math.sin(t * 5 + i), 50, 1)
    pill(cr, 270, 1080, "CHARMING", 54, WHITE, INK, 1 + .05 * math.sin(t * 9), -.05)
    pill(cr, 810, 1080, "IRRITATING", 54, RED, WHITE, 1 + .05 * math.sin(t * 9 + 1), .05)
    pill(cr, 540, 290, "SAME MAN. SAME ACCENT.", 60, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)

def h_setup(cr, lt, d, t):
    bg(cr, C("F8F9FA"), C("CED4DA"))
    pill(cr, 540, 250, "NISBETT & WILSON, 1977", 56, INK, WHITE, back((lt - .05) / .25), -.03)
    tv(cr, 540, 640, 620, 470, True, t, back((lt - .1) / .3))
    rrect(cr, 0, 1000, W, 200, 0, C("ADB5BD"))
    cols = [BLUE, MINT, PINK, PURP, ORANGE]
    for i in range(5):
        viewer(cr, 130 + i * 205, 1180, 300, t, cols[i], "smile" if i % 2 else "flat", i, look=(i - 2) * -.3)
    pill(cr, 830, 450, "118 STUDENTS", 56, YEL, INK, back((lt - .5) / .25), .08)

def h_two(cr, lt, d, t):
    bg(cr, C("06D6A0"), C("118AB2"))
    tv(cr, 290, 640, 440, 360, True, t, back((lt - .05) / .3), 1.0)
    tv(cr, 790, 640, 440, 360, False, t, back((lt - d * .4) / .3), 1.0)
    pill(cr, 290, 300, "VERSION A", 50, WHITE, INK, back((lt - .1) / .25), -.04)
    pill(cr, 790, 300, "VERSION B", 50, WHITE, INK, back((lt - d * .4) / .25), .04)
    pill(cr, 290, 960, "WARM, FRIENDLY", 46, YEL, INK, back((lt - .3) / .25), -.03)
    pill(cr, 790, 960, "COLD, STRICT", 46, RED, WHITE, back((lt - d * .4 - .2) / .25), .03)
    heart(cr, 160, 470, back((lt - .5) / .3) * .45, PINK)
    if lt > d * .5: zap(cr, 930, 470, 44 * back((lt - d * .5) / .3))

def h_rate(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("E09F3E"))
    pill(cr, 540, 240, "RATE HIS...", 66, INK, WHITE, back((lt - .05) / .25), -.03)
    pill(cr, 300, 400, "WARM GROUP", 52, C("2D6A4F"), WHITE, back((lt - .1) / .25), -.03)
    pill(cr, 300, 780, "COLD GROUP", 52, RED, WHITE, back((lt - d * .4) / .25), -.03)
    for j, (lbl, v) in enumerate([("LOOKS", .7), ("GESTURES", .65)]):
        meter(cr, 70 + j * 500, 580, 440, v, lbl, (lt - .2 - j * .15) / .5)
    for j, (lbl, v) in enumerate([("LOOKS", -.6), ("ACCENT", -.85)]):
        meter(cr, 70 + j * 500, 960, 440, v, lbl, (lt - d * .4 - .1 - j * .15) / .5)

def h_backwards(cr, lt, d, t):
    bg(cr, C("ADB5BD"), C("2B2D42"))
    tv(cr, 300, 700, 440, 360, False, t, back((lt - .05) / .3), 0.0)
    o = viewer(cr, 820, 1060, 420, t, PURP, "frown", 0, sit=False, look=-1, la=150, la2=-40)
    bubble(cr, 600, 360, 760, 160, "HIS ACCENT DID IT!", 58, back((lt - .2) / .25), WHITE, INK, tail=1)
    stamp(cr, 600, 360, "BACKWARDS", min(1, (lt - d * .5) / .2), RED, -.08)
    pill(cr, 540, 1150, "REALLY: DISLIKE  →  ACCENT", 46, GREEN, INK, back((lt - d * .6) / .25), -.02)

def h_end(cr, lt, d, t):
    bg(cr, C("FF006E"), C("8338EC")); rays(cr, 540, 700, t * .6, WHITE, .12)
    pill(cr, 540, 260, "THE HALO EFFECT", 74, YEL, INK, back((lt - .05) / .25), -.03)
    k = back((lt - .15) / .3)
    if k > 0:
        push(cr, 540, 780, k)
        ring(cr, 0, -230, 150, 26, C("FFE066"), .9 + .1 * math.sin(t * 6)); ell(cr, 0, -230, 150, 40, C("FFE066"), .25)
        tface(cr, 0, 0, 190, t, True)
        cr.restore()
    pill(cr, 540, 1090, "DO I JUST LIKE THEM?", 56, WHITE, INK, back((lt - d * .35) / .25), .03)

BEATS = [
    dict(say="Same man, same accent. One group found it charming. The other found it irritating.", cap="Same man, same accent: *charming* or *irritating*?", scene=h_hook),
    dict(say="In 1977, 118 students watched a Belgian teacher on video.", cap="1977: *118 students* watch a Belgian teacher.", scene=h_setup),
    dict(say="Half saw him warm and friendly. Half saw him cold and strict.", cap="Half saw him *warm*. Half saw him *cold*.", scene=h_two),
    dict(say="Warm? His looks and gestures seemed appealing. Cold? Most found his looks, and his accent, irritating.", cap="Warm: *appealing*. Cold: looks and accent *irritating*.", scene=h_rate),
    dict(say="And the cold group insisted the accent made them dislike him. It was the other way round.", cap="They blamed the *accent*. It was the *other way round*.", scene=h_backwards),
    dict(say="It's the halo effect. Before judging someone's looks or voice, ask: do I just like them? Send this to the fastest judge you know.", cap="The *halo effect*. Ask: do I just *like* them? Send this to the *fastest judge* you know.", scene=h_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("44_halo_accent", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
