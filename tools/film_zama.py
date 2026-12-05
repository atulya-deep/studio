"""Film 40: Zama, 202 BC. Polybius 15.9-12 and Livy 30.33-35: Hannibal had 'over eighty' (Polybius) / eighty (Livy)
elephants; Scipio set his maniples one behind another with intervals ('wide passages', Livy) instead of the usual
checkerboard, velites in the gaps. 'When the trumpets and bugles sounded shrilly from all sides, some of the animals took
fright' and rushed back upon the Numidians (Polybius 15.12); the rest passed down the lanes, where the velites hit them
with javelins. Rome won the battle and Carthage sued for peace, ending the Second Punic War (201 BC)."""
import sys, math
from kit2 import *
from scenes import walk_pose
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_cannae import field, unit, ROM
from film_peak import sheet

CARTH = C("7B2CBF"); NUMID = C("FFD23F"); EGREY = C("8C8FA3"); EGREY2 = C("5C5F73")

def scipio(cr, x, y, s, t, **kw):
    pose = dict(helmet=GOLD, crest=ROM, cloak=C("9D0208"), mouth="smile", blink=(t % 3.2) < .12); pose.update(kw)
    return roman(cr, x, y, s, t, **pose)

def hannibal(cr, x, y, s, t, **kw):
    pose = dict(mouth="flat", blink=(t % 2.9) < .12); pose.update(kw)
    o = carthage(cr, x, y, s, t, **pose)
    hx, hy = o["head"]; u = o["u"]; line(cr, hx - 9 * u, hy - 1 * u, hx - 1 * u, hy + 3 * u, 3 * u, INK)  # eye patch strap
    circle(cr, hx - 4.5 * u, hy + 1 * u, 3 * u, INK)
    return o

def elephant_f(cr, x, y, s, t, face=1, walk=1.0):
    """side-view elephant that can face left (face=-1)"""
    cr.save(); cr.translate(x, y); cr.scale(face, 1); elephant(cr, 0, 0, s, t, walk); cr.restore()

def eleph_top(cr, x, y, s, ang, t=0.0):
    """top-down elephant, ang = heading (radians, 0 = right)"""
    push(cr, x, y, s / 100, ang)
    for sx in (-1, 1):  # ears flap
        ell(cr, 18, sx * 22, 14, 22 + 3 * math.sin(t * 8 + sx), EGREY2)
    ell(cr, -10, 0, 42, 28, EGREY); circle(cr, 26, 0, 16, EGREY)
    polyline(cr, [(38, 0), (52, 4 * math.sin(t * 6)), (62, 0)], 8, EGREY)
    rrect(cr, -20, -10, 18, 20, 4, CARTH)
    cr.restore()

def cornu(cr, x, y, s, a=1.0):
    """big round Roman horn held at the mouth"""
    ring(cr, x + s * .5, y, s * .5, s * .08, GOLD, a, math.pi * .9, math.pi * 2.6)
    poly(cr, [(x + s * .95, y + s * .2), (x + s * 1.25, y + s * .05), (x + s * 1.2, y + s * .55)], GOLD, a)

def waves(cr, x, y, t, n=3, col=WHITE, face=1):
    for i in range(n):
        ph = (t * 2 + i / n) % 1; r = 40 + ph * 220
        ring(cr, x, y, r, 10 * (1 - ph) + 2, col, .9 * (1 - ph), -.6 if face > 0 else math.pi - .6, .6 if face > 0 else math.pi + .6)

LANES = [180, 360, 540, 720, 900]
def maniples(cr, y0, t, lanes_k=1.0, shake=0.0):
    """Roman columns: units stacked one behind another; lane gaps widen with lanes_k"""
    cols = [90, 270, 450, 630, 810, 990]
    for ci, cx in enumerate(cols):
        for r in range(3):
            for c in range(2):
                x = cx + (c - .5) * 40 * (1 - .15 * lanes_k) + math.sin(t * 30 + r + ci) * shake
                y = y0 + r * 120 + (c * 0)
                for k in range(2): unit(cr, x, y + k * 42, ROM, 34)
    if lanes_k > 0:
        for lx in LANES:
            line(cr, lx, y0 - 60, lx, y0 + 380, 10, YEL, .7 * lanes_k, dash=[24, 18])

