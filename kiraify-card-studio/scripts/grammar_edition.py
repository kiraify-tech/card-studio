"""Art-directed candidates. The existing solver audits these alongside the flexible layouts."""

from card_layout import prepare_qr
from card_templates import element
from constraint_solver import NoFit, picture, text_stack
from design_ir import group, node
from grammar_marks import Marks, mix


class Edition:
    def __init__(self, solver, recipe, density):
        self.s = solver
        self.recipe = recipe
        self.density = density

    def scene(self, m, subjects, info, qr=None):
        layers = m.groups()
        layers.extend([group("subjects", 20, subjects), group("information", 30, info)])
        if qr:
            layers.append(group("scan", 40, [node(qr["id"], "qr", "canvas.bottomRight", qr)]))
        return {"canvas": self.s.canvas, "backgroundColor": m.paper, "groups": layers, "edition": m.motif}

    def identity(self, m, fields, frame, align, stack=0.5):
        # Measure every profile string using the same portable fonts as the compiler.
        theme = dict(m.theme)
        theme["visual"] = dict(theme["visual"], gap=4)
        theme["size"] = min(31, theme["size"]) if m.side == "front" else min(23, theme["size"])
        if m.motif == "duet":
            theme["size"] = 22
        return text_stack(m.side, fields, frame, align, stack, theme)

    def display(self, m, frame, align, reverse=False, *, angle=0):
        if m.sparse and not self.recipe.get("custom_masthead"):
            return
        k = m.motif
        serif = k in ("journal", "garden", "duet", "folio", "landscape", "refraction", "vinyl")
        family = "Noto Serif SC" if serif else "ChillRoundF" if k in ("orbit", "lace") else "Noto Sans SC"
        color = (
            m.accent if k in ("marquee", "orbit", "scope", "folio", "landscape", "lace", "refraction") else m.ink
        )
        if reverse:
            color = m.ink
        m.label(
            "masthead",
            self.recipe["masthead"],
            *frame,
            color,
            align=align,
            family=family,
            weight=650 if serif else 900,
            angle=angle,
        )

    def pair(self, m, people, bottom, fields, adjustment, scale):
        w, h = m.w, m.h
        # Landscape pairs share a header and independent arches. Portrait
        # pairs alternate two inset frames with their own aligned lower edges.
        subjects = []
        if m.vertical and self.s.subject_anchor != "bottom":
            text = (15, 136, w - 30, 68)
            head = (124, 48, 80, 36)
            m.line(13, 132, w - 13, 132, m.ink, 0.65)
            m.line(13, 208, w - 13, 208, m.ink, 0.65)
            corners = [(10, 8), (w - 125, 216)]
            for j, (x, y) in enumerate(corners):
                col = m.panel if not j else m.colors["otherPanel"]
                m.rect(x, y, 115, 115, col, 6)
                m.ring(x + 57.5, y + 57.5, 49, m.paper, 0.82)
                m.star(x + 12, y + 16, 7, m.ink)
                subjects.append(picture("front", people[j], (x + 2, y + 2, 111, 113), scale, 0.5, False, 1))
            m.label("ampersand", "&", 10, 237, 70, 64, m.accent, align="center", family="Noto Serif SC")
            for x, y in [(162, 98), (43, 225), (41, 311), (164, 32)]:
                m.star(x, y, 4.7, m.accent)
        else:
            if m.vertical:
                head = (16, 20, w - 32, 34)
                text = (12, 68, w - 24, 80)
                pw = w * (0.43 + adjustment * 0.5)
                top = h - 1.65 * pw
                m.label(
                    "ampersand", "&", w * 0.38, 151, w * 0.24, 29, m.accent, align="center", family="Noto Serif SC"
                )
            else:
                text = (w * 0.19, 34, w * 0.62, 47)
                head = (w * 0.30, 4, w * 0.4, 27)
                pw = w * (0.38 + adjustment * 0.6)
                top = 82
                m.label(
                    "ampersand",
                    "&",
                    w * 0.42,
                    h * 0.51,
                    w * 0.16,
                    42,
                    m.accent,
                    align="center",
                    family="Noto Serif SC",
                )
                for x in (w * 0.12, w * 0.88):
                    m.star(x, 30, 8, m.accent)
                    m.star(x, 47, 3, m.accent)
            for j, person in enumerate(people):
                x = 6 if not j else w - pw - 6
                col = m.panel if not j else m.colors["otherPanel"]
                m.rect(x, top, pw, h - top, col, pw / 2)
                m.rect(x, top + pw / 2, pw, h - top - pw / 2, col)
                m.ring(x + pw / 2, top + pw / 2, pw * 0.44, m.paper, 1)
                frame = (x + 3, top + 6, pw - 6, h - top - 6)
                subjects.append(picture("front", person, frame, scale, 0.5, bottom, 0.88))
        self.display(m, head, "center")
        info, fit = self.identity(m, fields, text, "center")
        return subjects, info, fit

    def front(self, adjustment, scale):
        s = self.s
        people = [s.art[k] for k in ("hero", "partner") if k in s.art]
        pair = self.recipe["side"] == "pair"
        if len(people) != (2 if pair else 1):
            raise NoFit("composition requires a different number of subjects")
        m = Marks(s, self.recipe, self.density, "front")
        h = m.h
        bottom = s.subject_anchor == "bottom" or (
            s.subject_anchor == "auto" and any(a["bottomCut"] for a in people)
        )
        values = dict(s.profile, character=s.word if s.word != s.profile["name"] else None)
        fields = [(k, values[k]) for k in s.grammar["content"]["frontFields"] if (values.get(k) or "").strip()]
        if pair:
            subjects, info, fit = self.pair(m, people, bottom, fields, adjustment, scale)
        else:
            art, info, fit = self.front_grid(m, people[0], bottom, fields, adjustment)
            x, y, pw, ph = art
            inset = 0.1 if m.motif in ("journal", "vinyl", "garden") else 0.06 if m.motif == "scope" else 0.038
            # Respond to asymmetric poses without reflecting a hand, gaze or signature.
            cx = people[0]["analysis"].get("alphaCentroid", (0.5, 0.5))[0]
            inset_x = pw * inset
            top = y + ph * (0.095 if m.motif in ("garden", "scope", "journal", "folio") else 0.048)
            end = h if bottom else y + ph * (0.9 if m.motif in ("scope", "journal", "vinyl") else 0.956)
            frame = (x + inset_x, top, pw - 2 * inset_x, end - top)
            subjects = [
                picture("front", people[0], frame, scale, max(0.24, min(0.76, 1.5 - 2 * cx)), bottom, 0.55)
            ]
        scene = self.scene(m, subjects, info)
        metrics, score = s.front_metrics(subjects, info, fit)
        scene["compositionReview"] = metrics
        return scene, score

    def front_grid(self, m, person, bottom, fields, delta):
        k = m.motif
        w, h = m.w, m.h
        align = self.recipe["align"]
        word = self.s.word
        a, i, b, d = m.accent, m.ink, m.paper, m.detail
        left = self.recipe["side"] == "left"
        # A long figure can occupy almost the whole height of a scroll.
        # Keep its inscription on the free side, away from the sleeves.
        iw, ih = person["analysis"]["size"]
        if k == "landscape" and m.vertical and iw / ih < 0.56:
            share = 0.60 + delta
            art = (w * (1 - share), 12, w * share, h - 21)
            m.art(art, word)
            tw = art[0] - 17
            self.display(m, (12, 31, tw, 40), "left")
            m.rect(13, 79, 11, 19, a, 1)
            m.line(13, 113, tw, 113, i, 0.56)
            m.line(14, h - 48, tw, h - 48, a, 0.75)
            info, fit = self.identity(m, fields, (13, 119, tw, 93), "left")
            return art, info, fit
        if not m.vertical:
            share = self.recipe["share"] + delta
            if iw / ih < 0.64 and k != "landscape":
                share -= 0.065
            aw = round(w * share)
            art = (0 if left else w - aw, 0, aw, h)
            x = aw + 10 if left else 16
            tw = w - aw - 26
            title = (x, 30, tw, 46)
            text = (x, 90, tw, 82)
            foot = 187
        else:
            # Portrait compositions vertically stack full illustrations; cut edges go to the bottom.
            band = round(h * (0.33 - delta))
            if not bottom and k in ("portrait", "marquee", "orbit", "vinyl", "refraction", "journal"):
                art = (0, 0, w, h - band)
                sy = h - band
            else:
                art = (0, band, w, h - band)
                sy = 0
            x, tw = 15, w - 30
            title = (x, sy + 11, tw, 29)
            text = (x, sy + 42, tw, band - 51)
            align = "center" if k not in ("scope", "warp", "folio") else "left"
            foot = None
        m.art(art, word)
        if not m.vertical:
            if k == "scope":
                m.pattern("grid", x, 19, tw, 57, a, 7, 0.14)
                m.frame(x, 19, tw, 57, a)
                title = (x + 7, 31, tw - 14, 27)
            if k == "journal":
                m.rect(x - 1, 35, tw, 30, mix(b, d, 0.24), angle=-4)
            if k == "window":
                m.rect(x, 24, tw, 52, d, 5, angle=-4)
                m.rect(x - 2, 22, tw, 52, b, 4, edge=m.accent, weight=1.5)
                title = (x + 6, 25, tw - 13, 42)
            if k == "lace":
                for j in range(9):
                    m.disc(x + tw * j / 8, 18, 1.65, a)
                m.bow(x + tw / 2, 184, 10, a)
            elif k == "garden":
                m.bloom(x + tw / 2, 183, 9, a, m.ink)
            elif k == "landscape":
                m.rect(x + tw - 22, 38, 13, 22, a, 1.6)
                m.line(x, 81, x + tw * 0.62, 81, i, 0.45)
                title = (x, 27, tw - 23, 45)
                text = (x, 90, tw, 77)
            elif k == "folio":
                m.rect(x, 16, tw, 2.1, i)
                m.rect(x, 21, tw, 0.6, i)
                title = (x, 31, tw, 48)
                m.line(x, 84, x + tw, 84, i, 0.68)
            elif k == "marquee":
                for j in range(13):
                    m.disc(x + tw * j / 12, 22, 1.1, a)
                    m.disc(x + tw * j / 12, 81, 1.1, a)
            elif k == "portrait":
                m.rect(x, 20, tw, 50, i)
                m.label("press", self.recipe["masthead"], x + 4, 27, tw - 8, 34, a, align="center", weight=900)
                title = None
            elif k not in ("window", "scope"):
                m.line(x, 79, x + tw, 79, i, 0.88)
            if not m.sparse and k not in ("lace", "garden"):
                if k in ("portrait", "warp", "scope", "window"):
                    m.barcode(x, foot - 10, tw * 0.59, 15, i)
                    m.star(x + tw - 8, foot - 3, 7, a if k != "window" else d, 4, 0.36)
                elif k == "vinyl":
                    for j in range(32):
                        t = (j * 13 % 17) * 0.73
                        m.rect(x + j * tw / 32, foot - 4 - t / 2, 1.8, t + 2, i)
                elif k == "journal":
                    for j in range(12):
                        m.rect(x + j * tw / 12, foot - 6, tw / 18, 0.9, a)
                    m.bloom(x + tw - 10, foot - 7, 9, a, b)
                else:
                    m.line(x, foot - 3, x + tw - 20, foot - 3, i, 0.67)
                    m.star(x + tw - 7, foot - 3, 6, a)
        else:
            if k == "scope":
                m.frame(x, sy + 13, tw, band - 22, a)
                title = (x + 11, sy + 17, tw - 23, 22)
                text = (x + 11, sy + 42, tw - 22, band - 58)
                for j in range(12):
                    m.rect(w - 62 + j * 3.1, sy + 21, 1.25, 8 if j % 2 else 13, a)
            elif k == "folio":
                m.rect(x, sy + 11, tw, 1.6, i)
                m.rect(x, sy + 15, tw, 0.6, i)
                m.disc(w - 34, sy + 47, 16, a)
                title = (x, sy + 20, tw - 47, 29)
                text = (x, sy + 52, tw, band - 59)
            elif k == "window":
                m.window(x, sy + 13, tw, band - 19, 0xFF100827, b, 12)
                title = (x + 9, sy + 39, tw * 0.41, 39)
                text = (x + tw * 0.47, sy + 33, tw * 0.5, band - 46)
            elif k in ("portrait", "warp"):
                m.barcode(x + tw - 39, sy + 17, 37, 15, i)
                title = (title[0], title[1], tw - 51, title[3])
                align = "left"
            else:
                for start in (x, x + tw * 0.79):
                    m.rect(start, sy + 26, tw * 0.21, 0.7, a)
                title = (x + tw * 0.22, sy + 10, tw * 0.56, 29)
        if title:
            self.display(m, title, align)
        info, fit = self.identity(m, fields, text, align)
        return art, info, fit

    def back(self, fields, qr_binding):
        s = self.s
        m = Marks(s, self.recipe, self.density, "back")
        w, h = m.w, m.h
        flow = self.recipe["reverse"]
        b, i = m.paper, m.ink
        # Give the actual contact values a separate stack. Long copy can
        # always compete with the standard full-width layouts.
        identity = [v for v in fields if v[0] in ("name", "character", "title", "company")]
        details = [v for v in fields if v not in identity]
        align = "center" if flow == "center" else "left"
        qr = None
        if qr_binding:
            qr = element(
                "back_qr",
                "qr",
                (0, 0, 1, 1),
                {"color": 0xFF000000, "backgroundColor": 0xFFFFFFFF, "radius": 0},
                binding=qr_binding,
                hideWhenEmpty=True,
            )
            prepare_qr(qr, s.profile[qr_binding], w, "compact")

        def badge(x, y, size):
            if qr:
                if qr["w"] > size + 1:
                    raise NoFit("scan area requires wider layout")
                qr.update(x=x + (size - qr["w"]) / 2, y=y + (size - qr["h"]) / 2)
            else:
                m.echo((x, y, size, size), s.word)

        if m.vertical:
            top = 104
            if flow == "window":
                m.window(10, 10, w - 20, h - 20, 0xFF100822, b, 14)
                top = 120
            elif flow == "ticket":
                m.pattern("dots", 8, 8, w - 16, 80, i, 6, 0.24)
                for j in range(18):
                    m.rect(8 + 11 * j, 95, 5, 0.83, i)
            elif flow == "center":
                m.rect(9, 9, w - 18, h - 18, 0, 10, edge=i, weight=0.9)
                m.rect(13, 13, w - 26, h - 26, 0, 8, edge=i, weight=0.5)
            else:
                m.rect(15, 14, w - 30, 0.85, i)
                m.rect(15, h - 15, w - 30, 0.85, i)
            z = 68 if not qr else max(qr["w"], 68)
            if z > 75:
                raise NoFit("compact portrait scan area exceeded")
            badge(
                w - 20 - z if flow in ("column", "postcard", "split") else (w - z) / 2,
                34 if flow == "window" else 21,
                z,
            )
            if flow in ("split", "column", "postcard"):
                self.display(m, (20, 37, w - z - 49, 32), "left", True)
            else:
                self.display(m, (23, top, w - 46, 21), "center", True)
            align = "center"
            name_box = (22, top + 28, w - 44, 70)
            divider = top + 107
            copy_box = (22, divider + 10, w - 44, h - divider - 34)
            if flow not in ("column", "postcard", "split"):
                m.line(42, divider, w - 42, divider, i, 0.62)
                m.star(w / 2, divider, 4, i)
            elif flow != "postcard":
                m.line(19, divider, w - 19, divider, i, 0.62)
            else:
                m.line(23, 194, w - 23, 194, i, 0.62)
            if flow == "column":
                align = "left"
                name_box = (19, 122, w - 38, 78)
                copy_box = (19, 223, w - 38, 71)
                m.rect(17, 99, w - 34, 1, i)
                m.barcode(19, h - 40, 60, 15, i)
                m.star(w - 26, h - 33, 6, i)
            elif flow == "split":
                align = "left"
                name_box = (19, 122, w - 38, 78)
                copy_box = (19, 231, w - 38, 65)
                m.rect(18, 103, w - 36, 0.75, i)
                m.rect(18, 107, w - 36, 0.75, i)
                m.line(18, h - 40, 74, h - 40, i)
                m.star(85, h - 40, 4, i)
            elif flow == "ticket":
                m.barcode(46, h - 45, w - 92, 18, i)
                copy_box = (22, divider + 4, w - 44, 60)
            elif flow == "postcard":
                align = "left"
                name_box = (23, 123, w - 46, 68)
                copy_box = (23, 201, w - 46, 71)
                for j in range(3):
                    m.rect(23, h - 43 + j * 8, w - 46, 0.5, i, alpha=0.72)
            elif flow == "window":
                m.pattern("checker", 26, 39, 28, 65, m.detail, 7, 0.7)
                m.pattern("checker", w - 54, 39, 28, 65, m.detail, 7, 0.7)

        elif flow in ("column", "postcard", "ticket"):
            tw = 193 if flow != "ticket" else 199
            size = 102 if flow != "postcard" else 78
            x = w - (w - tw - 16) / 2
            if flow == "postcard":
                m.rect(9, 9, w - 18, h - 18, 0, 3, edge=i)
                m.line(tw + 16, 24, tw + 16, h - 24, i, 0.62)
                for j in range(4):
                    m.line(tw + 29, h - 68 + 11 * j, w - 28, h - 68 + 11 * j, i, 0.5, 0.56)
            elif flow == "ticket":
                for j in range(19):
                    m.rect(tw + 12, j * 12, 1, 7, i)
                m.barcode(tw + 32, h - 44, w - tw - 52, 22, i)
            else:
                m.line(19, 17, tw, 17, i, 1)
                m.line(19, h - 18, tw, h - 18, i, 0.65)
            badge(x - size / 2, 29 if flow == "postcard" else 45, size)
            if flow == "column":
                self.display(m, (tw + 18, 157, w - tw - 29, 23), "center", True)
            else:
                self.display(m, (24, 17, tw - 17, 20), "left", True)
            start = 28 if flow == "column" else 43
            name_box = (23, start, tw - 23, 69)
            divider = start + 77
            m.line(23, divider, tw - 6, divider, i, 0.62)
            copy_box = (23, divider + 9, tw - 23, h - divider - 32)
        elif flow == "split":
            m.line(17, 17, w - 17, 17, i, 1.35)
            m.line(17, h - 17, w - 17, h - 17, i, 0.78)
            self.display(m, (18, 26, 116, 27), "left", True)
            m.line(146, 33, 146, h - 33, i, 0.61)
            size = 60
            badge(w - size - 19, 25, size)
            name_box = (18, 66, 118, 101)
            copy_box = (161, 94, 161, 81)
            m.line(161, 89, w - 17, 89, i, 0.55)
        else:
            if flow == "window":
                m.window(13, 13, w - 26, h - 26, 0xFF150E40, b, 15)
                m.pattern("checker", 22, 44, 48, 145, m.detail, 8, 0.66)
                name_box = (86, 54, 151, 69)
                copy_box = (86, 142, 214, 46)
                badge(245, 52, 61)
                m.line(85, 133, 304, 133, m.detail, 0.65)
            else:
                m.rect(10, 10, w - 20, h - 20, 0, 10, edge=i, weight=0.88)
                m.rect(14, 14, w - 28, h - 28, 0, 8, edge=i, weight=0.46)
                if qr:
                    badge(229, 59, 85)
                    name_box = (22, 42, 186, 68)
                    copy_box = (22, 116, 186, 67)
                else:
                    badge(w / 2 - 21, 16, 42)
                    for x in (49, w - 50):
                        m.star(x, h / 2, 8, i)
                        m.star(x, h / 2 + 18, 3, i)
                        m.star(x, h / 2 - 18, 3, i)
                    name_box = (55, 59, w - 110, 63)
                    copy_box = (55, 133, w - 110, 51)
                    m.line(104, 127, w - 104, 127, i, 0.65)
        name, fit_name = self.identity(m, identity, name_box, align)
        copy, fit_copy = self.identity(m, details, copy_box, align, 0.32)
        return self.scene(m, [], name + copy, qr), min(fit_name, fit_copy)
