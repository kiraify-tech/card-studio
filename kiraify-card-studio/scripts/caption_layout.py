"""Picture-first front layouts. All information sits below a measured cut line."""

from argparse import ArgumentTypeError
from math import sin, tau

from constraint_solver import NoFit, text_stack
from grammar_marks import mix

DIVIDERS = ("seamless", "line", "fade", "diagonal", "wave", "torn")
FRAMING = ("contained", "breakout")
ACCOUNT = "socialLinks[0].identifier"


def image_share(value):
    try:
        share = float(value[:-1]) / 100 if value.endswith("%") else float(value)
        if 0.50 <= share <= 0.80:
            return share
    except ValueError:
        pass
    raise ArgumentTypeError("use a fraction or percentage between 50% and 80%")


def caption_request(args, library):
    options = {
        key: value
        for key, value in (
            ("imageShare", getattr(args, "image_share", None)),
            ("divider", getattr(args, "divider", None)),
            ("framing", getattr(args, "framing", None)),
        )
        if value is not None
    }
    key = args.composition
    group = {k: row for k, row in library.items() if "footer" in row}
    if key not in group and key != "caption" and not options:
        return library, key, None
    if key not in (None, "auto", "caption") and key not in group:
        raise ValueError("Upper image options require --composition caption or a named caption layout")
    if args.subject_anchor == "bottom":
        raise ValueError("A caption reserves the card bottom for text. Use --subject-anchor auto or frame.")
    if getattr(args, "masthead", None) is not None:
        raise ValueError("Caption layouts have no --masthead. Put the subtitle in profile.title.")
    return group, key if key in group else "auto", options


def variants(keys, library, axis, scale, overrides):
    choices = []
    for rank, key in enumerate(keys):
        recipe = library[key][axis]
        panel = {k: recipe[k] for k in ("imageShare", "divider", "framing")}
        panel.update(overrides)
        shares = [panel["imageShare"]]
        if "imageShare" not in overrides:
            while shares[-1] > 0.50:
                shares.append(max(0.50, round(shares[-1] - 0.07, 2)))
        for step, share in enumerate(shares):
            options = dict(
                strategy="edition",
                composition=key,
                scale=scale,
                adjustment=0,
                panel=dict(panel, imageShare=share),
            )
            choices.append((options, 0.94 - rank * 0.055 - step * 0.32))
    return choices


def slots(kind, recipe, w, h, *, cut=False):
    """Resolve the same recipe against the exact canvas for rendering or nominal size for listing."""
    vertical = w < h
    b = round(h * recipe["imageShare"], 4)
    breakout = recipe["framing"] == "breakout"
    margin = recipe["inset"]
    if breakout:
        margin = max(margin, 15)
    badge = (17 if vertical else 12) if kind == "crest" else 0
    # Leave space for the seal above and below the boundary, even for a cut-out portrait.
    foot = b - (badge + 3 if badge else 0)
    x = 6 if breakout else margin + (3 if margin else 8)
    top = 6 if breakout else margin + (4 if margin else 7)
    bottom = foot if cut else foot - (4 if margin else 6)
    # In a shallow landscape footer, place text on either side of the seal.
    y = b + (badge + 3 if badge and (vertical or h - b >= 55) else 6)
    return {
        **recipe,
        "splitY": b,
        "badgeRadius": badge,
        "motif": [margin, margin, w - 2 * margin, b - margin],
        "subject": [x, top, w - 2 * x, bottom - top],
        "identity": [14, y, w - 28, h - y - 8],
    }


