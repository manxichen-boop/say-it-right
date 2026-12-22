"""Original pixel fighter: every sprite is generated from this file, no source images.

A small 3D mannequin (round shapes on a skeleton) is posed, viewed side-on and
turned into flat-tone pixels. To add a move, add key poses to MOVES and run:
    python3 fighter.py
Axes: x = towards the opponent, y = up, z = towards the viewer. 1 unit = 1 pixel.
"""
import json
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from PIL import Image

W, H, AX, AY = 120, 84, 60, 83      # frame size and the ground point between the feet
COLS = 16
SS = 3                              # samples per pixel side
F = np.float32

# ---- palette: slot name -> tones, dark to light --------------------------
PALETTES = {
    "yellow": dict(line="#2a1a12", body=["#7a4310", "#b9760f", "#efb01c", "#ffd84d", "#fff2a8"]),
    "purple": dict(line="#17122e", body=["#35267a", "#5642ad", "#7f6ce6", "#a99bfb", "#dcd5ff"]),
}
SLOTS = ["none", "line"] + [f"body{i}" for i in range(5)] + [f"gear{i}" for i in range(5)] + ["eye"]
BODY, GEAR, EYE = 2, 7, 12

def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def flat(p):  # one colour all over; add "gear" (5 tones) or "eye" to a palette to colour gloves, shoes or visor
    return [(0, 0, 0), rgb(p["line"])] + [rgb(c) for c in p["body"] + p.get("gear", p["body"])] + [rgb(p.get("eye", p["body"][0]))]

# ---- key poses ------------------------------------------------------------
# hip/chest: yaw (90 = chest to the viewer), lean (towards opponent), side
# L = lead side (far from the viewer), R = rear side (near). Hands are measured from the chest.
GUARD = dict(root=(0, 32, 0), hip=(38, 2, 0), chest=(44, 9, 0), head=(18, 6, 0),
             handL=(16.5, 8, -5), handR=(9.5, 6.5, 5), elbL=(-.2, -1, -.35), elbR=(-.5, -1, .5),
             footL=(10, 0, -4), footR=(-12, 0, 4), heelL=0, heelR=2.5, toeL=12, toeR=42,
             pitchL=0, pitchR=0, kneeL=(0, 0, 0), kneeR=(0, 0, 0),   # pitch: toes up; knee: extra pull on the knee
             spin=0, pivot=(0, 14))                                  # spin: whole body forward, resting on the ground
def P(**k): return {**GUARD, **k}

GUARD_LOW = dict(root=(.6, 30.8, 0), chest=(45, 11, 0), handL=(16.5, 7, -5), handR=(9.5, 5.6, 5))
CROUCH = dict(root=(-2, 19, 0), hip=(30, 25, 0), chest=(30, 52, 0), head=(14, 48, 0), handL=(13, -5, -6), handR=(11, -7, 6), heelR=4,
              pivot=(6, 13))
TUCK = dict(root=(-3, 12, 0), hip=(12, 42, 0), chest=(12, 88, 0), head=(5, 150, 0), handL=(2, -13, -7), handR=(1, -13, 7),
            elbL=(-.6, -.6, -1), elbR=(-.6, -.6, 1), footL=(6, 0, -4), footR=(4, 0, 4), heelL=1, heelR=1, toeL=0, toeR=0, pivot=(6, 13))

