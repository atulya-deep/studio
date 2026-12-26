"""Film 48: check email three times a day. Kushlev & Dunn, 'Checking email less frequently reduces stress', Computers in
Human Behavior 43 (2015; online Dec 2014), University of British Columbia. 124 adults (about two-thirds students, the rest
in health care, academia, finance, admin, IT). For one week they checked email only three times a day; for the other
week as often as they liked (about their usual rate); order counterbalanced. Daily surveys: lower stress in the
limited week. Kushlev: 'Most participants in our study found it quite difficult to check their email only a few times
a day.' Sources: UBC Psychology news release; Phys.org 2014-12; PsyPost."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_habit66 import stamp
from film_plan import sweat
from film_peak import sheet

BLUE = C("3A86FF"); MINT = C("06D6A0"); PURP = C("8338EC"); NAVY = C("14213D")
SHIRTS = [BLUE, MINT, ORANGE, PURP, C("FF006E"), C("06AED5"), C("8AC926"), C("E63946")]

def phone(cr, x, y, h, t, badge="99+", k=1.0, rot=0.0, mails=5, shake=0.0):
    """big smartphone showing an inbox; badge on the mail icon"""
    if k <= 0: return
    w = h * .5; sh = math.sin(t * 50) * 10 * shake
    push(cr, x + sh, y, k, rot + math.sin(t * 40) * .04 * shake)
    rrect(cr, -w / 2 + 12, -h / 2 + 16, w, h, w * .16, INK, .25)
    rrect(cr, -w / 2, -h / 2, w, h, w * .16, INK); rrect(cr, -w / 2 + 16, -h / 2 + 40, w - 32, h - 80, w * .08, C("F1F3F8"))
    rrect(cr, -w * .14, -h / 2 + 14, w * .28, 14, 7, C("343A40"))
    rrect(cr, -w / 2 + 16, -h / 2 + 40, w - 32, h * .11, 0, BLUE); text(cr, "INBOX", -w / 2 + 40, -h / 2 + 40 + h * .075, h * .045, WHITE)
    for j in range(mails):
        yy = -h / 2 + 40 + h * .14 + j * h * .135
        rrect(cr, -w / 2 + 30, yy, w - 60, h * .11, 14, WHITE)
        circle(cr, -w / 2 + 30 + h * .055, yy + h * .055, h * .032, SHIRTS[j % 8])
        line(cr, -w / 2 + 30 + h * .11, yy + h * .035, w / 2 - 60, yy + h * .035, h * .016, INK, .7)
        line(cr, -w / 2 + 30 + h * .11, yy + h * .075, w / 2 - 110 - (j % 2) * 40, yy + h * .075, h * .012, MUTED)
        circle(cr, w / 2 - 50, yy + h * .055, h * .012, BLUE)
    if badge:
        bw = max(1, len(badge)) * h * .045 + h * .07
        rrect(cr, w / 2 - bw * .6, -h / 2 - h * .045, bw, h * .1, h * .05, RED); text(cr, badge, w / 2 - bw * .6 + bw / 2, -h / 2 + h * .025, h * .06, WHITE, anchor="c")
    cr.restore()

def banner(cr, x, y, w, txt, k):
    if k <= 0: return
    push(cr, x, y, 1); cr.translate((1 - ease(k)) * 900, 0)
    rrect(cr, -w / 2 + 8, -48, w, 104, 26, INK, .2); rrect(cr, -w / 2, -52, w, 104, 26, WHITE)
    envelope(cr, -w / 2 + 70, 0, 70); text(cr, txt, -w / 2 + 130, 14, 38, INK)
    cr.restore()

def tiny(cr, x, y, s, col, a=1.0):
    u = s / 100; circle(cr, x, y - 78 * u, 16 * u, col, a); rrect(cr, x - 20 * u, y - 58 * u, 40 * u, 58 * u, 16 * u, col, a)

def gauge(cr, x, y, r, v, k=1.0):
    """stress gauge: v 0 (calm, green) .. 1 (red)"""
    if k <= 0: return
    push(cr, x, y, k)
    for a0, a1, col in [(math.pi, math.pi * 1.33, GREEN), (math.pi * 1.33, math.pi * 1.66, YEL), (math.pi * 1.66, math.pi * 2, RED)]:
        ring(cr, 0, 0, r, r * .22, col, 1, a0, a1)
    ang = math.pi + v * math.pi
    line(cr, 0, 0, math.cos(ang) * r * .85, math.sin(ang) * r * .85, r * .07, INK); circle(cr, 0, 0, r * .1, INK)
    text(cr, "STRESS", 0, r * .42, r * .2, INK, anchor="c")
    cr.restore()

def desk_person(cr, x, y, s, t, mood, **kw):
    pose = dict(sit=True, mouth=mood, blink=(t % 3.1) < .12); pose.update(kw)
    return person(cr, x, y, s, shirt=BLUE, pants=INK, pose=pose)

def clock(cr, x, y, r, hh, mm, k=1.0, col=WHITE):
    if k <= 0: return
    push(cr, x, y, k); circle(cr, 0, 0, r, col); ring(cr, 0, 0, r, r * .1, INK)
    for i in range(12): a = i * math.pi / 6; line(cr, math.cos(a) * r * .75, math.sin(a) * r * .75, math.cos(a) * r * .85, math.sin(a) * r * .85, r * .05, INK)
    ah = (hh % 12 + mm / 60) * math.pi / 6 - math.pi / 2; am = mm * math.pi / 30 - math.pi / 2
    line(cr, 0, 0, math.cos(ah) * r * .5, math.sin(ah) * r * .5, r * .09, INK); line(cr, 0, 0, math.cos(am) * r * .72, math.sin(am) * r * .72, r * .06, INK)
    circle(cr, 0, 0, r * .07, RED); cr.restore()

# ---------- scenes ----------
def e_hook(cr, lt, d, t):
    bg(cr, C("FF4D6D"), C("7209B7")); rays(cr, 540, 700, t, WHITE, .1)
    phone(cr, 540, 730, 680, t, "99+", 1, -.04, shake=max(.25, 1 - lt / .8))
    for j, txt in enumerate(["New message", "Re: urgent!!", "Quick question"]):
        banner(cr, 540 + (j - 1) * 30, 540 + j * 140, 640, txt, (lt + 1 - j * .35) / .35)
    pill(cr, 540, 290, "JUST 3 TIMES A DAY?", 70, YEL, INK, 1 + .05 * math.sin(t * 9), -.04)
    pill(cr, 540, 1190, "LESS STRESS", 54, GREEN, INK, 1 + .04 * math.sin(t * 8 + 1), .03)

def e_setup(cr, lt, d, t):
    bg(cr, C("E9F5DB"), C("B5E48C"))
    pill(cr, 540, 270, "UNI. OF BRITISH COLUMBIA", 54, INK, WHITE, back((lt - .05) / .25), -.03)
    n = 0
    for r in range(8):
        for c in range(16):
            if n >= 124: break
            k = ease((lt - .1 - n * .008) / .25)
            if k > 0: tiny(cr, 75 + c * 62 + (r % 2) * 14, 470 + r * 82, 78 * k, SHIRTS[(n * 5) % 8])
            n += 1
    pill(cr, 540, 1180, "124 ADULTS", 66, YEL, INK, back((lt - .7) / .25), .03)

def e_weeks(cr, lt, d, t):
    bg(cr, C("06D6A0"), C("118AB2"))
    for row, (lbl, per, col, k0) in enumerate([("WEEK A: 3 A DAY", [3] * 7, C("FFE08A"), .05), ("WEEK B: ANYTIME", [9, 12, 7, 14, 10, 11, 8], C("FFE5EC"), d * .4)]):
        y0 = 320 + row * 430
        pill(cr, 540, y0, lbl, 54, YEL if row == 0 else RED, INK if row == 0 else WHITE, back((lt - k0) / .25), -.02)
        for dd in range(7):
            k = back((lt - k0 - .1 - dd * .05) / .3)
            if k <= 0: continue
            x = 105 + dd * 145
            push(cr, x, y0 + 200, k); rrect(cr, -62, -130, 124, 260, 18, col)
            text(cr, "MTWTFSS"[dd], 0, -90, 36, INK, .7, anchor="c")
            nn = per[dd]
            for m in range(nn):
                cx = -30 + (m % 3) * 30 if nn > 3 else 0
                cy = -40 + (m // 3) * 32 if nn > 3 else -30 + m * 60
                if nn > 3: rrect(cr, cx - 13, cy - 9, 26, 18, 4, RED)
                else: envelope(cr, cx, cy, 64)
            cr.restore()

def e_stress(cr, lt, d, t):
    bg(cr, C("FFF3B0"), C("FFD6A5"))
    pill(cr, 540, 270, "IN THE 3-A-DAY WEEK", 56, INK, WHITE, back((lt - .05) / .25), -.03)
    v = .85 - .6 * ease((lt - .3) / 1.0)
    gauge(cr, 540, 610, 280, v, back((lt - .1) / .3))
    o = desk_person(cr, 540, 1160, 340, t, "smile" if v < .5 else "flat")
    rrect(cr, 300, 1040, 480, 26, 8, BROWN)
    phone(cr, 690, 1010, 120, t, None, 1, .2, mails=2)

def e_catch(cr, lt, d, t):
    bg(cr, C("ADB5BD"), C("343A40"))
    stamp(cr, 540, 300, "SO HARD", min(1, (lt - .1) / .2), RED, -.06)
    rrect(cr, 560, 1000, 420, 30, 10, BROWN); rrect(cr, 600, 1030, 24, 170, 6, DBROWN); rrect(cr, 916, 1030, 24, 170, 6, DBROWN)
    rrect(cr, 300, 990, 200, 26, 8, DBROWN); rrect(cr, 300, 1016, 20, 180, 6, DBROWN); rrect(cr, 480, 1016, 20, 180, 6, DBROWN); rrect(cr, 300, 780, 22, 230, 8, DBROWN)
    ph_x = 800
    phone(cr, ph_x, 900, 260, t, "4", 1, .1, mails=3, shake=.6)
    reach = .5 + .5 * math.sin(t * 7)
    o = desk_person(cr, 400, 1190, 440, t, "frown", ra=60 + 40 * reach, ra2=-20 - 20 * reach, la=50, la2=-50, look=1)
    sweat(cr, o, t)
    for i in range(3):
        ph = (t * 2 + i / 3) % 1; ring(cr, ph_x, 900, 140 + ph * 160, 6 * (1 - ph) + 1, YEL, .8 * (1 - ph), -1.0, 1.0)
    pill(cr, 540, 1210, "MOST STRUGGLED", 54, YEL, INK, back((lt - d * .4) / .25), .03)

def e_end(cr, lt, d, t):
    bg(cr, C("3A86FF"), C("14213D")); rays(cr, 540, 700, t * .6, WHITE, .1)
    pill(cr, 540, 260, "BATCH YOUR EMAIL", 72, YEL, INK, back((lt - .05) / .25), -.03)
    for i, (hh, mm, lbl) in enumerate([(9, 0, "9:00"), (13, 0, "1:00"), (17, 0, "5:00")]):
        x = 220 + i * 320; k = back((lt - .15 - i * .15) / .3)
        clock(cr, x, 620, 120, hh, mm, k)
        if k > 0: text(cr, lbl, x, 820, 56, WHITE, min(1, k), anchor="c")
    phone(cr, 540, 1020, 260, t, None, back((lt - .7) / .3), 0, mails=3)
    k = back((lt - .9) / .3)
    if k > 0:
        push(cr, 540, 1020, k); rrect(cr, -55, -20, 110, 90, 14, GOLD); ring(cr, 0, -20, 38, 14, GOLD, 1, math.pi, 2 * math.pi); circle(cr, 0, 22, 12, INK); cr.restore()

BEATS = [
    dict(say="What if you checked email just three times a day? Researchers tested it.", cap="Check email just *3 times* a day?", scene=e_hook),
    dict(say="At the University of British Columbia, 124 adults took part.", cap="*124 adults* took part.", scene=e_setup),
    dict(say="One week, they checked email only three times a day. The other week, as often as they liked.", cap="One week: *3 a day*. The other: *anytime*.", scene=e_weeks),
    dict(say="In the three-a-day week, they felt less stressed.", cap="Fewer checks, *less stress*.", scene=e_stress),
    dict(say="The catch? Most of them found it really hard to stop checking.", cap="The catch: most found it *really hard*.", scene=e_catch),
    dict(say="So batch it. Pick three times a day. Send this to someone who checks email in meetings.", cap="*Batch it*: three times a day. Send this to someone who checks email *in meetings*.", scene=e_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("48_email_three", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