def velites(cr, y0, t, a=1.0):
    for lx in LANES:
        for s in (-1, 1): circle(cr, lx + s * 52, y0 + 160, 12, C("F4A261"), a)

# ---------- scenes ----------
def z_hook(cr, lt, d, t):
    bg(cr, C("6A040F"), C("03071E")); rays(cr, 540, 700, t, YEL, .1)
    sh = math.sin(t * 46) * 7 * max(0, 1 - lt / .8)
    for i, (x, y, s) in enumerate([(220, 1000, 300), (520, 1100, 420), (860, 1000, 300)]):
        elephant_f(cr, x + sh, y, s, t + i, 1 if i != 2 else -1, walk=1.4)
    for i in range(3):
        ph = (t * 1.4 + i / 3) % 1; circle(cr, 150 + i * 380, 1080 - ph * 140, 30 + ph * 40, C("DDB892"), .5 * (1 - ph))
    pill(cr, 540, 280, "80 WAR ELEPHANTS", 76, YEL, INK, 1 + .04 * math.sin(t * 8), -.03)
    pill(cr, 540, 420, "CHARGING AT YOU", 52, WHITE, INK, 1, .03)

def z_armies(cr, lt, d, t):
    bg(cr, C("FFB703"), C("FB8500"))
    poly(cr, [(-50, 1900), (-50, 1010), (300, 950), (700, 1020), (1130, 960), (1130, 1900)], C("BC6C25"))
    pill(cr, 540, 250, "202 BC · ZAMA", 64, INK, WHITE, back((lt - .05) / .25), -.03)
    for i in range(3): elephant_f(cr, 120 + i * 120, 1080 + (i % 2) * 40, 190, t + i, 1, .3)
    hannibal(cr, 240, 1180, 340, t, ra=150, ra2=-20, look=1)
    scipio(cr, 820, 1180, 380, t, face=-1, look=-1, ra=40, la=150, la2=-20)
    k1 = back((lt - .3) / .25); k2 = back((lt - .6) / .25)
    pill(cr, 240, 470, "HANNIBAL", 46, CARTH, WHITE, k1, -.04); pill(cr, 820, 470, "SCIPIO", 46, ROM, WHITE, k2, .04)
    text(cr, "VS", 540, 760, 120, INK, min(1, k2), anchor="c")

def z_lanes(cr, lt, d, t):
    field(cr, t)
    pill(cr, 540, 250, "OPEN LANES", 70, YEL, INK, back((lt - .05) / .25), -.03)
    maniples(cr, 640, t, ease((lt - .5) / .6))
    velites(cr, 640, t, ease((lt - .9) / .4))
    for i in range(4): eleph_top(cr, 180 + i * 240, 470 + 10 * math.sin(t * 3 + i), 115, math.pi / 2, t + i)
    k = back((lt - 1.1) / .3)
    if k > 0:
        push(cr, 540, 1130, k); rrect(cr, -300, -40, 600, 80, 40, INK, .75)
        rrect(cr, -260, -14, 28, 28, 6, ROM); text(cr, "ROME", -220, 12, 28, WHITE)
        circle(cr, -60, 0, 13, C("F4A261")); text(cr, "JAVELINS", -38, 12, 28, WHITE)
        rrect(cr, 120, -14, 28, 28, 6, EGREY); text(cr, "ELEPHANT", 158, 12, 28, WHITE)
        cr.restore()