# keys: (frame number, pose). ms: how long each frame stays. hit: the frame that lands.
MOVES = {
    "guard": dict(keys=[(0, P()), (3, P(**GUARD_LOW)), (6, P())], ms=[110] * 6),
    "jab": dict(hit=3, keys=[
        (0, P()),
        (1, P(root=(-1.5, 31, 0), chest=(36, 7, 0), handL=(12, 7, -4))),
        (2, P(root=(1.5, 31.3, 0), chest=(58, 9, 0), handL=(21, 8, -4), elbL=(-.2, -1, -.3))),
        (3, P(root=(4, 31, 0), hip=(52, 4, 0), chest=(74, 11, 0), handL=(33, 8, -2), elbL=(0, -1, -.3), handR=(7, 7, 6), heelR=4)),
        (4, P(root=(4.3, 30.8, 0), hip=(52, 4, 0), chest=(76, 12, 0), handL=(33, 7.4, -2), elbL=(0, -1, -.3), handR=(7, 7, 6), heelR=4)),
        (5, P(root=(2, 31.4, 0), chest=(58, 10, 0), handL=(22, 6.5, -4))),
        (6, P())], ms=[50, 50, 40, 70, 60, 60, 60]),
    "hook": dict(hit=6, keys=[
        (0, P()),
        (2, P(root=(-4, 28, 0), hip=(62, -2, 0), chest=(86, 0, 0), head=(20, 4, 0),
              handL=(15, 8, -5), handR=(-13, -3, 7), elbR=(-1, -.3, .3), heelR=0)),
        (4, P(root=(-6, 26, 0), hip=(70, -4, 0), chest=(102, -3, 0), head=(22, 4, 0),
              handL=(15, 8, -5), handR=(-19, -5, 3), elbR=(-.6, .2, .6), heelR=0)),
        (5, P(root=(1, 29, 0), hip=(30, 4, 0), chest=(38, 8, 0), head=(14, 6, 0),
              handL=(10, 7, -6), handR=(6, 3, 18), elbR=(-.8, .3, .6), heelR=4, toeR=20)),
        (6, P(root=(8, 29.5, 0), hip=(-6, 7, 0), chest=(-18, 12, 0), head=(6, 8, 0),
              handL=(4, 7, -8), handR=(19.5, 8, -3), elbR=(-.1, -.12, 1), heelR=5.5, toeR=5, footR=(-8, 0, 4))),
        (7, P(root=(9, 29, 0), hip=(-16, 8, 0), chest=(-42, 14, 0), head=(2, 9, 0),
              handL=(2, 6, -8), handR=(17, 7.5, -10), elbR=(.2, .1, 1), heelR=5.5, toeR=0, footR=(-7, 0, 4))),
        (8, P(root=(9, 28.5, 0), hip=(-18, 8, 0), chest=(-50, 15, 0), head=(2, 9, 0),
              handL=(2, 6, -8), handR=(12, 5, -14), elbR=(.3, -.1, 1), heelR=5.5, toeR=0, footR=(-7, 0, 4))),
        (10, P(root=(3, 31, 0), hip=(16, 4, 0), chest=(8, 11, 0), handL=(10, 7, -6), handR=(13, 5, 3), heelR=4)),
        (11, P())], ms=[70, 80, 80, 90, 150, 40, 70, 60, 90, 80, 80, 80]),
    "straight": dict(hit=5, keys=[
        (0, P()),
        (2, P(root=(-4, 28.5, 0), hip=(56, -3, 0), chest=(74, -3, 0), head=(20, 3, 0),
              handL=(15, 8, -5), handR=(-7, 3, 8), elbR=(-1, -.6, .3), heelR=0)),
        (3, P(root=(-4.5, 28, 0), hip=(58, -3, 0), chest=(78, -4, 0), head=(20, 3, 0),
              handL=(15, 8, -5), handR=(-8.5, 2.5, 8), elbR=(-1, -.6, .3), heelR=0)),
        (4, P(root=(2, 30.5, 0), hip=(12, 4, 0), chest=(8, 12, 0), head=(12, 8, 0),
              handL=(10, 8, -6), handR=(17, 7, 5), elbR=(-.4, -.7, .8), heelR=5, toeR=20)),
        (5, P(root=(6, 30.5, 0), hip=(-8, 8, 0), chest=(-24, 17, 0), head=(6, 10, 0),
              handL=(3, 8, -8), handR=(29.5, 6.5, 0), elbR=(0, -1, .6), heelR=5.5, toeR=5, footR=(-10, 0, 4))),
        (7, P(root=(10, 28.5, 0), hip=(-16, 13, 0), chest=(-40, 29, 0), head=(2, 20, 0),
              handL=(-3, 5, -9), handR=(30, 1, -3), elbR=(0, -1, .6), heelR=6, toeR=2, footR=(-7, 0, 4))),
        (9, P(root=(11, 27, 0), hip=(-18, 16, 0), chest=(-46, 36, 0), head=(2, 26, 0),
              handL=(-5, 3, -9), handR=(26, -7, -5), elbR=(0, -1, .6), heelR=6, toeR=2, footR=(-5, 0, 4))),
        (11, P(root=(6, 29.5, 0), hip=(8, 9, 0), chest=(-4, 20, 0), head=(10, 14, 0),
              handL=(8, 6, -6), handR=(17, 1, 3), elbR=(-.2, -1, .5), heelR=5, toeR=20, footR=(-9, 0, 4))),
        (13, P())], ms=[70, 70, 110, 40, 60, 80, 70, 80, 100, 110, 90, 90, 80, 80]),
    "back": dict(hit=4, keys=[
        (0, P()),
        (1, P(root=(-1, 31, 0), chest=(20, 9, 0), handL=(11, 6, 3), elbL=(.6, -.6, -.4), handR=(7, 0, 7))),
        (2, P(root=(-2, 30, 0), hip=(28, 3, 0), chest=(0, 10, 0), head=(10, 6, 0), handL=(8, 6, 9), elbL=(1, -.1, -.2), handR=(5, -4, 9))),
        (3, P(root=(2, 31, 0), hip=(44, 3, 0), chest=(48, 8, 0), handL=(19, 13, -1), elbL=(.6, -.8, -.3), handR=(3, -2, 9))),
        (4, P(root=(4, 31.3, 0), hip=(56, 2, 0), chest=(80, 5, 0), handL=(31, 11, -6), elbL=(.2, -1, -.2), handR=(-1, 0, 9), heelR=4)),
        (5, P(root=(4, 31, 0), hip=(58, 2, 0), chest=(86, 4, 0), handL=(30, 8, -10), elbL=(.1, -1, -.2), handR=(-2, 0, 9), heelR=4)),
        (7, P(root=(2, 31.5, 0), chest=(60, 7, 0), handL=(20, 6, -7), handR=(5, 4, 7))),
        (8, P())], ms=[40, 50, 60, 40, 90, 80, 70, 70, 70]),
    "kick": dict(hit=4, keys=[
        (0, P()),
        (1, P(root=(3, 30.5, 0), hip=(30, 4, 0), chest=(34, 10, 0), handR=(8, 5, 6), heelR=6, footR=(-10, 0, 4), toeR=20)),
        (2, P(root=(4, 32.5, 0), hip=(4, -8, 0), chest=(14, -4, 0), head=(8, 2, 0), handL=(13, 7, -7), handR=(3, 1, 9),
              footR=(3, 15, 6), heelR=0, toeR=0, pitchR=-30, kneeR=(1, 1.4, .3), footL=(6, 0, -3), toeL=-20)),
        (3, P(root=(3, 33, 0), hip=(-14, -20, 0), chest=(2, -16, 0), head=(4, -4, 0), handL=(11, 5, -8), handR=(-4, -3, 9),
              footR=(26, 32, 4), heelR=0, toeR=0, pitchR=10, kneeR=(.4, 1.6, .3), footL=(6, 0, -3), toeL=-35)),
        (4, P(root=(4, 33.5, 0), hip=(-26, -30, 0), chest=(-8, -27, 0), head=(2, -10, 0), handL=(9, 4, -9), handR=(-9, -7, 8),
              footR=(42, 60, 1), heelR=0, toeR=0, pitchR=42, kneeR=(0, 1.6, .3), footL=(6, 0, -3), toeL=-45)),
        (5, P(root=(4, 33.4, 0), hip=(-28, -30, 0), chest=(-12, -27, 0), head=(2, -10, 0), handL=(9, 3, -9), handR=(-10, -8, 8),
              footR=(42, 57, -1), heelR=0, toeR=0, pitchR=38, kneeR=(0, 1.6, .3), footL=(6, 0, -3), toeL=-45)),
        (6, P(root=(4, 33, 0), hip=(-16, -18, 0), chest=(0, -14, 0), head=(4, -4, 0), handL=(11, 5, -8), handR=(-3, -3, 9),
              footR=(25, 31, 3), heelR=0, toeR=0, pitchR=0, kneeR=(.4, 1.6, .3), footL=(6, 0, -3), toeL=-35)),
        (7, P(root=(4, 32.4, 0), hip=(6, -6, 0), chest=(14, 0, 0), head=(8, 2, 0), handL=(13, 7, -7), handR=(4, 2, 8),
              footR=(3, 14, 6), heelR=0, toeR=0, pitchR=-30, kneeR=(1, 1.4, .3), footL=(7, 0, -3), toeL=-10)),
        (8, P(root=(2, 31, 0), hip=(26, 3, 0), chest=(32, 9, 0), handR=(7, 5, 6), footR=(-9, 1, 4), heelR=5, toeR=24)),
        (10, P())], ms=[50, 60, 70, 40, 100, 90, 70, 80, 80, 70, 70]),
    "roll": dict(keys=[
        (0, P()), (1, P(**CROUCH)), (2, P(**{**TUCK, "spin": 35})), (3, P(**{**TUCK, "spin": 95})), (4, P(**{**TUCK, "spin": 150})),
        (5, P(**{**TUCK, "spin": 205})), (6, P(**{**TUCK, "spin": 260})), (7, P(**{**TUCK, "spin": 315})), (8, P(**{**CROUCH, "spin": 360})),
        (10, P(spin=360)), ], ms=[60, 80, 70, 65, 65, 65, 65, 70, 100, 90, 80]),
    "hurt": dict(keys=[
        (0, P(root=(-1.5, 32, 0), hip=(40, -2, 0), chest=(50, -5, 0), head=(38, -24, 0),
              handL=(16, 5, -5), handR=(9.5, 3.5, 6))),
        (1, P(root=(-3, 31.5, 0), hip=(40, -6, 0), chest=(58, -17, 0), head=(50, -38, 0),
              handL=(15, 1, -6), handR=(9, -1, 7), heelL=0)),
        (2, P(root=(-7, 30.5, 0), hip=(44, -9, 0), chest=(66, -25, 0), head=(62, -52, 0),
              handL=(17, -3, -8), handR=(10, -7, 9), elbL=(0, -1, -.5), footL=(9, 1.5, -4), heelR=0)),
        (3, P(root=(-9, 30, 0), hip=(44, -9, 0), chest=(66, -24, 0), head=(60, -46, 0),
              handL=(16, -6, -8), handR=(8, -11, 8), footL=(8, 1, -4), footR=(-15, 3, 4), heelR=3)),
        (4, P(root=(-11, 29, 0), hip=(42, -2, 0), chest=(60, -8, 0), head=(46, -20, 0),
              handL=(15, -7, -8), handR=(7, -11, 8), footL=(6, 0, -4), heelL=3, footR=(-21, 0, 4), heelR=0)),
        (5, P(root=(-12, 28.5, 0), hip=(40, 5, 0), chest=(52, 12, 0), head=(32, 14, 0),
              handL=(12, -5, -7), handR=(6, -8, 8), footL=(1, 3, -4), heelL=2, footR=(-21, 0, 4), heelR=0)),
        (6, P(root=(-11, 28, 0), hip=(40, 8, 0), chest=(50, 21, 0), head=(28, 30, 0),
              handL=(12, -3, -6), handR=(6, -5, 7), footL=(-1, 0, -4), footR=(-21, 0, 4), heelR=1)),
        (8, P(root=(-5, 30.5, 0), hip=(40, 5, 0), chest=(47, 14, 0), head=(22, 14, 0),
              handL=(15, 4, -5), handR=(8, 2, 6), footL=(6, 1.5, -4), footR=(-19, 0, 4), heelR=4)),
        (10, P())], ms=[50, 50, 80, 80, 80, 90, 120, 80, 80, 80, 80]),
}

