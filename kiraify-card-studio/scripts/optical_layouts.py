"""Adaptive two-sided plates. All movable pieces are ink on transparent pixels."""

from math import cos, pi, sin, tau

import numpy as np
from card_materials import rgb
from PIL import Image
from sketchbook import Sketch, curve, polar


def mix(a, b, t):
    return "#" + bytes(round(x * (1 - t) + y * t) for x, y in zip(rgb(a), rgb(b))).hex()


def accent(card):
    colour = card.subject["colour"]
    return mix(card.accent, "#" + bytes(colour).hex(), 0.26) if colour else card.accent


def ellipse(s, x, y, r, ink, width=0.5, *, ry=None, start=0, end=360):
    k = s.scale
    h = ry or r
    s.pen.arc(((x - r) * k, (y - h) * k, (x + r) * k, (y + h) * k), start, end, ink, max(1, round(width * k)))


def glint(s, x, y, r, ink):
    s.fill(
        [
            (x, y - r),
            (x + r * 0.16, y - r * 0.14),
            (x + r * 0.74, y),
            (x + r * 0.16, y + r * 0.12),
            (x, y + r),
            (x - r * 0.16, y + r * 0.12),
            (x - r * 0.74, y),
            (x - r * 0.16, y - r * 0.14),
        ],
        ink,
        jitter=0,
    )


def record(s, x, y, radius, label, paper):
    # The silvered sectors follow azimuth. Narrow, dark concentric cuts stay crisp.
    n = round(radius * s.scale)
    v, u = np.ogrid[-n:n, -n:n]
    dist = np.hypot(u, v) / s.scale
    direction = np.arctan2(v, u)
    light = (np.cos(2 * direction + 1.9) * 0.5 + 0.5) ** 7
    groove = np.cos(dist * 5.7) * 0.5 + 0.5
    value = 11 + 18 * groove + light * (22 + 53 * groove) + 14 * (dist % 12 < 0.6)
    ink = np.stack([value, value * 0.95 + 1, value * 1.06 + 5, (dist <= radius) * 255], axis=-1)
    tile = Image.fromarray(ink.astype("uint8"))
    s.im.paste(tile, (round(x * s.scale) - n, round(y * s.scale) - n), tile)
    ellipse(s, x, y, radius - 2, paper, 0.28)
    s.dot(x, y, radius * 0.696, label)
    ellipse(s, x, y, radius * 0.64, paper, 0.68)
    for i in range(60):
        a = i * tau / 60
        s.line(
            [polar(x, y, radius * 0.68, a), polar(x, y, radius * (0.64 if i % 5 == 0 else 0.666), a)],
            paper,
            0.48,
            0,
        )


def sound_press(c, whole, portrait, detail):
    ink, paper, red = c.ink, c.paper, accent(c)
    # Invert the text rail for poses weighted to the left, without reflecting the face.
    left = c.subject["centroid"][0] < 0.48
    x, tx = (88, 202) if left else (252, 16)
    radius = 94 + round(7 * min(1, c.subject["aspect"]))
    c.face("front", paper)
    s = Sketch(c, 52, paper)
    s.fill([(tx, 17), (tx + 118, 17), (tx + 118, 32), (tx, 32)], ink, jitter=0)
    record(s, x, 107, radius, red, paper)
    for i in range(52):
        h = 1 + 11 * (0.45 + 0.55 * cos(i * 0.35) ** 2) * s.rng.random()
        s.line([(tx + 2 + i * 2.25, 173 - h), (tx + 2 + i * 2.25, 173 + h)], red, 1.25, 0)
    s.save("vinyl", grain=4)
    c.text("series", "STEREO   /   33 RPM", tx + 6, 19, 106, 8, paper, 800, 1.4)
    c.text("wordmark", c.word, tx, 38, 118, 32, ink, 900, -0.65)
    c.text("character", c.character, tx + 1, 79, 117, 11, ink, 750, 1)
    c.rect("rule", (tx, 101, 118, 1.2), ink)
    c.text("owner", "@name", tx, 108, 119, 22, ink, 900, 0.5)
    c.text("role", "@title", tx, 138, 118, 8.6, ink, 600, 0.7)
    c.text("track", "SIDE A      01  /  02", tx, 187, 118, 7.4, ink, 650, 1.15)
    r = round(radius * 0.605)
    c.art(portrait, (x - r, 107 - r, 2 * r, 2 * r), circle=True, depth=0.22, paper="#FFE8BE")
    s = Sketch(c, 99)
    for angle in (38, 218):
        for i in range(8):
            ellipse(s, x, 107, radius - 6 - i * 2.4, "#E2DCCE", 0.8, start=angle - i, end=angle + 16 - i)
        glint(s, *polar(x, 107, radius - 12, angle * pi / 180), 10, paper)
    s.save("needle", 0.34, 0)
    c.face("back", paper)
    s = Sketch(c, 87, paper)
    record(s, 270, 111, 80, red, paper)
    for i in range(10):
        s.line([(16 + 17 * i, 48), (25 + 17 * i, 48)], red, 1.55, 0)
    s.save("liner", grain=3)
    c.text("side", "SIDE B   /   TRACKLIST", 17, 19, 163, 10, ink, 800, 1.2)
    c.text("owner", "@name", 16, 59, 165, 27, ink, 900, 0.6)
    c.text("role", "@title", 17, 99, 163, 10, ink, 600, 0.9)
    c.text("description", "@description", 17, 120, 164, 9, ink, 500)
    c.rect("rule", (17, 153, 162, 0.8), ink)
    c.contact_line(17, 166, 162, 14, ink)
    c.art(detail or portrait, (223, 64, 94, 94), circle=True, depth=0.15, pitch=4)
    s = Sketch(c, 24)
    for angle in (115, 295):
        for i in range(12):
            ellipse(s, 270, 111, 60 + i * 1.3, "#E9AC76", 0.74, start=angle + i, end=angle + 31 + i)
    s.save("soundwave", 0.32, 0)


