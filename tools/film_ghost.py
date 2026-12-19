"""Film 46: the Ghost Army. 23rd Headquarters Special Troops, ~1,100 men (artists, designers, sound engineers): inflatable
tanks, recorded sound effects played from big speakers, fake radio traffic; more than 20 deceptions in Europe 1944-45.
Anecdote (Smithsonian, 'When an Army of Artists Fooled Hitler'): after D-Day two Frenchmen on bicycles saw four US
soldiers lift a 40-ton Sherman tank; Arthur Shilstone told them 'The Americans are very strong.' Operation Viersen,
March 1945: south of the real Ninth Army Rhine crossing, the unit impersonated two divisions (30th and 79th Infantry)
with ~600 inflatables (History.com); the real crossing met little resistance. Kept secret for decades; details
classified until 1996 (ghostarmy.org, History.com)."""
import sys, math
from kit2 import *
from motion import Film, W, H
from film_voice import bg, rays, pill
from film_habit66 import stamp
from film_zama import waves
from scenes3 import arrow
from film_peak import sheet

OLIVE = C("5B6B3A"); OLIVE2 = C("46532C"); SKY1 = C("8ECAE6"); SKY2 = C("FFE8A3"); GRASS = C("6A994E")
GREY = C("6C757D"); BERET = C("1D3557")

def tank(cr, x, y, s, t, inflate=1.0, wobble=0.0, face=1, a=1.0, col=OLIVE):
    """Sherman side view, origin at bottom centre; inflate<1 squashes it (rubber), wobble makes it jiggle"""
    if inflate <= 0.02: return
    u = s / 100; sq = .25 + .75 * inflate; wob = math.sin(t * 12) * wobble
    push(cr, x, y); cr.scale(face * (1 + .04 * wob), sq * (1 - .04 * wob)); cr.scale(u, u)
    rrect(cr, -150, -50, 300, 50, 25, C("343A40"), a)                         # track
    for i in range(6): circle(cr, -115 + i * 46, -25, 18, GREY, a); circle(cr, -115 + i * 46, -25, 6, C("343A40"), a)
    poly(cr, [(-140, -50), (140, -50), (120, -110), (-125, -110)], col, a)      # hull
    rrect(cr, -70, -170, 140, 66, 26, col, a)                                   # turret
    rrect(cr, 60, -148, 170, 18, 8, OLIVE2, a)                                  # gun
    circle(cr, -10, -137, 0, WHITE)
    cr.save(); cr.translate(-60, -80); cr.scale(1, 1)
    sp = [(math.cos(-math.pi / 2 + i * 4 * math.pi / 5) * 22, math.sin(-math.pi / 2 + i * 4 * math.pi / 5) * 22) for i in range(5)]
    poly(cr, sp, WHITE, a); cr.restore()
    if inflate < 1 or wobble > 0: circle(cr, -100, -112, 8, C("E9C46A"), a)  # valve
    cr.restore()

def soldier(cr, x, y, s, t, mood="smile", i=0, **kw):
    pose = dict(mouth=mood, blink=((t + i * .6) % 3.1) < .12, helmet=OLIVE2); pose.update(kw)
    return person(cr, x, y, s, shirt=OLIVE, pants=C("6B705C"), pose=pose)

def frenchman(cr, x, y, s, t, i=0, **kw):
    pose = dict(mouth="o", blink=False, look=1); pose.update(kw)
    o = person(cr, x, y, s, shirt=[C("E76F51"), C("2A9D8F")][i % 2], pants=INK, pose=pose)
    hx, hy = o["head"]; u = o["u"]
    ell(cr, hx, hy - 10 * u, 14 * u, 5 * u, BERET); circle(cr, hx, hy - 15 * u, 2 * u, BERET)
    return o