def sample(keys, f):
    for (a, A), (b, B) in zip(keys, keys[1:]):
        if a <= f <= b:
            u = (f - a) / (b - a); u = u * u * (3 - 2 * u)
            mix = lambda p, q: p + (q - p) * u
            return {k: tuple(map(mix, A[k], B[k])) if isinstance(A[k], tuple) else mix(A[k], B[k]) for k in A}
    return keys[-1][1]

# ---- skeleton -------------------------------------------------------------
def rot(yaw, lean, side=0):
    y, l, s = np.radians([yaw, lean, side])
    Y = np.array([[np.cos(y), 0, -np.sin(y)], [0, 1, 0], [np.sin(y), 0, np.cos(y)]])
    L = np.array([[np.cos(l), np.sin(l), 0], [-np.sin(l), np.cos(l), 0], [0, 0, 1]])
    S = np.array([[1, 0, 0], [0, np.cos(s), -np.sin(s)], [0, np.sin(s), np.cos(s)]])
    return L @ S @ Y

def ik(a, b, l1, l2, pole):
    a, b, pole = map(np.asarray, (a, b, pole)); d = b - a; n = np.linalg.norm(d)
    if n > (l1 + l2) * .995: d *= (l1 + l2) * .995 / n; n = (l1 + l2) * .995
    b = a + d; u = d / n; x = (l1 * l1 - l2 * l2 + n * n) / (2 * n)
    p = pole - u * (pole @ u); p = p / np.linalg.norm(p)
    return a + u * x + p * np.sqrt(max(0, l1 * l1 - x * x)), b