def spectrum(s, x, y, r, ink):
    # Offset, gradually turning ellipses draw an interference ribbon.
    for i in range(92):
        t = i / 91
        a = 0.52 + t * 0.91
        color = mix("#5944bd", "#B893FF", 2 * t) if t < 0.5 else mix("#B893FF", ink, 2 * t - 1)
        arc = [
            (
                x + (r * cos(u) * cos(a) - r * 0.34 * sin(u) * sin(a)) + (t - 0.45) * 0.68 * r,
                y + (r * cos(u) * sin(a) + r * 0.34 * sin(u) * cos(a)) - t * 0.29 * r,
            )
            for u in np.linspace(0, tau, 98)
        ]
        s.line(arc, color, 0.29, 0)
    for _ in range(55):
        s.dot(x + s.rng.uniform(-r, r), y + s.rng.uniform(-r, r), s.rng.uniform(0.15, 0.65), "#ECEBFF")


def prism_stage(c, whole, portrait, detail):
    navy, white, a = c.paper, c.ink, accent(c)
    cx, cy = c.subject["centroid"]
    left = cx > 0.53
    tx, x = (207, 99) if left else (15, 241)
    width = 118
    c.face("front", navy)
    s = Sketch(c, 77, navy)
    spectrum(s, x, 120, 91, a)
    for i in range(23):
        s.line([(tx + 5 * i, 194), (tx + 5 * i, 190 if i % 5 else 185)], a, 0.75, 0)
    s.save("diffract", grain=2)
    c.text("serial", "P R I S M     /    01", tx + 1, 17, width, 7.8, a, 750, 1.15)
    c.text("wordmark", c.word, tx, 40, width, 34, white, 700, -0.8, serif=True)
    c.text("character", c.character, tx + 1, 86, width - 2, 11.5, a, 550, 1.7)
    c.rect("line", (tx + 1, 111, width - 4, 0.48), a)
    c.text("owner", "@name", tx, 122, width, 22, white, 700, 1.1)
    c.text("role", "@title", tx + 1, 154, width - 1, 9, a, 550, 0.95)
    h = 180 if not c.subject["bottomCut"] else 203
    top = 12 if c.subject["bottomCut"] else max(6, min(26, 16 + round(26 * (0.5 - cy))))
    w = 182 if c.subject["aspect"] > 0.76 else 165
    c.art(
        whole,
        (x - w / 2 + round(24 * (0.5 - cx)), top, w, h),
        depth=0.22,
        fit="contain",
        stroke=4,
        paper="#E0D8FF",
    )
    s = Sketch(c, 34)
    for dx, dy, r in [(-71, -45, 11), (57, -65, 6), (64, -45, 3), (-62, 69, 8)]:
        glint(s, x + dx, 106 + dy, r, white)
    for i in range(11):
        t = i / 10
        s.line(
            curve(
                (x - 87, 191 + i * 0.55), (x - 5, 189 - 16 * t), (x + 47, 191 - 31 * t), (x + 90, 114 - 19 * t)
            ),
            mix("#DB86F8", a, t),
            0.76,
            0,
        )
    s.save("light-trail", 0.41, 0)
    c.face("back", navy)
    s = Sketch(c, 91, navy)
    spectrum(s, 254, 119, 76, a)
    s.dot(253, 106, 54, "#483189")
    s.save("spectrum", grain=2)
    c.text("serial", "P R I S M     /    02", 17, 17, 164, 8, a, 750, 1.3)
    c.text("owner", "@name", 16, 45, 150, 27, white, 700, 1.2, serif=True)
    c.text("role", "@title", 17, 86, 147, 10, a, 600, 1.25)
    c.text("description", "@description", 17, 116, 150, 9.2, white, 500)
    c.rect("rule", (17, 150, 146, 0.55), a)
    c.contact_line(17, 165, 151, 14, white)
    c.art(detail or portrait, (205, 58, 96, 96), depth=0.16, circle=True, ink=navy, paper=white)
    s = Sketch(c, 29)
    for k in (0, 1):
        ellipse(s, 253, 106, 56 + k * 4, "#B7B0FF", 0.91)
    glint(s, 211, 64, 12, white)
    glint(s, 301, 143, 10, a)
    s.save("halo", 0.32, 0)