def divider(m, plan):
    b, kind = plan["splitY"], plan["divider"]
    x, _, w, _ = plan["motif"]
    if kind == "seamless":
        return
    if kind == "line":
        m.rect(x, b - 1.8, w, 1.8, m.accent)
        return
    depth = min(18, b * 0.10)
    if kind == "fade":
        m.draw(
            "gradient_rect",
            (x, b - depth, w, depth),
            {"colors": [m.paper & 0xFFFFFF, m.paper], "begin": "topCenter", "end": "bottomCenter"},
        )
        return
    if kind == "wave":
        edge = [[j / 72, 0.51 + 0.42 * sin(j * tau / 36)] for j in range(73)]
    elif kind == "torn":
        edge = [[j / 48, 0.15 + ((j * 19 + j * j * 7) % 29) / 42] for j in range(49)]
        depth *= 0.6
    else:
        edge = [[0, 1], [1, 0]]
    m.draw("polygon", (x, b - depth, w, depth), {"points": [*edge, [1, 1], [0, 1]], "color": m.paper})


def upper_art(m, plan, word):
    """The grammar selects the illustration treatment independently of the footer."""
    x, y, w, h = plan["motif"]
    b, u = plan["splitY"], m.w / 2
    if m.motif == "folio":
        r = min(w * 0.465, h * 0.43)
        m.disc(u, y + h * 0.49, r, mix(m.accent, 0xFFFFC478, 0.67))
        m.disc(u, y + h * 0.475, r * 0.95, mix(m.accent, 0xFFFFDA91, 0.79))
        for j in range(3 if m.sparse else 6):
            m.rect(u - r * 1.04, y + h * 0.54 + j * r * 0.05, 2.08 * r, 0.55 + j * r * 0.005, m.paper)
        m.ring(u, y + h * 0.49, r + 4, m.accent, 0.65)
        for dx, dy in ((-0.94, 0.33), (0.94, 0.64), (-0.76, 0.11)):
            m.star(u + r * dx, y + h * dy, 4.3, m.accent)
    elif m.motif == "journal":
        m.fade(x, y, w, h, [mix(m.ink, 0xFF4199D8, 0.85), 0xFF86C9E4, mix(m.paper, 0xFFFFCF7E, 0.6)])
        m.disc(x + w * 0.73, y + h * 0.31, h * 0.18, 0xFFFFE7B5)
        for j in range(6):
            m.rect(
                x + 6 + (j * 77) % int(w * 0.55),
                y + h * (0.16 + j * 0.064),
                w * (0.135 + 0.037 * (j % 3)),
                1.25,
                0xFFFDF8E9,
                1,
                alpha=0.82,
            )
        count = 13 if m.sparse else 19
        step = w / count
        for layer, color in enumerate((0xFF68A0AC, mix(m.ink, 0xFF197394, 0.68))):
            for j in range(count):
                ph = h * (0.04 + (j * 13 + layer * 16) % 19 * (0.014 if not layer else 0.006))
                left = x + j * step
                m.rect(left, b - ph, step + 0.1, ph, color)
                if m.rich:
                    for n in range(int(ph / 7)):
                        m.rect(left + 2, b - 4 - n * 6, step * 0.32, 1.35, 0xFFFFE3A3, alpha=0.8)
        for i in range(1, int(w / 19) + 1):
            m.rect(x + i * 19 - 10, b - 21, 1.4, 21, m.ink)
        for k in (21, 24):
            m.rect(x, b - k, w, 1.35, m.ink)
    elif m.motif == "orbit":
        m.fade(x, y, w, h, [m.ink, m.accent, m.panel])
        m.disc(u, y + h * 0.46, min(w * 0.43, h * 0.42), mix(m.detail, 0xFF9AFAC9, 0.5))
        for j in range(1 if m.sparse else 3):
            rw, rh = min(w * 0.965, h * 1.38) - j * 7, h * (0.35 - 0.035 * j)
            m.rect(u - rw / 2, y + h * 0.465 - rh / 2, rw, rh, 0, rh / 2, angle=-21, edge=m.paper, weight=0.8)
        for dx, dy, r in ((-0.39, 0.19, 8), (0.37, 0.67, 10), (0.30, 0.12, 5), (-0.38, 0.6, 4)):
            m.star(u + w * dx, y + h * dy, r, 0xFFFFE98B)
    elif m.motif == "warp":
        # Invert the two contrast-checked colors for a dark text panel on the acid poster.
        ink = m.ink
        m.paper, m.ink = ink, m.paper
        m.accent = m.ink
        m.theme = dict(
            m.theme,
            bodyInk=dict(m.theme["bodyInk"], front=m.ink),
            detailInk=dict(m.theme["detailInk"], front=m.ink),
        )
        m.rect(x, y, w, h, m.accent)
        m.pattern("dots", x, y, w, h, ink, 4, 0.24, 0.78)
        m.disc(u, y + h * 0.46, min(w * 0.47, h * 0.41), mix(m.detail, 0xFFFF554B, 0.89))
        for j in range(3):
            m.rect(
                x - w * 0.12,
                y + h * (0.67 - 0.06 * j),
                w * 1.24,
                h * (0.034 if j < 2 else 0.07),
                0xFFFFF9E5,
                angle=-13,
            )
    else:
        m.rect(x, y, w, h, mix(m.paper, m.panel, 0.32))
        if m.motif == "landscape":
            m.peaks(u, y + 0.39 * h, min(w, h) / 2, 0.61 * h, span=w)
        else:
            m.art(plan["motif"], word, bounded=True, lettering=False)
    # Rotated ornaments can cross the frame. Mask just the background, never the subject.
    if x:
        m.rect(0, 0, x, b, m.paper)
        m.rect(m.w - x, 0, x, b, m.paper)
        m.rect(x, 0, w, y, m.paper)
    m.rect(0, b, m.w, m.h - b, m.paper)
    divider(m, plan)


