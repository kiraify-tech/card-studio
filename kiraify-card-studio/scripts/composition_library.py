"""Independent foreground geometry for the general card grammars."""

from copy import deepcopy
from math import ceil

from card_studio import ROOT, read_json
from constraint_solver import NoFit, picture
from design_ir import group
from grammar_marks import Marks, mix

CATALOG = ROOT / "grammar" / "compositions.json"


def compositions():
    from caption_layout import slots
    library = read_json(CATALOG)
    for row in library.values():
        if "footer" in row:
            for axis, canvas in (("portrait", (214, 340)), ("landscape", (340, 214))):
                row[axis] = slots(row["footer"], row[axis], *canvas)
    return library


def recommend(library, people, axis, bottom, length):
    """Rank actual slot area, copy space and optical balance without consulting the style."""
    wide = axis == "landscape"
    width, height = (340, 214) if wide else (214, 340)

    def score(key):
        plan = library[key][axis]
        x, y, w, h = plan["subject"]
        _, _, tw, th = plan["identity"]
        room = min(1, tw * th / max(4400, 900 * length))
        mass = 0
        for person in people:
            iw, ih = person["analysis"]["size"]
            zoom = min((w - 4) / len(people) / iw, h / ih)
            mass += iw * ih * zoom**2
        return (
            mass / (width * height)
            + 0.27 * room
            - 0.12 * abs((x + w / 2) / width - 0.5)
            - (0.65 * (height - h - y) / height if bottom else 0)
        )

    return sorted(library, key=score, reverse=True)


def candidates(solver, library, key, scale, panel=None):
    people = [solver.art[k] for k in ("hero", "partner") if k in solver.art]
    if not people:
        raise ValueError("A shared composition needs a frontImageUrl or avatar")
    axis = "portrait" if solver.canvas[0] < solver.canvas[1] else "landscape"
    bottom = solver.subject_anchor == "bottom" or (
        solver.subject_anchor == "auto" and any(p["bottomCut"] for p in people)
    )
    if panel is None and key in library and "footer" in library[key]:
        panel = {}
    if panel is None:
        library = {k: v for k, v in library.items() if "footer" not in v}
    keys = [key] if key != "auto" else recommend(library, people, axis, bottom, len(solver.profile["name"]))[:6]
    solver.compositions = library
    if panel is not None:
        from caption_layout import variants
        return variants(keys, library, axis, scale, panel)
    return [
        (
            dict(strategy="edition", composition=k, scale=scale, adjustment=0, plate=plate),
            0.94 - index * 0.055 - 0.025 * plate,
        )
        for index, k in enumerate(keys)
        for plate in (False, True)
    ]


def layout_marks(m, plan):
    color = mix(m.paper, m.ink, 0.14)
    for panel in plan.get("panels", ()):
        kind, *args = panel
        if kind == "frame":
            m.rect(*args, 0, edge=m.ink, weight=0.76)
        elif kind == "ring":
            m.ring(*args, m.ink, 0.72)
        elif kind == "perforation":
            x, y, length = args[:3]
            for n in range(ceil(length / 9)):
                if len(args) == 4:
                    m.rect(x + n * 9, y, 4.5, 1, m.ink)
                else:
                    m.rect(x, y + n * 9, 1, 4.5, m.ink)
        elif isinstance(kind, list):
            points = [[x / m.w, y / m.h] for x, y in panel]
            m.draw("polygon", (0, 0, m.w, m.h), dict(points=points, color=mix(m.paper, m.ink, 0.19)))
        else:
            m.rect(*panel, color)
    for x, y, u, v, *weight in plan.get("rules", ()):
        m.line(x, y, u, v, m.ink, weight[0] if weight else 0.7)