def window(s, y, radius, gold):
    for r, fill in ((radius + 4, "#19483D"), (radius + 2, "#DBB667"), (radius, "#205849")):
        s.dot(107, y, r, fill)
    for n in range(32):
        a = tau * n / 32
        b = a + tau / 32
        s.fill(
            [
                polar(107, y, radius * 0.78, (a + b) / 2),
                polar(107, y, radius - 2, a),
                polar(107, y, radius - 2, b),
            ],
            ("#A5D7B1", "#78BEB4", "#E4CF85", "#699F7F")[n % 4],
            jitter=0,
        )
        s.dot(*polar(107, y, radius * 0.875, (a + b) / 2), 0.85, "#F9E4B4")
    s.dot(107, y, radius * 0.79, "#D9B66C")
    s.dot(107, y, radius * 0.77, "#E0EFC6")
    for x in (22, 192):
        s.line([(x, 22), (x, y - 10)], gold, 0.82, 0)
        glint(s, x, y - 6, 6, gold)


def blossom(s, x, y, r, a):
    for i in range(5):
        t = 0.32 + i * tau / 5
        s.oval(*polar(x, y, r * 0.58, t), r * 0.6, a, "#FFF4D4", 0.43, ry=r * 0.42, a=t, jitter=0.08)
    s.dot(x, y, r * 0.3, "#FDDC70")
    s.dot(x, y, r * 0.105, "#7F4433")


def sprigs(s, y, r, a):
    for d in (-1, 1):
        x = 107 + d * r
        s.line(
            curve((x, y - 8), (x + 9 * d, y + 18), (x, y + 0.6 * r), (107 + d * 0.42 * r, y + 0.87 * r)),
            "#275344",
            1.4,
        )
        for i in range(6):
            sx = x - d * (i * 0.058 * r)
            sy = y + r * (0.06 + 0.128 * i)
            s.leaf(sx, sy, 0.37 * r, 0.16 * r, -pi / 2 - d * 0.76, "#22664F", "#D1BE75")
            s.leaf(sx, sy, 0.33 * r, 0.148 * r, -pi / 2 + d * 0.94, "#509E74", "#FAE8B6")
        blossom(s, x - d * 0.13 * r, y + 0.4 * r, r * 0.2, a)
        blossom(s, x - d * 0.42 * r, y + 0.69 * r, r * 0.117, "#FCF5D7")


def glass_house(c, whole, portrait, detail):
    ink, paper, a = c.ink, c.paper, accent(c)
    gold = "#B68038"
    for back in (False, True):
        c.face("back" if back else "front", paper)
        y = 88 if back else 143
        r = 53 if back else (75 if c.subject["bottomCut"] else 72)
        s = Sketch(c, 31, paper)
        for d in (0, 3):
            s.line(
                [(10 + d, 10 + d), (204 - d, 10 + d), (204 - d, 330 - d), (10 + d, 330 - d), (10 + d, 10 + d)],
                ink,
                0.63,
                0,
            )
        window(s, y, r, gold)
        s.save("window", grain=4)
        if not back:
            c.centered("wordmark", c.word, 17, 22, ink, 650, 0.65, True, 35)
            c.centered("character", c.character, 47, 8, ink, 550, 1.5, True, 38)
            c.centered("owner", "@name", 237, 20, ink, 700, 1.15, True, 28)
            c.centered("role", "@title", 268, 9, ink, 550, 0.95, False, 28)
            c.centered("series", "HORTUS    /    I", 302, 7, ink, 600, 1.4, True)
        else:
            c.centered("owner", "@name", 162, 23, ink, 700, 1.2, True, 28)
            c.centered("role", "@title", 200, 9, ink, 550, 1.4, False, 28)
            c.centered("description", "@description", 227, 8.5, ink, 550, 0.15, True, 26)
            c.contact_line(25, 263, 164, 12, ink, "center")
            c.centered("series", "HORTUS    /    II", 302, 7, ink, 600, 1.4, True)
        c.rect("line", (65, 290, 84, 0.56), gold)
        radius = round(r * 0.75)
        c.art(
            (detail or portrait) if back else portrait,
            (107 - radius, y - radius, 2 * radius, 2 * radius),
            depth=0.16,
            circle=True,
            stroke=5,
            pitch=4,
        )
        s = Sketch(c, 65)
        sprigs(s, y, r, a)
        for deg in (211, 284):
            ellipse(s, 107, y, r + 2, "#FCFAD9", 1.2, start=deg, end=deg + 43)
            glint(s, *polar(107, y, r + 2, deg * pi / 180), 6, "#FFFEE4")
        s.save("petals", 0.34, 1)