def build(p):
    """Return groups of shapes. Shapes melt together inside a group, groups overlap."""
    root = np.array(p["root"], float); Rh, Rc, Rn = rot(*p["hip"]), rot(*p["chest"]), rot(*p["head"])
    mid = root + Rh @ [0, 4.5, 0]; chest = mid + Rc @ [0, 9.5, 0]; neck = chest + Rc @ [-.3, 7.6, 0]
    head = neck + Rn @ [1.1, 6.6, 0]
    ball = lambda c, r, R=np.eye(3), m=BODY: ("e", np.asarray(c), np.asarray(r, float), R, m)
    cone = lambda a, b, ra, rb, m=BODY: ("c", np.asarray(a), np.asarray(b), ra, rb, m)
    g = []
    torso = [ball(chest + Rc @ [-.4, .6, 0], (5.2, 6.6, 8), Rc), cone(chest + Rc @ [-.2, -2, 0], mid, 5.6, 4.5),
             ball(root + Rh @ [0, .4, 0], (4.8, 4.2, 6), Rh),
             cone(chest + Rc @ [-.6, 5, 0], neck + Rn @ [.3, 2.5, 0], 3.5, 2.7)]
    for s in (-1, 1):
        torso += [ball(chest + Rc @ [3.1, 1.9, 3.5 * s], (2.7, 3.2, 3.9), Rc),
                  cone(chest + Rc @ [-1, 5.4, 2 * s], chest + Rc @ [-.4, 4.4, 8 * s], 2.6, 2.4)]
        for i in range(2): torso.append(ball(chest + Rc @ [4.1 - .1 * i, -3.6 - 3.1 * i, 1.6 * s], (1.5, 1.5, 1.6), Rc))
    g.append((.9, torso))
    g.append((.8, [ball(head, (5.7, 6.4, 5.2), Rn), ball(head + Rn @ [1.7, -3, 0], (4.0, 3.1, 3.6), Rn),
                   ball(head + Rn @ [3.6, .3, 0], (2.7, 1.25, 4.7), Rn, EYE)]))
    for s, k in ((-1, "L"), (1, "R")):
        sh = chest + Rc @ [-.2, 4, 9 * s]
        el, ha = ik(sh, chest + np.array(p["hand" + k]), 11.5, 11.5, p["elb" + k])
        u = (ha - el) / np.linalg.norm(ha - el)
        g.append((.7, [ball(sh, (4, 4.3, 3.8), Rc), cone(sh, el, 3.4, 2.6), ball((sh * .45 + el * .55), (3.2, 3.2, 3.2)),
                       cone(el, el + u * 4, 2.8, 3.2), cone(el + u * 4, ha - u * 3, 3.2, 2.2)]))
        g.append((.6, [cone(ha - u * 4.6, ha - u * 2.4, 2.8, 2.9, GEAR), ball(ha + u * .8, (4, 3.9, 3.8), m=GEAR)]))
        hp = root + Rh @ [0, 0, 4 * s]; ft = np.array(p["foot" + k], float); hl = p["heel" + k]
        t = np.radians(p["toe" + k]); f0 = np.array([np.cos(t), 0, np.sin(t)])
        pt = np.radians(p["pitch" + k]); fd = f0 * np.cos(pt) + [0, np.sin(pt), 0]; up = np.array([0, np.cos(pt), 0]) - f0 * np.sin(pt)
        an = ft + up * 4.6 + [0, hl, 0] - fd * 2
        kn, an = ik(hp, an, 15.8, 15.8, f0 + np.array([.7, 0, .15 * s]) + p["knee" + k])
        w = (an - kn) / np.linalg.norm(an - kn); fw = kn - (hp + an) / 2; fw = fw - w * (fw @ w); fw = fw / (np.linalg.norm(fw) + 1e-6) * min(1, np.linalg.norm(fw)); back = -fw
        g.append((1, [cone(hp, kn, 5.3, 3.5), ball(hp * .55 + kn * .45 + fw * .9, (4.7, 5, 4.6)), ball(kn, (3.5, 3.5, 3.4)),
                      cone(kn, an, 3.2, 2.3), ball(kn + w * 5 + back * 1.1, (3.5, 4.6, 3.4), rot(0, 0))]))
        toe = an + fd * 7 - up * 2.7 - [0, hl, 0]
        g.append((.8, [cone(an - w * 1.4, an, 2.9, 3, GEAR), cone(an - fd * 1 - up * 2, toe, 2.6, 2, GEAR)]))
    return roll(g, p["spin"], p["pivot"]) if p["spin"] % 360 else g

