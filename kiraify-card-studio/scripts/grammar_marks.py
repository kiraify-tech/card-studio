"""Responsive ornaments composed exclusively of editable V1 shapes and lettering."""

from math import atan2, cos, degrees, hypot, sin, tau

from card_templates import element
from card_text import missing_glyphs
from design_ir import group, node
from grammar_primitives import covered_family, display_text


def mix(a, b, t):
    return 0xFF000000 | sum(round((a >> n & 255) * (1 - t) + (b >> n & 255) * t) << n for n in (0, 8, 16))


class Marks:
    def __init__(self, solver, recipe, density, side):
        self.recipe = recipe
        self.side = side
        self.w, self.h = solver.canvas
        self.vertical = self.w < self.h
        self.theme = solver.theme
        self.density = density
        self.rich = density == "rich"
        self.sparse = density == "sparse"
        self.motif = recipe["motif"]
        self.colors = self.theme["colors"]
        self.ink = self.theme["bodyInk"][side]
        self.paper = self.colors["background" if side == "front" else "reverse"]
        self.accent, self.panel, self.detail = (self.colors[k] for k in ("accent", "panel", "motif"))
        self.name = solver.grammar["decoration"]["motif"]
        self.shapes = []
        self.lettering = []

    def draw(self, kind, box, style, *, angle=0, alpha=1, key=None, text=None):
        target = self.lettering if text is not None else self.shapes
        uid = self.side + "_" + (key or f"{self.motif}_{kind}_{len(target)}")
        data = {} if text is None else {"fallback": text}
        layer = element(
            uid, kind, tuple(round(float(v), 4) for v in box), style, rotation=angle, opacity=alpha, **data
        )
        target.append(node(uid, "decorative_text" if text is not None else "decoration", "art", layer))

    def rect(self, x, y, w, h, c, r=0, angle=0, alpha=1, edge=None, weight=0.7):
        style = {"color": c, "radius": r}
        if edge is not None:
            style.update(strokeWidth=weight, strokeColor=edge)
        self.draw("shape", (x, y, w, h), style, angle=angle, alpha=alpha)

    def disc(self, x, y, r, c, alpha=1, ry=None, angle=0):
        b = ry or r
        self.draw("circle", (x - r, y - b, r * 2, b * 2), {"color": c}, angle=angle, alpha=alpha)

    def ring(self, x, y, r, c, weight=0.6, alpha=1):
        self.rect(x - r, y - r, r * 2, r * 2, 0, r, alpha=alpha, edge=c, weight=weight)

    def line(self, x, y, u, v, c, weight=0.7, alpha=1):
        length = hypot(u - x, v - y)
        if length > 0.01:
            self.rect(
                (x + u - length) / 2,
                (y + v - weight) / 2,
                length,
                weight,
                c,
                angle=degrees(atan2(v - y, u - x)),
                alpha=alpha,
            )

    def star(self, x, y, r, c, n=4, ratio=0.24, angle=0, alpha=1):
        self.draw(
            "polygon",
            (x - r, y - r, r * 2, r * 2),
            {"color": c, "isStar": True, "sides": n, "starRatio": ratio},
            angle=angle,
            alpha=alpha,
        )

    def fade(self, x, y, w, h, colors, r=0, angle=0, alpha=1):
        self.draw(
            "gradient_rect",
            (x, y, w, h),
            {"colors": colors, "radius": r, "begin": "topLeft", "end": "bottomRight"},
            angle=angle,
            alpha=alpha,
        )

    def pattern(self, kind, x, y, w, h, color, step, alpha=0.24, weight=0.55):
        self.draw(
            "pattern_rect",
            (x, y, w, h),
            {"kind": kind, "lineColor": color, "spacing": step, "lineWidth": weight},
            alpha=alpha,
        )

    def label(
        self, key, text, x, y, w, h, color, *, align="left", family="Noto Sans SC", weight=800, alpha=1, angle=0
    ):
        if not text or not text.strip() or min(w, h) < 3:
            return
        family = covered_family(text, family)
        if missing_glyphs(text, family):
            raise ValueError(f"Unsupported lettering in {key}: {text}")
        fitted = display_text(text, (x, y, w, h), {"scale": 0.91}, {"heading": family, "weight": weight})
        if fitted:
            title, style = fitted
            style.update(color=color, align=align)
            self.draw("text", (x, y, w, h), style, key=key, angle=angle, alpha=alpha, text=title)

    def groups(self):
        return [group(self.name, 2, self.shapes), group("display_type", 12, self.lettering)]

    def barcode(self, x, y, w, h, ink):
        widths = (2, 1, 3, 1, 1, 2, 4, 1, 1, 3, 2, 1, 3, 1, 2, 1, 2, 3, 1, 1)
        unit = w / (sum(widths) + len(widths) * 1.45)
        for v in widths:
            self.rect(x, y, v * unit, h, ink)
            x += (v + 1.45) * unit

    def bloom(self, x, y, r, c, core):
        for i in range(5):
            t = i * tau / 5
            self.disc(x + r * 0.55 * cos(t), y + r * 0.55 * sin(t), r * 0.51, c, ry=r * 0.35, angle=degrees(t))
        self.disc(x, y, r * 0.25, core)

    def bow(self, x, y, r, c):
        for s in (-1, 1):
            self.rect(x + s * 0.39 * r - r * 0.15, y, r * 0.30, r * 0.95, c, angle=-s * 24)
            self.disc(x + s * 0.47 * r, y, r * 0.56, c, ry=r * 0.37, angle=-s * 13)
            self.disc(x + s * 0.5 * r, y + 0.04 * r, 0.33 * r, mix(c, self.ink, 0.18), ry=0.14 * r, angle=-s * 13)
        self.disc(x, y, r * 0.3, c)
        self.disc(x, y - 0.04 * r, r * 0.12, self.paper)

    def frame(self, x, y, w, h, c):
        for a in (0, 1):
            for b in (0, 1):
                u, v = x + a * w, y + b * h
                self.line(u, v, u + (-1 if a else 1) * 9, v, c, 1.15)
                self.line(u, v, u, v + (-1 if b else 1) * 9, c, 1.15)

    def record(self, x, y, r):
        dark = 0xFF18161A
        self.disc(x, y, r, dark)
        for i in range(14 if self.rich else 9):
            self.ring(x, y, r * (0.96 - i * 0.042), 0xFF968582, 0.56 if i % 3 else 1, 0.58 if i % 3 else 0.85)
        red = self.accent
        self.disc(x, y, r * 0.39, red)
        self.ring(x, y, r * 0.34, 0xFFFFE8CC, 0.7)
        self.disc(x, y, r * 0.075, 0xFFFFE8CC)
        self.disc(x, y, r * 0.039, dark)

    def orbit(self, x, y, r):
        shine = [0xFF494B94, 0xFFB6E9FF, 0xFFFFFFFF, 0xFF978AEC, 0xFFFDBDEA, 0xFF6261B7]
        self.fade(x - r, y - r * 0.87, 2 * r, 1.74 * r, shine, r, angle=-22)
        self.disc(x, y, 0.94 * r, self.paper, ry=0.79 * r, angle=-22)
        self.fade(
            x - 0.76 * r,
            y - 0.68 * r,
            r * 1.52,
            r * 1.36,
            [0xFFA3EAFA, 0xFFF5E6FD, 0xFFC0AAFA],
            0.67 * r,
            angle=-22,
        )
        for i in range(2 if self.sparse else 4):
            self.rect(
                x - r * (1.06 + i * 0.033),
                y - r * (0.19 + i * 0.046),
                r * (2.12 + i * 0.066),
                r * (0.38 + i * 0.092),
                0,
                r,
                angle=-23,
                edge=self.accent,
                weight=0.65,
                alpha=0.75,
            )
        for a, b, z in [(-0.73, -0.56, 0.12), (0.81, -0.58, 0.075), (0.75, 0.61, 0.16)]:
            self.star(x + a * r, y + b * r, z * r, self.accent)
            self.star(x + a * r, y + b * r, z * r * 0.61, 0xFFFFFFFF)

    def peaks(self, x, y, r, depth, *, span=None):
        self.disc(x, y - 0.18 * r, 0.56 * r, self.accent)
        for i in range(5):
            self.rect(
                x - 0.79 * r + i * 0.035 * r, y + (0.01 + i * 0.046) * r, r * (1.54 - i * 0.075), 0.6, self.paper
            )
        # Free polygons keep the peaks registered across native, web and portable renderers.
        ridges = [
            (
                0.19,
                [
                    (0, 0.34),
                    (0.06, 0.27),
                    (0.12, 0.29),
                    (0.23, 0.09),
                    (0.29, 0.17),
                    (0.31, 0.15),
                    (0.57, 0.42),
                    (0.79, 0.11),
                    (0.83, 0.15),
                    (0.86, 0.12),
                    (1, 0.27),
                ],
            ),
            (
                0.33,
                [
                    (0, 0.43),
                    (0.13, 0.32),
                    (0.21, 0.38),
                    (0.27, 0.35),
                    (0.5, 0.61),
                    (0.69, 0.39),
                    (0.73, 0.41),
                    (0.88, 0.25),
                    (1, 0.32),
                ],
            ),
            (
                0.49,
                [
                    (0, 0.55),
                    (0.06, 0.51),
                    (0.22, 0.69),
                    (0.31, 0.63),
                    (0.5, 0.77),
                    (0.65, 0.61),
                    (0.74, 0.65),
                    (0.92, 0.47),
                    (1, 0.44),
                ],
            ),
            (
                0.65,
                [
                    (0, 0.72),
                    (0.07, 0.69),
                    (0.29, 0.86),
                    (0.44, 0.83),
                    (0.56, 0.88),
                    (0.68, 0.79),
                    (0.78, 0.81),
                    (0.96, 0.61),
                    (1, 0.6),
                ],
            ),
        ]
        half = span / 2 if span else r
        for tone, contour in ridges:
            vertices = [list(pt) for pt in contour] + [[1, 1], [0, 1]]
            self.draw(
                "polygon", (x - half, y, 2 * half, depth), {"color": mix(self.paper, self.ink, tone), "points": vertices}
            )
        for j in range(3):
            self.rect(
                x - r * 0.86, y + depth * (0.44 + j * 0.021), r * (0.55 - j * 0.13), 0.54, self.paper, alpha=0.64
            )
        if not self.sparse:
            for i in range(3):
                bx = x + r * (i * 0.14 - 0.68)
                by = y - r * (0.45 + 0.1 * sin(i * 2))
                self.line(bx - 4, by - 2, bx, by, self.ink, 0.66)
                self.line(bx, by, bx + 3, by - 1.8, self.ink, 0.66)

    def fan(self, x, y, r):
        for i in range(13 if self.rich else 9):
            count = 13 if self.rich else 9
            t = i / (count - 1)
            a = t * 1.7 - 0.85
            c = mix(0xFF69EAFF, 0xFF8869FF, 2 * t) if t <= 0.5 else mix(0xFF8869FF, 0xFFFF80BC, 2 * t - 1)
            self.fade(
                x + sin(a) * r * 0.64 - r * 0.117,
                y - cos(a) * r * 0.78,
                r * 0.234,
                1.64 * r,
                [c, 0x1A6752EB, 0x12FFEAFF],
                angle=degrees(a),
                alpha=0.76,
            )
        for i in range(5):
            self.star(
                x + sin(4 * i) * 0.84 * r, y + cos(3 * i) * 0.54 * r, (0.042 + 0.04 * (i % 2)) * r, 0xFFEDFBFF
            )

    def rays(self, x, y, r):
        for i in range(28 if self.rich else 16):
            t = tau * i / (28 if self.rich else 16)
            self.line(
                x + 0.38 * r * cos(t),
                y + 0.38 * r * sin(t),
                x + r * cos(t),
                y + r * sin(t),
                self.detail,
                1 if i % 3 else 2.5,
                0.55,
            )
        for j in range(3):
            self.ring(x, y, (0.69 + 0.05 * j) * r, self.accent, 0.6 if j else 1.6, 0.85)
        for a, b, size in [(-0.68, -0.63, 9), (0.67, 0.56, 7), (0.78, -0.41, 5), (-0.79, 0.36, 5)]:
            self.star(x + a * r, y + b * r, size, self.accent)

    def window(self, x, y, w, h, c, fill, bar):
        self.rect(x + 3, y + 4, w, h, c, 3)
        self.rect(x, y, w, h, fill, 3, edge=c, weight=1.1)
        self.rect(x + 1.4, y + 1.5, w - 2.8, bar, self.accent, 1)
        for j in range(3):
            self.disc(x + 6 + j * 5, y + 1 + bar / 2, 1.36, c)
        self.line(x + w - 10, y + bar * 0.36, x + w - 6, y + bar * 0.78, c, 1.2)
        self.line(x + w - 10, y + bar * 0.78, x + w - 6, y + bar * 0.36, c, 1.2)

    def sprigs(self, x, y, r):
        for s in (-1, 1):
            for j in range(6):
                t = 0.12 + j * 0.34
                u = x + s * r * 0.87 * cos(t)
                v = y + r * 0.84 * sin(t)
                self.disc(
                    u, v, r * 0.165, self.ink if j % 2 else self.detail, ry=r * 0.069, angle=s * (j * 26 - 57)
                )
            self.bloom(x + s * 0.75 * r, y + 0.52 * r, r * 0.143, self.accent, 0xFFF1CC72)
            self.bloom(x + s * 0.51 * r, y + 0.75 * r, r * 0.09, 0xFFF6DEB2, self.accent)

    def warp(self, x, y, r):
        n = 11 if self.rich else 7
        for i in range(n):
            w = r * (1.72 - 0.068 * i)
            h = r * (1.03 + 0.043 * i)
            self.rect(
                x - w / 2, y - h / 2, w, h, 0, min(w, h) * 0.48, angle=-36 + i * 6, edge=self.ink, weight=1.21
            )
        self.star(x + 0.65 * r, y - 0.7 * r, 0.22 * r, self.ink, 13, 0.63)

    def art(self, box, word, *, bounded=False, lettering=True):
        x, y, w, h = box
        u, v = x + w / 2, y + h / 2
        r = min(w, h) / 2
        k = self.motif
        a, p, i, b, d = self.accent, self.panel, self.ink, self.paper, self.detail
        if k == "portrait":
            self.pattern("dots", x, y, w, h, i, 4, 0.23, 0.95)
            self.disc(u, v, r * 0.88, a)
            if lettering:
                self.label(
                    "bill", word, x - 2, y + 0.08 * h, w + 4, h * 0.67, i, weight=900, align="center", alpha=0.81
                )
            self.star(x + 0.18 * w, y + 0.21 * h, r * 0.19, i, 10, 0.74)
        elif k == "folio":
            self.rect(x + w * 0.08, y + 0.067 * h, 0.84 * w, h * 0.933, p)
            self.disc(u, v - 0.07 * r, 0.73 * r, mix(p, b, 0.51))
            self.rect(x + 0.12 * w, y + 0.11 * h, 0.76 * w, 0.76 * h, 0, edge=i, weight=0.52)
            self.disc(x + w * 0.835, y + 0.135 * h, 9, a)
        elif k == "lace":
            self.disc(u, v, 0.98 * r, self.accent)
            self.disc(u, v, 0.96 * r, self.panel)
            self.disc(u, v, 0.79 * r, b)
            for j in range(30 if not self.sparse else 14):
                t = tau * j / (30 if not self.sparse else 14)
                self.disc(u + 0.88 * r * cos(t), v + 0.88 * r * sin(t), 0.05 * r, b)
            self.bow(u + 0.72 * r, v - 0.65 * r, r * 0.22, a)
            self.star(u - 0.73 * r, v - 0.56 * r, 8, a)
        elif k == "marquee":
            self.fade(x + 0.28 * w, y, w * 0.45, h, [0x0052356F, self.panel, 0x004B3276], angle=14)
            self.rays(u, v, 0.99 * r)
            self.disc(u, v, 0.64 * r, p, 0.92)
            for j in range(3):
                self.rect(x + 0.11 * w + j * 6, y + h - 16 - j * 5, w * 0.8 - j * 12, 1.2, a, alpha=0.63)
        elif k == "journal":
            self.pattern("grid", x, y, w, h, d, 10, 0.35)
            self.rect(x + 0.08 * w, y + 0.1 * h, w * 0.88, h * 0.81, d, angle=6)
            self.rect(x + 0.074 * w, y + 0.09 * h, w * 0.86, h * 0.83, 0xFFFFFFF5, angle=-6)
            self.rect(x + 0.13 * w, y + 0.14 * h, w * 0.75, h * 0.64, 0xFFCDB393, angle=-6)
            self.rect(u - 0.21 * w, y + 0.045 * h, w * 0.42, 0.09 * h, a, angle=-10, alpha=0.72)
            self.pattern("diagonal", u - 0.21 * w, y + 0.047 * h, w * 0.42, 0.08 * h, 0xFFF7E8C5, 5, 0.64)
            self.bloom(u + 0.39 * w, v + 0.28 * h, 12, a, b)
        elif k == "duet":
            self.disc(u - r * 0.32, v, r * 0.76, p)
            self.disc(u + r * 0.32, v, r * 0.76, self.colors["otherPanel"], 0.82)
            for offset in (-0.32, 0.32):
                self.ring(u + offset * r, v, r * 0.69, b, 0.9)
            self.star(u - r * 0.73, v - r * 0.69, r * 0.1, a)
            self.star(u + r * 0.73, v + r * 0.69, r * 0.1, a)
        elif k == "orbit":
            self.orbit(u, v, r * 0.91)
        elif k == "window":
            self.rect(x + 0.07 * w, y + 0.14 * h, w * 0.86, h * 0.74, d, 5, angle=9)
            self.rect(x + 0.085 * w, y + 0.115 * h, w * 0.83, h * 0.8, a, 5, angle=-8)
            self.window(x + 0.064 * w, y + 0.09 * h, 0.83 * w, 0.8 * h, 0xFF1D1532, 0xFFFFDC6A, 10)
            self.pattern("checker", x + 0.1 * w, y + 0.165 * h, w * 0.755, h * 0.67, 0xFFFFFAEA, 8, 0.59)
            self.star(x + w * 0.82, y + 0.22 * h, 16, self.paper, 9, 0.72)
            self.star(x + w * 0.82, y + 0.22 * h, 12, self.detail, 9, 0.72)
        elif k == "scope":
            self.rect(x + 0.055 * w, y + 0.07 * h, 0.89 * w, h * 0.87, p)
            self.pattern("grid", x + 0.055 * w, y + 0.07 * h, 0.89 * w, h * 0.87, a, 11, 0.25)
            self.frame(x + 0.055 * w, y + 0.07 * h, 0.89 * w, h * 0.87, a)
            self.ring(u, v, 0.70 * r, a, 0.54)
            self.ring(u, v, 0.65 * r, 0xFFEDFBFB, 0.58, 0.68)
            self.rect(x + 0.04 * w, v, w * 0.92, 0.65, a)
            self.rect(u, y + 0.05 * h, 0.65, h * 0.91, a)
            for j in range(9):
                self.rect(x + w * 0.91, v + 7 * j, 2 if j % 3 else 4, 0.56, a)
        elif k == "warp":
            self.pattern("dots", x, y, w, h, i, 4, 0.32, 0.7)
            self.warp(u, v, r * 0.94)
        elif k == "vinyl":
            self.rect(x, y, w, h, a)
            self.record(u, v, r * 0.96)
            self.star(u - r * 0.68, v - r * 0.55, 12, b)
        elif k == "refraction":
            self.fan(u, v, r * 0.94)
            for j in range(5):
                self.rect(x + w * 0.05, y + h * (0.84 + j * 0.018), w * 0.9, 0.73, mix(a, d, j / 4), angle=-9)
        elif k == "garden":
            self.rect(x + w * 0.06, y + h * 0.045, w * 0.88, h * 0.94, i, min(r * 0.76, 0.36 * w))
            self.rect(
                x + w * 0.09,
                y + h * 0.08,
                w * 0.82,
                h * 0.88,
                p,
                min(0.33 * w, 0.69 * r),
                edge=0xFFFFCB75,
                weight=1.6,
            )
            self.disc(u, v - r * 0.06, 0.61 * r, 0xFFFFDF9A)
            self.sprigs(u, v, 0.99 * r)
        elif k == "landscape":
            self.peaks(u, y + 0.39 * h, r, h * 0.61 if bounded else self.h - y - 0.39 * h)

    def echo(self, box, word):
        x, y, w, h = box
        u, v = x + w / 2, y + h / 2
        r = min(w, h) / 2
        k = self.motif
        a, p, i, b, d = self.accent, self.panel, self.ink, self.paper, self.detail
        if k == "portrait":
            self.disc(u, v, r, a)
            self.label("monogram", word, x + 2, y + h * 0.17, w - 4, h * 0.6, b, weight=900, align="center")
            self.star(x + w * 0.83, y + 0.21 * h, r * 0.19, 0xFFFA4B32, 12, 0.74)
        elif k == "folio":
            self.rect(x, y, w, h, p)
            self.disc(u, v, r * 0.85, a)
            for j in range(4):
                self.rect(x + w * 0.06, v + h * (0.1 + j * 0.056), w * (0.88 - 0.07 * j), 0.78, p)
            self.star(u + 0.45 * r, v - 0.36 * r, 0.22 * r, b)
        elif k == "lace":
            self.bow(u, v, 0.8 * r, a)
        elif k == "marquee":
            self.rays(u, v, r)
            self.star(u, v, r * 0.59, a, 5, 0.48, 180)
        elif k == "journal":
            self.rect(x, y, w, h, 0xFFFFFDF1, angle=6, edge=d)
            self.rect(x + 0.08 * w, y + 0.08 * h, w * 0.84, h * 0.8, 0xFFDAC5AA, angle=6)
            self.bloom(u, v, r * 0.72, a, b)
            self.rect(u - 0.22 * w, y - 0.05 * h, w * 0.44, h * 0.18, d, angle=-6, alpha=0.88)
        elif k == "duet":
            self.disc(u - r * 0.37, v, r * 0.62, p)
            self.disc(u + r * 0.37, v, r * 0.62, self.colors["otherPanel"])
            self.label("join", "&", x, y + 0.17 * h, w, h * 0.66, i, align="center", family="Noto Serif SC")
        elif k == "orbit":
            self.orbit(u, v, r * 0.92)
            self.star(u, v, r * 0.38, i)
        elif k == "window":
            for j in range(3):
                self.star(
                    u + (j - 1) * 0.6 * r, v + sin(j * 3.7) * r * 0.25, 0.35 * r, [a, d, 0xFFFFEC72][j], 4, 0.43
                )
        elif k == "scope":
            self.pattern("grid", x, y, w, h, a, 6, 0.34)
            self.frame(x, y, w, h, a)
            self.ring(u, v, r * 0.76, a)
            self.ring(u, v, r * 0.56, a)
            self.star(u, v, r * 0.49, a)
        elif k == "warp":
            self.warp(u, v, r * 0.85)
        elif k == "vinyl":
            self.record(u, v, r)
        elif k == "refraction":
            self.fan(u, v, r * 0.9)
        elif k == "garden":
            self.bloom(u, v - 0.1 * r, r * 0.71, 0xFFF4B159, 0xFF994526)
            self.sprigs(u, v, 0.79 * r)
        elif k == "landscape":
            self.peaks(u, v - 0.22 * r, 0.85 * r, 1.08 * r)