def ridge(s, y, amplitude, phase, ink):
    path = [
        (
            x,
            y
            + amplitude
            * (
                sin(phase + x * 0.037)
                + 0.25 * cos(x * 0.11 + phase)
                + 0.08 * sin(x * 0.35)
                + s.rng.uniform(-0.038, 0.038)
            ),
        )
        for x in range(-1, 217)
    ]
    s.fill([*path, (217, 342), (-1, 342)], ink, jitter=0.15)


def lunar_gate(c, whole, portrait, detail):
    ink, paper, a = c.ink, c.paper, accent(c)
    cx = c.subject["centroid"][0]
    c.face("front", paper)
    s = Sketch(c, 74, paper)
    sunx = round(107 + (cx - 0.5) * 42)
    s.dot(sunx, 131, 71, a)
    for _ in range(44):
        x = s.rng.uniform(12, 180)
        y = s.rng.uniform(93, 185)
        s.brush([(x, y), (x + 20, y), (x + s.rng.uniform(28, 53), y)], paper, 0.75)
    for j in range(5):
        ridge(s, 178 + 17 * j, 18 - j * 1.6, j * 2, mix("#D8B499", ink, j / 4))
    for i in range(6):
        x, y = 18 + i * 6, 72 + 7 * sin(2 + i)
        s.line([(x - 3, y - 2), (x, y), (x + 3, y - 1)], ink, 0.67, 0)
    s.save("hills", grain=5)
    c.centered("wordmark", c.word, 12, 21, ink, 650, 2.1, True)
    c.centered("character", c.character, 41, 8.2, ink, 600, 2.4, True)
    c.centered("owner", "@name", 268, 21, paper, 650, 2, True)
    c.centered("role", "@title", 304, 8.5, paper, 500, 1.5, True)
    w = 180 if c.subject["aspect"] > 0.72 else 136
    h = 176 if c.subject["bottomCut"] else 187
    c.art(whole, (107 - w / 2 + round(30 * (0.5 - cx)), 60, w, h), depth=0.22, fit="contain", paper="#FFE4BA")
    s = Sketch(c, 37)
    for d in (-1, 1):
        for i in range(3):
            # Leave a gap over the feet throughout the tilt range.
            s.brush(
                curve(
                    (107 + d * 113, 226 + i * 6),
                    (107 + d * 81, 220 + i * 6),
                    (107 + d * 67, 259 - i * 8),
                    (107 + d * 32, 249 + i * 2),
                ),
                ink,
                5 + i * 2,
            )
    for d in (-1, 1):
        for _ in range(14):
            x = 107 + d * (113 - s.rng.uniform(0, 50))
            y = 248 - s.rng.uniform(0, 16)
            s.leaf(x, y, 18 + s.rng.uniform(0, 37), 2.6, -pi / 2 + s.rng.uniform(-0.6, 0.6), ink)
    s.save("reeds", 0.48, 1)
    c.face("back", ink)
    s = Sketch(c, 63, ink)
    s.dot(107, 91, 57, a)
    ellipse(s, 107, 91, 63, paper, 0.57)
    for _ in range(15):
        x = s.rng.uniform(0, 198)
        y = s.rng.uniform(98, 145)
        s.brush([(x, y), (x + 12, y - 1), (x + 46, y)], paper, 0.57)
    s.save("moon", grain=5)
    c.centered("owner", "@name", 176, 22, paper, 600, 1.2, True)
    c.centered("role", "@title", 210, 9, paper, 500, 1.3, True)
    c.centered("description", "@description", 237, 9.7, paper, 500, 0.3, True)
    c.rect("line", (40, 269, 134, 0.5), paper)
    c.contact_line(17, 285, 180, 12.5, paper, "center")
    c.art(detail or portrait, (56, 40, 102, 102), depth=0.14, circle=True)
    s = Sketch(c, 51)
    for j in range(5):
        s.brush(
            curve((2, 122 + j * 3), (72, 146 + j * 3), (174, 100 + j * 4), (214, 136 + j * 3)),
            "#DBB786",
            1 + j * 0.85,
        )
    s.save("cloud", 0.28, 0)


LAYOUTS = {f.__name__: f for f in (sound_press, prism_stage, glass_house, lunar_gate)}
