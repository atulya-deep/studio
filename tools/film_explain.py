"""Film 37: Win a debate without arguing — Fernbach, Rogers, Fox & Sloman (2013), Psych Science: explaining HOW a policy works
lowered self-rated understanding and moderated attitudes; listing reasons did not."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill

def meter(cr, x, y, w, v, label, col, k=1.0):
    if k <= 0: return
    push(cr, x, y, k)
    text(cr, label, -w / 2, -30, 34, INK)
    rrect(cr, -w / 2, 0, w, 60, 30, C("E5E7EB")); rrect(cr, -w / 2, 0, max(60, w * v / 10), 60, 30, col)
    text(cr, f"{v:.0f}/10", w / 2 + 20, 46, 44, INK, face="Lora")
    cr.restore()

def yell(cr, t, lt, k=1.0):
    a = person(cr, 260, 1180, 420, shirt=C("EF4444"), pose=dict(face=1, mouth="o", ra=120 + 20 * math.sin(t * 9), ra2=20))
    b = person(cr, 820, 1180, 420, shirt=C("3B82F6"), pose=dict(face=-1, mouth="o", la=120 + 20 * math.sin(t * 9 + 1), la2=20))
    for i, (x, s) in enumerate([(300, "I'M RIGHT!"), (780, "NO, I AM!")]):
        bubble(cr, x, 560 + 30 * math.sin(t * 6 + i), 330, 110, s, 44, k, WHITE, INK, tail=(1 if i == 0 else -1))
    return a, b

def s_hook(cr, lt, d, t):
    bg(cr, C("7F1D1D"), C("1E1B4B")); rays(cr, 540, 700, t, YEL, .1)
    yell(cr, t, lt)
    pill(cr, 540, 300, "ONE QUESTION", 80, YEL, INK, back((lt + .25) / .25) * (1 + .04 * math.sin(t * 8)), -.03)

def s_setup(cr, lt, d, t):
    bg(cr, C("F0F9FF"), C("BAE6FD"))
    pill(cr, 540, 230, "2013 EXPERIMENT", 64, INK, WHITE, back((lt - .05) / .25), -.03)
    person(cr, 250, 1180, 440, shirt=C("EF4444"), pose=dict(face=1, mouth="smile", ra=150, ra2=-10))
    meter(cr, 600, 560, 440, min(10, 3 + 7 * ease((lt - .3) / (d * .5))), "How strongly I feel", RED, back((lt - .2) / .25))
    k = back((lt - d * .5) / .25)
    if k > 0: pill(cr, 600, 820, "e.g. merit pay for teachers", 38, WHITE, INK, k, .02)

def s_explain(cr, lt, d, t):
    bg(cr, C("FEF9C3"), C("FDE68A"))
    o = person(cr, 300, 1180, 440, shirt=C("EF4444"), pose=dict(face=1, mouth="frown", ra=60, ra2=-60))
    hx, hy = o["head"]
    for i in range(2):
        ph = (t * 1.3 + i * .5) % 1; ell(cr, hx + 34 + i * 14, hy - 20 + ph * 60, 8, 12, C("60A5FA"), 1 - ph)
    push(cr, 720, 720, back((lt - .1) / .3), .04); rrect(cr, -230, -300, 460, 600, 20, WHITE)
    text(cr, "STEP BY STEP,", 0, -220, 36, INK, anchor="c", face="Lora"); text(cr, "HOW DOES IT WORK?", 0, -170, 36, RED, anchor="c", face="Lora")
    n = int(ease((lt - .4) / (d * .6)) * 3)
    for i in range(3):
        y = -90 + i * 110; text(cr, f"{i + 1}.", -190, y, 40, INK)
        if i < n: line(cr, -130, y - 12, -130 + 120 + 60 * (i == 0), y - 12, 6, C("9CA3AF"))
        if i >= 1 and i < n + 1: text(cr, "???", 40, y, 50, RED, face="Lora")
    cr.restore()
    for i in range(3):
        ph = (t * .7 + i / 3) % 1; text(cr, "?", hx - 60 + i * 60, hy - 120 - ph * 120, 70, RED, 1 - ph, anchor="c", face="Lora")

def s_drop(cr, lt, d, t):
    bg(cr, C("ECFDF5"), C("A7F3D0")); rays(cr, 540, 700, t, WHITE, .1)
    k = ease((lt - .3) / (d * .5))
    meter(cr, 500, 300, 600, 9 - 3 * k, "How well I understand it", C("3B82F6"), 1.0)
    meter(cr, 500, 520, 600, 10 - 4 * k, "How extreme my view is", RED, 1.0)
    person(cr, 540, 1180, 300, shirt=C("EF4444"), pose=dict(face=1, mouth="flat" if k < 1 else "smile", ra=30, ra2=60, la=30, la2=60))
    k2 = back((lt - d * .6) / .25)
    if k2 > 0: pill(cr, 540, 740, "MORE MODERATE", 60, GREEN, WHITE, k2, -.03)

def s_reasons(cr, lt, d, t):
    bg(cr, C("CBD5E1"), C("94A3B8"))
    pill(cr, 540, 230, "BUT: “LIST YOUR REASONS”", 52, WHITE, INK, back((lt - .05) / .25), .03)
    push(cr, 330, 640, back((lt - .2) / .3), -.04); rrect(cr, -220, -220, 440, 440, 20, WHITE)
    for i in range(4):
        y = -150 + i * 90; check(cr, -160, y, 44, GREEN, ease((lt - .3 - i * .15) / .2)); line(cr, -110, y, 150, y, 8, C("9CA3AF"))
    cr.restore()
    meter(cr, 520, 900, 520, 10, "Still extreme", RED, back((lt - d * .45) / .25))
    k = back((lt - d * .6) / .25)
    if k > 0: cross(cr, 780, 560, 160, RED, k)

def s_rule(cr, lt, d, t):
    bg(cr, C("312E81"), C("4C1D95")); rays(cr, 540, 700, t, YEL, .1)
    pill(cr, 540, 420, "REASONS = ARMOUR", 70, RED, WHITE, back((lt - .1) / .25), -.03)
    pill(cr, 540, 640, "EXPLAINING = X-RAY", 70, GREEN, WHITE, back((lt - d * .45) / .25), .03)
    k = back((lt - .2) / .3)
    if k > 0:
        push(cr, 540, 960, k); rrect(cr, -90, -110, 180, 220, 40, C("94A3B8")); line(cr, -60, -40, 60, -40, 10, C("64748B")); line(cr, 0, -100, 0, 100, 10, C("64748B")); cr.restore()

def s_end(cr, lt, d, t):
    bg(cr, C("F59E0B"), C("EA580C")); rays(cr, 540, 700, t, WHITE, .14)
    person(cr, 260, 1180, 400, shirt=C("3B82F6"), pose=dict(face=1, mouth="smile", ra=110, ra2=30))
    person(cr, 820, 1180, 400, shirt=C("EF4444"), pose=dict(face=-1, mouth="o"))
    bubble(cr, 400, 620, 560, 200, "", 40, back((lt - .1) / .25), WHITE, INK, tail=-1)
    if lt > .25: text(cr, "OKAY... HOW WOULD", 400, 600, 42, INK, anchor="c", face="Lora"); text(cr, "THAT ACTUALLY WORK?", 400, 660, 42, C("2563EB"), anchor="c", face="Lora")
    pill(cr, 540, 280, "COMMENT YOUR FAMILY'S", 48, INK, WHITE, back((lt - d * .4) / .25), -.03)
    pill(cr, 540, 380, "FAVOURITE FIGHT", 56, WHITE, INK, back((lt - d * .5) / .25), .03)

BEATS = [
    dict(say="Want to win a debate without arguing? Ask one question.", cap="Want to win a debate *without arguing?* Ask *one question*.", scene=s_hook),
    dict(say="In a 2013 experiment, people rated how strongly they felt about policies, like merit pay for teachers.", cap="*2013 experiment:* people rated how strongly they felt about *policies*.", scene=s_setup),
    dict(say="Then they were asked: explain, step by step, how it actually works.", cap="Then: explain, *step by step*, how it *actually works*.", scene=s_explain),
    dict(say="Suddenly, they rated their own understanding lower, and their views became more moderate.", cap="They rated their *understanding lower*, and their views got *more moderate*.", scene=s_drop),
    dict(say="But when people just listed their reasons? No such effect.", cap="But just *listing reasons*? *No such effect.*", scene=s_reasons),
    dict(say="Reasons are armour. Explaining is an x-ray.", cap="Reasons are *armour*. Explaining is an *x-ray*.", scene=s_rule),
    dict(say="Next argument, ask: how would that actually work? And comment your family's favourite fight.", cap="Next fight, ask: *how would that actually work?* Comment your family's *favourite fight*.", scene=s_end, hold=0.5),
]

if __name__ == "__main__":
    f = Film("37_explain", BEATS, voice=("af_heart", 1.1, "en-us"))
    if "--stills" in sys.argv:
        from PIL import Image
        ts = [0.0, 1.5]
        for b in f.b[1:]: ts += [b["t0"] + b["d"] * .45, b["t0"] + b["d"] * .92]
        ims = []
        for n, tt in enumerate(ts):
            p = f"{f.out}/st{n}.png"; f.still(tt, p); ims.append(Image.open(p).resize((270, 480)))
        s = Image.new("RGB", (270 * len(ims), 480)); [s.paste(im, (n * 270, 0)) for n, im in enumerate(ims)]; s.save(f"{f.out}/sheet.png"); print(round(f.T, 1), [round(b["d"], 1) for b in f.b])
    else: f.render()