def z_trumpets(cr, lt, d, t):
    bg(cr, C("FFB703"), C("E85D04"))
    poly(cr, [(-50, 1900), (-50, 1010), (1130, 1000), (1130, 1900)], C("BC6C25"))
    o = roman(cr, 860, 1180, 380, t, face=-1, ra=100, ra2=-110, mouth="o")
    hx, hy = o["head"]; cornu(cr, hx - 150, hy - 10, 150)
    waves(cr, hx - 170, hy, t, 4, WHITE, -1)
    p = ease((lt - .4) / (d * .7))
    for i in range(2):
        elephant_f(cr, 720 - p * 340 - i * 170, 1100 + i * 60, 260 - i * 30, t * 1.5 + i, -1, 1.6)
        bubble(cr, 720 - p * 340 - i * 170 - 60, 760 + i * 60, 90, 70, "!", 56, back((lt - .2 - i * .2) / .2), WHITE, RED)
    for i in range(3):
        x = 70 + i * 80 - p * 40
        person(cr, x, 1180 + (i % 2) * 20, 220, shirt=NUMID, pants=INK, skin=SKIN2, pose=dict(mouth="o", la=160, la2=-20, ra=160, ra2=-20))
    pill(cr, 540, 280, "TRUMPETS!", 76, ROM, WHITE, back((lt - .05) / .25), -.03)
    pill(cr, 300, 600, "TURN BACK", 44, INK, WHITE, back((lt - d * .45) / .25), .04)

def z_through(cr, lt, d, t):
    field(cr, t)
    maniples(cr, 640, t, 1.0)
    p = min(1, lt / d)
    for i, lx in enumerate([LANES[j] for j in (0, 1, 3, 4)]):
        y = 420 + p * 560 + (i % 2) * 60
        eleph_top(cr, lx, y, 115, math.pi / 2, t * 1.5 + i)
        for k in range(3):  # javelins from the sides
            ph = (t * 1.8 + k / 3 + i * .2) % 1
            if p > .25:
                for s in (-1, 1):
                    jx = lx + s * (80 - 60 * ph); line(cr, jx + s * 60, y - 40 + k * 30, jx, y - 20 + k * 30, 8, C("3D2B1F"), .95 * (1 - ph))
    velites(cr, 640, t)
    pill(cr, 540, 250, "DOWN THE LANES", 66, YEL, INK, back((lt - .05) / .25), -.03)

def z_end(cr, lt, d, t):
    bg(cr, C("06D6A0"), C("118AB2")); rays(cr, 540, 700, t * .6, WHITE, .12)
    k = ease((lt - .2) / .5)
    # two people step aside; the elephant runs through the gap
    person(cr, 540 - 120 - k * 200, 1180, 360, shirt=ROM, pants=INK, pose=dict(mouth="smile", ra=90, ra2=0, la=20))
    person(cr, 540 + 120 + k * 200, 1180, 360, shirt=ROM, pants=INK, pose=dict(mouth="smile", la=90, la2=0, ra=20, face=-1))
    pe = max(0, (lt - .4) / (d - .4))
    elephant_f(cr, -100 + pe * 1300, 1160, 260, t * 1.5, 1, 1.5)
    pill(cr, 540, 290, "CAN'T STOP IT?", 76, INK, WHITE, back((lt - .1) / .25), -.03)
    pill(cr, 540, 430, "GIVE IT A PATH", 64, YEL, INK, back((lt - .35) / .25), .03)

BEATS = [
    dict(say="How do you beat eighty war elephants? You let them through.", cap="How do you beat *80 war elephants*? You *let them through*.", scene=z_hook),
    dict(say="202 B C, Zama. Hannibal brings eighty elephants against the Roman general Scipio.", cap="*202 BC, Zama.* Hannibal brings *80 elephants* against Scipio.", scene=z_armies),
    dict(say="Scipio doesn't build a wall. He leaves open lanes between his units.", cap="Scipio doesn't build a wall. He leaves *open lanes* between his units.", scene=z_lanes),
    dict(say="Trumpets blare. Some elephants panic and stampede back into their own cavalry.", cap="*Trumpets blare.* Some elephants panic and trample *their own side*.", scene=z_trumpets),
    dict(say="The rest charge down the empty lanes, where javelins are waiting.", cap="The rest charge down the *empty lanes*, where *javelins* wait.", scene=z_through),
    dict(say="Rome wins. Can't stop a charge? Give it somewhere to go. Send this to your strategist friend.", cap="Rome wins. Can't stop a charge? *Give it a path.* Send this to your *strategist* friend.", scene=z_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("40_zama", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
