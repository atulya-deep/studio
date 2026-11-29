"""Film 33: Delimitation (balanced). Seats frozen since 1976; 2026 bill to expand LS to 850 on population; South fears share loss, Govt says no state loses seats;
131st Amendment defeated 17 Apr 2026 (298-230, needed 352); may return in winter/special session."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_aayaram import neta
from film_evm import sash, SAFF, TRI

def hemi(cr, cx, cy, n, R0, R1, col_fn, k=1.0):
    rows = 9; idx = 0
    radii = [R0 + (R1 - R0) * r / (rows - 1) for r in range(rows)]
    tot = sum(radii); per = [max(1, round(n * r / tot)) for r in radii]
    per[-1] += n - sum(per)
    dots = []
    for r, m in zip(radii, per):
        for j in range(m):
            a = math.pi + math.pi * (j + .5) / m; dots.append((a, r))
    dots.sort()
    sz = max(4, (R1 - R0) / rows * .3)
    show = int(len(dots) * k)
    for i, (a, r) in enumerate(dots[:show]):
        circle(cr, cx + math.cos(a) * r, cy + math.sin(a) * r, sz, col_fn(i, len(dots)))

def catch(cr, lt, k0=0.0, y=250):
    k1 = back((lt - k0) / .25); k2 = back((lt - k0 - .3) / .25)
    if k1 > 0: pill(cr, 540, y, "SEATS BADHENGE...", 64, C("60A5FA"), INK, k1, -.03)
    if k2 > 0: pill(cr, 540, y + 130, "PAR SHARE GHATEGA?", 64, RED, WHITE, k2, .03)

def medal(cr, x, y, s, t):
    line(cr, x - s * .3, y - s * 1.1, x, y - s * .2, s * .14, RED); line(cr, x + s * .3, y - s * 1.1, x, y - s * .2, s * .14, C("2563EB"))
    circle(cr, x, y, s * .5, GOLD); ring(cr, x, y, s * .38, 4, C("B8860B")); text(cr, "★", x, y + s * .2, s * .55, WHITE, anchor="c")

def s_hook(cr, lt, d, t):
    bg(cr, C("1E1B4B"), C("312E81")); rays(cr, 540, 760, t, YEL, .1)
    catch(cr, lt, -.4)
    f = .5 + .5 * math.sin(t * 2.2)
    hemi(cr, 540, 1060, 160, 120, 330, lambda i, n: YEL if i < n * (.25 - .08 * f) else C("6366F1"))
    medal(cr, 540, 760, 90, t)
    pill(cr, 540, 1120, "DID IT RIGHT. LESS POWER?", 44, WHITE, INK, 1.0, 0)

def s_freeze(cr, lt, d, t):
    bg(cr, C("E0F2FE"), C("BAE6FD"))
    pill(cr, 540, 230, "1976: SEATS FROZEN", 70, INK, WHITE, back((lt - .05) / .25), -.03)
    hemi(cr, 540, 1000, 543, 140, 420, lambda i, n: C("38BDF8"), ease((lt - .1) / .6))
    k = back((lt - .5) / .3)
    if k > 0:
        push(cr, 540, 860, k, t * .3)
        for i in range(6):
            a = i * math.pi / 3; line(cr, 0, 0, math.cos(a) * 110, math.sin(a) * 110, 14, WHITE)
            line(cr, math.cos(a) * 60, math.sin(a) * 60, math.cos(a + .5) * 90, math.sin(a + .5) * 90, 8, WHITE)
        cr.restore()
    text(cr, "543", 540, 1120, 80, INK, anchor="c", face="Lora")

def fam(cr, x, y, n, s, col, k=1.0):
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * s * .55; hh = s if i < 2 else s * .62
        circle(cr, xx, y - hh, hh * .2, SKIN2, k); rrect(cr, xx - hh * .2, y - hh * .78, hh * .4, hh * .78, hh * .15, col, k)

def s_south(cr, lt, d, t):
    bg(cr, C("ECFDF5"), C("A7F3D0"))
    pill(cr, 540, 230, "“HUM DO, HAMARE DO”", 62, INK, WHITE, back((lt - .05) / .25), .03)
    fam(cr, 540, 760, 4, 260, C("10B981"), ease((lt - .2) / .3))
    k = back((lt - .6) / .25)
    if k > 0: check(cr, 820, 520, 120, GREEN, k)
    pill(cr, 540, 1000, "SOUTH CONTROLLED POPULATION", 46, C("065F46"), WHITE, back((lt - d * .5) / .25), -.02)

def s_850(cr, lt, d, t):
    bg(cr, C("FFF7ED"), C("FED7AA"))
    n = int(543 + 307 * ease((lt - .2) / (d * .45)))
    hemi(cr, 540, 760, n, 120, 400, lambda i, n2: C("F97316") if i < 543 * n2 / 850 else C("FB923C"))
    push(cr, 540, 230, 1 + .03 * math.sin(t * 8)); rrect(cr, -250, -80, 500, 160, 40, INK); text(cr, f"{n}", 0, 38, 110, WHITE, anchor="c", face="Lora"); cr.restore()
    for i, (lab, v, col) in enumerate([("UP", "+63", RED), ("KERALA", "+0", C("2563EB"))]):
        k = back((lt - d * .55 - i * .35) / .25)
        if k > 0:
            x = 300 + i * 480; push(cr, x, 960, k, (i - .5) * .1); rrect(cr, -200, -95, 400, 190, 30, col)
            text(cr, lab, 0, -20, 44, WHITE, anchor="c"); text(cr, v, 0, 62, 80, WHITE, anchor="c", face="Lora"); cr.restore()
    k = back((lt - d * .55) / .25)
    if k > 0: text(cr, "one projection", 540, 1110, 34, MUTED, anchor="c")

def s_sides(cr, lt, d, t):
    bg(cr, C("FEF3C7"), C("FDE68A")); rays(cr, 540, 700, t, WHITE, .1)
    sash(neta(cr, 270, 1180, 400, t, mouth="smile", arms=dict(ra=60, ra2=-40)), cr, SAFF)
    sash(neta(cr, 810, 1180, 400, t + 1, mouth="o", arms=dict(la=150, la2=10)), cr, TRI)
    bubble(cr, 290, 480, 440, 200, "", 40, back((lt - .1) / .25), WHITE, INK, tail=-1)
    if lt > .2: text(cr, "NO STATE LOSES", 290, 465, 38, INK, anchor="c", face="Lora"); text(cr, "A SEAT", 290, 520, 44, SAFF, anchor="c", face="Lora")
    k = back((lt - d * .5) / .25)
    bubble(cr, 790, 700, 440, 200, "", 40, k, WHITE, INK, tail=1)
    if k > .5: text(cr, "BUT OUR SHARE", 790, 685, 38, INK, anchor="c", face="Lora"); text(cr, "SHRINKS", 790, 740, 48, TRI, anchor="c", face="Lora")
    pill(cr, 270, 280, "GOVT", 50, SAFF, WHITE, back((lt - .05) / .25), -.05)
    pill(cr, 740, 280, "SOUTH + OPPOSITION", 36, TRI, WHITE, back((lt - d * .45) / .25), .05)

def s_vote(cr, lt, d, t):
    bg(cr, C("0F172A"), C("1E293B"))
    pill(cr, 540, 230, "APRIL 17, 2026", 64, WHITE, INK, back((lt - .05) / .25), .03)
    X0, X1 = 120, 960; sc = (X1 - X0) / 528
    k = ease((lt - .2) / (d * .45))
    rrect(cr, X0, 480, (X1 - X0), 110, 20, C("334155"))
    rrect(cr, X0, 480, 298 * sc * k, 110, 20, GREEN); rrect(cr, X1 - 230 * sc * k, 480, 230 * sc * k, 110, 20, RED)
    text(cr, f"{int(298 * k)} FOR", X0 + 20, 552, 46, WHITE); text(cr, f"{int(230 * k)} AGAINST", X1 - 20, 552, 46, WHITE, anchor="r")
    xn = X0 + 352 * sc; line(cr, xn, 430, xn, 640, 8, YEL, dash=[14, 10]); text(cr, "NEEDED 352", xn, 700, 44, YEL, anchor="c")
    k2 = back((lt - d * .6) / .25)
    if k2 > 0: push(cr, 540, 920, k2, -.06); rrect(cr, -300, -90, 600, 180, 30, RED); text(cr, "BILL FELL", 0, 38, 100, WHITE, anchor="c", face="Lora"); cr.restore()

def s_end(cr, lt, d, t):
    bg(cr, C("1E3A8A"), C("0F172A"))
    for i in range(30):
        ph = (t * .25 + i * .137) % 1; circle(cr, (i * 173) % 1080, ph * 1300, 6 + i % 4, WHITE, .7)
    pill(cr, 540, 600, "BACK THIS WINTER?", 64, WHITE, INK, back((lt - .1) / .25) * (1 + .03 * math.sin(t * 6)), -.03)
    catch(cr, lt, .4, y=820)

BEATS = [
    dict(say="What if your state did exactly what India asked, and got less power for it?", cap="What if your state did *exactly what India asked*, and got *less power* for it?", scene=s_hook),
    dict(say="In 1976, India froze Lok Sabha seats, so states wouldn't be punished for controlling population.", cap="*1976:* India froze Lok Sabha seats, so states weren't *punished* for controlling population.", scene=s_freeze),
    dict(say="The South listened. Smaller families, slower growth.", cap="The South *listened*. Smaller families, slower growth.", scene=s_south),
    dict(say="In 2026, a bill tried to grow the Lok Sabha to eight hundred and fifty seats. One projection: U P gains sixty three. Kerala, zero.", cap="2026: a bill to grow Lok Sabha to *850 seats*. One projection: *UP +63. Kerala +0.*", scene=s_850),
    dict(say="The government says no state loses a seat. The South says, but our share of power shrinks.", cap="Govt: *no state loses a seat*. South: but our *share of power* shrinks.", scene=s_sides),
    dict(say="In April, it fell. Two ninety eight for, two thirty against. It needed three fifty two.", cap="In April it *fell*: 298 for, 230 against. It needed *352*.", scene=s_vote),
    dict(say="And it may be back this winter. Seats badhenge, par share ghatega? Comment below.", cap="It may be *back this winter*. Fair or unfair? *Comment below.*", scene=s_end, hold=0.5),
]

if __name__ == "__main__":
    f = Film("33_delimitation", BEATS, voice=("af_heart", 1.1, "en-us"))
    if "--stills" in sys.argv:
        from PIL import Image
        ts = [0.0, 1.5]
        for b in f.b[1:]: ts += [b["t0"] + b["d"] * .45, b["t0"] + b["d"] * .92]
        ims = []
        for n, tt in enumerate(ts):
            p = f"{f.out}/st{n}.png"; f.still(tt, p); ims.append(Image.open(p).resize((270, 480)))
        s = Image.new("RGB", (270 * len(ims), 480)); [s.paste(im, (n * 270, 0)) for n, im in enumerate(ims)]; s.save(f"{f.out}/sheet.png"); print(round(f.T, 1), [round(b["d"], 1) for b in f.b])
    else: f.render()