def subject_layers(s, plan, scale):
    people = [s.art[k] for k in ("hero", "partner") if k in s.art]
    x, y, w, h = plan["subject"]
    bottom = s.subject_anchor == "bottom" or (
        s.subject_anchor == "auto" and any(p["bottomCut"] for p in people)
    )
    if bottom:
        # Open compositions can bleed to the base. A closed picture above
        # a caption uses that frame's lower edge, unless bottom is explicit.
        closed = any(
            b[1] >= y + h - 6 and b[0] < x + w and x < b[0] + b[2]
            for b in [plan[k] for k in ("identity", "masthead", "caption") if k in plan]
        )
        if closed and s.subject_anchor == "bottom":
            raise NoFit("bottom anchor conflicts with the lower caption")
        bottom = not closed
        if bottom:
            h = s.canvas[1] - y
    width = (w - 4 * (len(people) - 1)) / len(people)
    subjects = []
    for j, p in enumerate(people):
        cx = p["analysis"].get("alphaCentroid", (0.5, 0.5))[0]
        align = max(0.25, min(0.75, 1.5 - 2 * cx))
        slots = (x + j * (width + 4), y, width, h)
        subjects.append(
            picture(
                "front",
                p,
                slots,
                scale,
                align,
                bottom,
                1 if p["bottomCut"] and s.subject_anchor == "auto" else 0.5,
            )
        )
    return subjects


def compose_front(s, key, scale, plate, panel=None):
    edition = s.edition
    m = Marks(s, edition.recipe, edition.density, "front")
    axis = "portrait" if m.vertical else "landscape"
    plan = s.compositions[key][axis]
    fields = dict(s.profile, character=s.word if s.word != s.profile["name"] else None)
    values = [(k, fields[k]) for k in s.grammar["content"]["frontFields"] if (fields.get(k) or "").strip()]
    if panel is not None:
        from caption_layout import compose_caption
        return compose_caption(s, key, m, plan, panel, scale, values, subject_layers)
    layout_marks(m, plan)
    m.art(plan["motif"], s.word, bounded=True)
    subjects = subject_layers(s, plan, scale)
    align = plan["align"]
    # Keep bound identity separate from display lettering, including in
    # split captions. The solver may add a paper ground, never move slots.
    caption = plan.get("caption")
    if plate:
        for field in ("identity", "caption", "masthead"):
            if field in plan:
                x, y, w, h = plan[field]
                m.rect(x - 1, y - 1, w + 2, h + 2, m.paper)
    if caption:
        info, fit = edition.identity(m, [f for f in values if f[0] == "name"], plan["identity"], align)
        rest, fit2 = edition.identity(m, [f for f in values if f[0] != "name"], caption, align)
        info += rest
        fit = min(fit, fit2)
    else:
        info, fit = edition.identity(m, values, plan["identity"], align)
    angle = plan.get("rotation", 0)
    head = plan["masthead"]
    if angle:
        x, y, w, h = head
        head = (x + (w - h) / 2, y + (h - w) / 2, h, w)
    edition.display(m, head, plan.get("mastheadAlign", align), angle=angle)
    scene = edition.scene(m, subjects, info)
    if "echo" in plan and len(subjects) == 1:
        tracks = []
        for j, (dx, dy, alpha) in enumerate(plan["echo"]):
            item = deepcopy(subjects[0])
            u, v, sw, sh = item["box"]
            if min(u + dx, v + dy) < 0 or u + dx + sw > m.w or v + dy + sh > m.h:
                continue
            item.update(
                id=f"front_echo_{j}",
                box=[u + dx, v + dy, sw, sh],
                semanticRole="decoration",
                collisionPolicy="underlay",
                anchor="art",
            )
            item["paint"]["opacity"] = alpha
            for prop in ("faceRegions", "protectedRegions", "visualMass", "visualCenter"):
                item.pop(prop, None)
            tracks.append(item)
        scene["groups"].append(group("echoes", 15, tracks))
    metrics, score = s.front_metrics(subjects, info, fit)
    scene.update(composition=key, compositionSlots=plan, compositionReview=metrics)
    return scene, score