def lower_text(m, kind, plan, values):
    """Try the intended columns, then a full-width stack. Never remove a field to make it fit."""
    x, y, w, h = plan["identity"]
    align = plan["align"]
    theme = dict(m.theme, size=min(32, m.theme["size"] + 3), visual=dict(m.theme["visual"], gap=3))

    def stack(rows, box, alignment=align):
        local = theme
        if box[3] < 44 and any(k == "name" for k, _ in rows):
            cap = max(14, (box[3] - 15 * (len(rows) - 1)) * 0.78)
            local = dict(theme, size=min(theme["size"], cap))
        return text_stack("front", rows, box, alignment, 0.5, local)

    name = [pair for pair in values if pair[0] == "name"]
    other = [pair for pair in values if pair[0] != "name"]
    links = [pair for pair in other if pair[0] == ACCOUNT]
    main = [pair for pair in values if pair[0] != ACCOUNT]
    u = m.w / 2
    if kind == "crest":
        r = plan["badgeRadius"]
        b = plan["splitY"]
        m.disc(u, b, r, m.ink)
        m.disc(u, b, r * 0.82, m.detail)
        m.star(u, b, r * 0.71, m.ink, 8, 0.46)
        m.disc(u, b, r * 0.18, m.paper)
    shallow_seal = kind == "crest" and y < plan["splitY"] + plan["badgeRadius"]
    try:
        if kind == "photo" and links and not m.vertical and h < 42:
            a, af = stack(name, (x, y, w * 0.32, h))
            b, bf = stack([p for p in main if p[0] != "name"], (x + w * 0.34, y, w * 0.3, h), "center")
            c, cf = stack(links, (x + w * 0.66, y, w * 0.34, h), "right")
            return a + b + c, min(af, bf, cf)
        if kind == "photo" and links and not m.vertical:
            a, af = stack(main, (x, y, w * 0.54, h))
            b, bf = stack(links, (u + 25, y, w * 0.5 - 25, h), "right")
            m.line(u + 14, y + 6, u + 14, y + h - 6, m.accent, 0.65)
            return a + b, min(af, bf)
        if kind == "ticket" and other:
            if m.vertical and links:
                footer = min(h * 0.36, 27)
                a, af = stack(name, (x, y, w * 0.54, h - footer - 4))
                b, bf = stack(
                    [p for p in other if p[0] != ACCOUNT], (x + w * 0.55, y, w * 0.45, h - footer - 4), "right"
                )
                c, cf = stack(links, (x + 50, y + h - footer, w - 50, footer), "right")
                checker(m, x, y + h - footer / 2, 40)
                return a + b + c, min(af, bf, cf)
            split = 0.50 if m.vertical else 0.39
            spare = 0 if m.vertical or h < 25 else 48
            a, af = stack(name, (x, y, w * split - 7, h))
            b, bf = stack(
                other, (x + w * split + 7, y, w * (1 - split) - 7 - spare, h), "right" if m.vertical else "left"
            )
            if spare:
                checker(m, x + w - 40, y + h / 2, 40)
            for j in range(int(h // 7)):
                m.rect(x + w * split, y + j * 7 + 2, 0.85, 3.4, m.ink, alpha=0.65)
            return a + b, min(af, bf)
        if shallow_seal:
            a, af = stack(name, (x, y, w / 2 - 18, h))
            b, bf = stack(other, (u + 18, y, w / 2 - 18, h))
            return a + b, min(af, bf)
        if not m.vertical and other and (kind == "crest" or h < 42):
            a, af = stack(name, (x, y, w / 2 - 10, h))
            b, bf = stack(other, (u + 10, y, w / 2 - 10, h))
            m.line(u, y + 4, u, y + h - 4, m.accent, 0.8)
            return a + b, min(af, bf)
    except NoFit:
        if shallow_seal:
            raise

    info, fit = stack(values, plan["identity"])
    heading = next(t for t in info if t["id"] == "front_name")
    left, top, width, height = heading["inkBox"]
    cy = top + height / 2
    if kind == "signature" and left - x > 22:
        for side in (-1, 1):
            start = u + side * (width / 2 + 12)
            m.line(start, cy, u + side * w / 2, cy, m.accent, 0.72)
            m.star(start, cy, 3.6, m.accent)
    elif kind == "photo" and m.vertical:
        if left + width < x + w - 38 and height >= 26:
            r = min(14, height * 0.36)
            m.disc(x + w - 16, cy, r, m.accent)
            m.star(x + w - 16, cy, r * 0.76, m.paper if m.accent == m.ink else m.ink)
        if links:
            last = info[-1]["box"]
            m.line(x, last[1] - 1.4, x + w, last[1] - 1.4, m.accent, 0.5)
    elif kind == "ticket" and left + width < x + w - 52:
        checker(m, x + w - 40, cy, 40)
    return info, fit


def checker(m, x, cy, width):
    unit = width / 8
    m.rect(x, cy - unit, width, 2 * unit, 0xFFFFF9E5)
    for i in range(8):
        m.rect(x + unit * i, cy - unit * (i % 2), unit, unit, m.accent)


def compose_caption(s, key, m, recipe, panel, scale, values, subject_layers):
    kind = s.compositions[key]["footer"]
    cut = s.subject_anchor == "auto" and any(s.art[k]["bottomCut"] for k in ("hero", "partner") if k in s.art)
    plan = slots(kind, dict(recipe, **panel), m.w, m.h, cut=cut)
    links = s.profile.get("socialLinks")
    if kind in ("photo", "ticket") and links and (links[0].get("identifier") or "").strip():
        values.append((ACCOUNT, links[0]["identifier"]))
    subjects = subject_layers(s, plan, scale)
    upper_art(m, plan, s.word)
    if cut and (kind in ("crest", "signature") or panel["divider"] not in ("seamless", "line")):
        # An explicit lower edge grounds a half portrait above the seal or an irregular edge.
        x, y, w, h = plan["subject"]
        m.rect(x, y + h - 1, w, 1.4, m.accent)
    info, fit = lower_text(m, kind, plan, values)
    scene = s.edition.scene(m, subjects, info)
    metrics, score = s.front_metrics(subjects, info, fit)
    scene.update(composition=key, compositionSlots=plan, compositionReview=metrics)
    return scene, score