def bike(cr, x, y, s, t, col=C("E63946")):
    u = s / 100
    for sx in (-1, 1):
        ring(cr, x + sx * 40 * u, y - 22 * u, 22 * u, 3.5 * u, INK)
        a = t * 4
        line(cr, x + sx * 40 * u, y - 22 * u, x + sx * 40 * u + math.cos(a) * 20 * u, y - 22 * u + math.sin(a) * 20 * u, 1.5 * u, INK)
    polyline(cr, [(x - 40 * u, y - 22 * u), (x - 5 * u, y - 22 * u), (x + 15 * u, y - 52 * u), (x - 20 * u, y - 52 * u), (x - 40 * u, y - 22 * u)], 4 * u, col)
    line(cr, x + 15 * u, y - 52 * u, x + 40 * u, y - 22 * u, 4 * u, col); line(cr, x + 15 * u, y - 52 * u, x + 18 * u, y - 62 * u, 4 * u, INK)
    line(cr, x - 20 * u, y - 52 * u, x - 22 * u, y - 58 * u, 4 * u, INK); line(cr, x - 30 * u, y - 59 * u, x - 14 * u, y - 59 * u, 5 * u, INK)

def countryside(cr, t):
    bg(cr, SKY1, SKY2)
    for i, (cx, cy) in enumerate([(200, 360), (760, 300)]): cloud(cr, cx + 20 * math.sin(t * .3 + i), cy, 220, 70, WHITE, .9)
    ell(cr, 300, 1000, 700, 200, C("90BE6D")); ell(cr, 900, 1020, 600, 180, C("7CB342"))
    rrect(cr, 0, 1020, W, 900, 0, GRASS)

def speaker_truck(cr, x, y, s, t):
    u = s / 100
    rrect(cr, x - 150 * u, y - 120 * u, 200 * u, 100 * u, 10 * u, OLIVE)                 # box
    rrect(cr, x + 50 * u, y - 90 * u, 80 * u, 70 * u, 14 * u, OLIVE2); rrect(cr, x + 80 * u, y - 82 * u, 40 * u, 30 * u, 6 * u, SKY1)
    for sx in (-110, 10, 100): circle(cr, x + sx * u, y - 14 * u, 22 * u, INK); circle(cr, x + sx * u, y - 14 * u, 8 * u, GREY)
    # loudspeaker horn on the roof
    poly(cr, [(x - 70 * u, y - 140 * u), (x - 40 * u, y - 140 * u), (x + 10 * u, y - 185 * u), (x + 10 * u, y - 95 * u)], C("ADB5BD"))
    rrect(cr, x - 90 * u, y - 132 * u, 30 * u, 14 * u, 4 * u, INK)
    waves(cr, x + 20 * u, y - 140 * u, t, 3, YEL, 1)

def painter(cr, x, y, s, t, i=0):
    o = soldier(cr, x, y, s, t, "smile", i, helmet=None, ra=120 + 20 * math.sin(t * 6 + i), ra2=-60)
    hx, hy = o["head"]; u = o["u"]
    ell(cr, hx, hy - 11 * u, 14 * u, 5 * u, C("E63946")); line(cr, o["rh"][0], o["rh"][1], o["rh"][0] + 10 * u, o["rh"][1] - 16 * u, 2.5 * u, BROWN)
    circle(cr, o["rh"][0] + 10 * u, o["rh"][1] - 17 * u, 2.5 * u, [PINK, YEL, BLUE_][i % 3])
    return o
BLUE_ = C("3A86FF")

def radio(cr, x, y, s, t):
    u = s / 100
    rrect(cr, x - 70 * u, y - 60 * u, 140 * u, 100 * u, 12 * u, OLIVE2)
    for i in range(3): circle(cr, x - 40 * u + i * 40 * u, y + 10 * u, 10 * u, INK)
    rrect(cr, x - 55 * u, y - 46 * u, 110 * u, 30 * u, 6 * u, C("D8F3DC"))
    line(cr, x - 50 * u + ((t * 60) % 100) * u, y - 44 * u, x - 50 * u + ((t * 60) % 100) * u, y - 18 * u, 3 * u, RED)
    line(cr, x + 50 * u, y - 60 * u, x + 70 * u, y - 140 * u, 3 * u, INK)
    for i in range(3):
        ph = (t * 1.5 + i / 3) % 1
        ring(cr, x + 70 * u, y - 140 * u, 10 * u + ph * 50 * u, 3 * u, INK, 1 - ph, -2.4, -.7)