def roll(groups, deg, pivot):
    """Turn the whole body forward around pivot, then drop it onto the ground."""
    T = rot(0, deg); c = np.array([pivot[0], pivot[1], 0.]); f = lambda q: T @ (q - c) + c
    g = [(k, [("e", f(s[1]), s[2], T @ s[3], s[4]) if s[0] == "e" else ("c", f(s[1]), f(s[2]), *s[3:]) for s in shapes]) for k, shapes in groups]
    low = min(s[1][1] - np.linalg.norm(s[3][1] * s[2]) if s[0] == "e" else min(s[1][1] - s[3], s[2][1] - s[4]) for _, sh in g for s in sh)
    move = np.array([0, -low, 0])
    return [(k, [("e", s[1] + move, *s[2:]) if s[0] == "e" else ("c", s[1] + move, s[2] + move, *s[3:]) for s in sh]) for k, sh in g]

# ---- shapes to pixels -----------------------------------------------------
def dist(q, s):
    if s[0] == "e":
        _, c, r, R, _ = s; v = (q - c.astype(F)) @ R.astype(F)
        a = np.sqrt(((v / r.astype(F)) ** 2).sum(-1)); b = np.sqrt(((v / (r * r).astype(F)) ** 2).sum(-1))
        return a * (a - 1) / np.maximum(b, 1e-4)
    _, a, b, ra, rb, _ = s; ab = (b - a).astype(F); v = q - a.astype(F)
    t = np.clip(v @ ab / F(ab @ ab), 0, 1)
    return np.sqrt(((v - t[:, None] * ab) ** 2).sum(-1)) - (ra + (rb - ra) * t)