def rhine_map(cr, t):
    bg(cr, C("A7C957"), C("6A994E"))
    pts = [(560 + 70 * math.sin(i * .45) + 6 * math.sin(t * 2 + i), 150 + i * 70) for i in range(17)]
    polyline(cr, pts, 90, C("4CC9F0")); polyline(cr, pts, 30, C("90E0EF"), .6)
    text(cr, "RHINE", 640, 360, 40, C("1D3557"), .7)

def gun(cr, x, y, ang, s=1.0):
    push(cr, x, y, s, ang); rrect(cr, -30, -18, 60, 36, 10, C("495057")); rrect(cr, 10, -8, 90, 16, 6, C("343A40")); cr.restore()

# ---------- scenes ----------
def g_hook(cr, lt, d, t):
    countryside(cr, t)
    sh = math.sin(t * 40) * 6 * max(0, 1 - lt / .7)
    lift = 8 * math.sin(t * 3)
    tank(cr, 480 + sh, 790 - lift, 250, t)
    for i, x in enumerate([260, 420, 600, 760]):
        soldier(cr, x - 40 + sh, 1115 - lift, 320, t, "smile", i, la=175, la2=0, ra=175, ra2=0)
    frenchman(cr, 90, 1200, 230, t, 0, la=40, ra=150, ra2=-60); bike(cr, 90, 1205, 175, 0)
    pill(cr, 540, 250, "4 MEN. 40 TONS.", 70, YEL, INK, 1 + .05 * math.sin(t * 8), -.03)

def g_strong(cr, lt, d, t):
    countryside(cr, t)
    inf = 1.0 if lt < d * .45 else max(.35, 1 - (lt - d * .45) * .9)
    tank(cr, 440, 1010, 260, t, inf, .6 if lt > d * .4 else .0)
    o = soldier(cr, 880, 1120, 330, t, "smile", 0, ra=150, ra2=-40, look=-1)
    frenchman(cr, 170, 1180, 280, t, 1)
    bubble(cr, 700, 420, 640, 140, "\u201cAMERICANS ARE VERY STRONG\u201d", 38, back((lt - .1) / .25), WHITE, INK, tail=1)
    if lt > d * .45:
        pill(cr, 540, 620, "IT'S RUBBER", 72, RED, WHITE, back((lt - d * .45) / .25), .04)
        for i in range(4):
            ph = (t * 2 + i / 4) % 1; ell(cr, 470 - ph * 120, 890 - ph * 120, 14 + ph * 20, 8 + ph * 12, WHITE, .7 * (1 - ph))

def g_army(cr, lt, d, t):
    bg(cr, C("2B2D42"), C("8D99AE")); rays(cr, 540, 700, t, WHITE, .06)
    pill(cr, 540, 250, "THE GHOST ARMY", 76, YEL, INK, back((lt - .05) / .25), -.03)
    pill(cr, 540, 380, "~1,100 MEN", 54, WHITE, INK, back((lt - .3) / .25), .03)
    painter(cr, 130, 1110, 280, t, 0); painter(cr, 270, 1110, 260, t, 1)
    tank(cr, 500, 800, 170, t, ease((lt - .2) / .5), .3)
    speaker_truck(cr, 620, 1120, 180, t)
    radio(cr, 950, 1070, 130, t)
    for i, lb in enumerate(["ARTISTS", "SOUND", "RADIO"]):
        pill(cr, [200, 590, 950][i], 1175, lb, 42, [PINK, YEL, MINT_][i], INK, back((lt - .6 - i * .25) / .25), (-1) ** i * .04)
MINT_ = C("06D6A0")

def g_rhine(cr, lt, d, t):
    rhine_map(cr, t)
    pill(cr, 540, 230, "MARCH 1945", 66, INK, WHITE, back((lt - .05) / .25), -.03)
    # fake force south (west bank of the map's left side), real crossing north
    for i in range(6):
        k = ease((lt - .2 - i * .08) / .3)
        tank(cr, 200 + (i % 3) * 130, 880 + (i // 3) * 110, 70, t, k, .4)
    pill(cr, 280, 1080, "FAKE: 2 DIVISIONS", 40, YEL, INK, back((lt - .5) / .25), -.03)
    for i in range(3):
        a = math.pi + .25 - .1 * i
        k = ease((lt - d * .35) / .4)
        gun(cr, 870, 820 + i * 80, math.pi + (.35 - .15 * i) * k + (1 - k) * -1.2)
    text(cr, "GERMAN GUNS", 820, 1100, 34, WHITE, min(1, max(0, (lt - d * .35) * 3)), anchor="c")
    k2 = (lt - d * .55) / .5
    if k2 > 0:
        arrow(cr, (240, 480), (800, 420), ease(min(1, k2)), C("1D3557"), 16)
        pill(cr, 330, 560, "REAL CROSSING", 40, WHITE, C("1D3557"), back(k2 / .5), -.02)

def g_result(cr, lt, d, t):
    bg(cr, C("F1E3C2"), C("D4B483"))
    rrect(cr, 190, 330, 700, 780, 20, C("FFF8E7")); rrect(cr, 190, 330, 700, 120, 20, C("C9A66B"))
    text(cr, "TOP SECRET", 540, 410, 60, C("6E4A2F"), anchor="c")
    for i in range(7): rrect(cr, 250, 500 + i * 70, 580 * (.5 + .5 * ((i * 37) % 10) / 10), 26, 8, INK if i % 3 else INK, .7 if i % 2 else .25)
    pill(cr, 540, 230, "LITTLE RESISTANCE", 60, GREEN, INK, back((lt - .05) / .25), -.03)
    stamp(cr, 540, 860, "UNTIL 1996", min(1, max(0, (lt - d * .45) / .2)), RED, -.12)

def g_end(cr, lt, d, t):
    bg(cr, C("3A86FF"), C("8338EC")); rays(cr, 540, 700, t * .6, WHITE, .12)
    pill(cr, 540, 260, "WIN WITH A BLUFF", 72, YEL, INK, back((lt - .05) / .25), -.03)
    k = back((lt - .1) / .3)
    if k > 0:
        push(cr, 430, 960, k)
        tank(cr, 0, 0, 260, t, .85 + .15 * math.sin(t * 3), .5)
        cr.restore()
    o = soldier(cr, 930, 1150, 300, t, "smile", 2, ra=150, ra2=-120, look=-1)
    for i in range(3): ell(cr, 340 - i * 70 + 10 * math.sin(t * 5 + i), 720 - i * 60, 26 - i * 5, 16 - i * 3, WHITE, .5)

BEATS = [
    dict(say="Two Frenchmen watched four American soldiers lift a forty ton tank.", cap="Four soldiers lift a *40-ton* tank.", scene=g_hook),
    dict(say="A soldier shrugged: Americans are very strong. The tank was rubber.", cap="\u201cAmericans are *very strong*.\u201d The tank was *rubber*.", scene=g_strong),
    dict(say="This was the Ghost Army: about eleven hundred artists and sound men faking whole armies.", cap="The *Ghost Army*: 1,100 artists and sound men faking *armies*.", scene=g_army),
    dict(say="In March 1945, they posed as two divisions on the Rhine, drawing German eyes from the real crossing.", cap="March 1945: they posed as *two divisions*, away from the *real crossing*.", scene=g_rhine),
    dict(say="The real crossing met little resistance. And it all stayed classified until 1996.", cap="*Little resistance*. Classified until *1996*.", scene=g_result),
    dict(say="Sometimes the strongest army is the one that isn't there. Send this to your favourite bluffer.", cap="The strongest army *isn't there*. Send this to your favourite *bluffer*.", scene=g_end, hold=0.3),
]

if __name__ == "__main__":
    f = Film("46_ghost_army", BEATS, voice=("af_heart", 1.08, "en-us"))
    if "--stills" in sys.argv: sheet(f)
    else: f.render()