def field(q, groups, want=False):
    best = np.full(len(q), 1e9, F); mat = np.zeros(len(q), int); gid = np.zeros(len(q), int)
    for gi, (k, shapes) in enumerate(groups):
        d = np.full(len(q), 1e9, F); near = d.copy(); m = np.zeros(len(q), int)
        for s in shapes:
            e = dist(q, s)
            if want: c = e < near; m[c] = s[-1]; near = np.minimum(near, e)
            h = np.clip(.5 + .5 * (d - e) / k, 0, 1)
            d = np.where(d > 1e8, e, d + (e - d) * h - k * h * (1 - h))
        c = d < best; best = np.where(c, d, best)
        if want: mat[c] = m[c]; gid[c] = gi
    return (best, mat, gid) if want else best

LIGHT = np.array([.38, .78, .5]); LIGHT /= np.linalg.norm(LIGHT)
def render(pose):
    groups = build(pose); n = SS
    px, py = np.meshgrid((np.arange(W * n) + .5) / n - AX, AY - (np.arange(H * n) + .5) / n)
    tilt = np.radians(7); D = np.array([0, -np.sin(tilt), -np.cos(tilt)], F); U = np.array([0, np.cos(tilt), -np.sin(tilt)], F)
    q = (px.ravel()[:, None] * np.array([1, 0, 0], F) + py.ravel()[:, None] * U - D * 40).astype(F)
    t = np.zeros(len(q), F); live = np.arange(len(q)); hit = np.zeros(len(q), bool)
    for _ in range(60):
        d = field(q[live] + t[live, None] * D, groups); done = d < .06; hit[live[done]] = True
        t[live] += np.maximum(d * .8, .03); live = live[~done & (t[live] < 80)]
        if not len(live): break
    ix = np.flatnonzero(hit); s = q[ix] + t[ix, None] * D
    _, mat, gid = field(s, groups, True); e = F(.9)
    N = np.stack([field(s + e * a, groups) - field(s - e * a, groups) for a in np.eye(3, dtype=F)], -1)
    N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-6
    ao = np.clip(field(s + N * 3, groups) / 3, 0, 1)
    v = N @ LIGHT * .8 + ao * .35 - .15
    tone = np.digitize(v, [.0, .33, .72, .93])
    far = np.isin(gid, [2, 3, 4, 5]); tone = np.where(far, np.maximum(tone - 1, 0), tone)   # far limbs sit back
    col = np.where(mat == EYE, EYE, mat + tone)
    C = np.zeros(len(q), int); C[ix] = col; Z = np.full(len(q), 999., F); Z[ix] = t[ix]; G = np.full(len(q), -1); G[ix] = gid
    cells = lambda a: a.reshape(H, n, W, n).swapaxes(1, 2).reshape(H, W, n * n)
    C, Z, G = cells(C), cells(Z), cells(G); out = np.zeros((H, W), int); z = np.full((H, W), 999.); gg = np.full((H, W), -1)
    for y, x in zip(*np.nonzero((C > 0).sum(-1) > n * n // 2)):
        c = C[y, x]; gg[y, x] = Counter(G[y, x][c > 0]).most_common(1)[0][0]; w = G[y, x] == gg[y, x]
        out[y, x] = Counter(c[w]).most_common(1)[0][0]; z[y, x] = np.median(Z[y, x][w])
    return finish(out, z, gg)

NB = ((0, 1), (1, 0), (0, -1), (-1, 0))
def finish(o, z, g):
    for _ in range(2):                                         # smooth bumps and nicks in the silhouette
        full = o > 0
        n = sum(np.roll(full, d, (0, 1)) for d in NB)
        o[full & (n < 2)] = 0
        for y, x in zip(*np.nonzero(~full & (n > 2))):
            a, b = next((a, b) for a, b in NB if full[y + a, x + b]); o[y, x], z[y, x], g[y, x] = o[y + a, x + b], z[y + a, x + b], g[y + a, x + b]
    base = o.copy()
    for y, x in zip(*np.nonzero(base)):                       # drop stray single pixels
        near = [base[y + a, x + b] for a, b in NB if 0 <= y + a < H and 0 <= x + b < W and base[y + a, x + b]]
        if near and base[y, x] != EYE and base[y, x] not in near: o[y, x] = Counter(near).most_common(1)[0][0]
    res = o.copy()
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if o[y, x]:                                        # crease where a nearer limb overlaps
                if any(o[y + a, x + b] and g[y + a, x + b] != g[y, x] and z[y, x] - z[y + a, x + b] > 1.6 for a, b in NB):
                    res[y, x] = 1 if any(z[y, x] - z[y + a, x + b] > 5 for a, b in NB) else (BODY if o[y, x] < GEAR else GEAR)
            elif any(o[y + a, x + b] for a, b in NB): res[y, x] = 1
    return res

def paint(idx, pal):
    im = Image.fromarray(idx.astype(np.uint8), "P"); im.putpalette(sum(map(list, flat(PALETTES[pal])), [])); im.info["transparency"] = 0
    return im

if __name__ == "__main__":
    out = Path(__file__).parent; poses, clips = [], {}
    for name, m in MOVES.items():
        n = len(m["ms"]); assert m["keys"][-1][0] in (n - 1, n), name
        clips[name] = list(range(len(poses), len(poses) + n))
        poses += [sample(m["keys"], i) for i in range(n)]
    with Pool() as pool: frames = pool.map(render, poses)
    rows = -(-len(frames) // COLS); sheet = np.zeros((rows * H, COLS * W), int)
    for i, f in enumerate(frames): sheet[i // COLS * H:i // COLS * H + H, i % COLS * W:i % COLS * W + W] = f
    for pal in PALETTES: paint(sheet, pal).save(out / f"fighter-{pal}.png", transparency=0)
    json.dump(dict(cols=COLS, fw=W, fh=H, x0=4, y0=44, clips=clips, ms={k: m["ms"] for k, m in MOVES.items()},
                   hit={k: m["hit"] for k, m in MOVES.items() if "hit" in m}), open(out / "fighter.json", "w"))
    edge = [i for i, f in enumerate(frames) if f[:, 0].any() or f[:, -1].any() or f[0].any()]
    print(len(frames), "frames", sheet.shape, "touching the frame edge:", edge)
