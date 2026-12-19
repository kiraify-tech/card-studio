"""Explainable composition decisions from artwork geometry and a short theme."""

import numpy as np
from card_subject import analyze
from PIL import Image

THEMES = {
    "vinyl_sleeve": "黑胶 唱片 音乐 声音 电台 乐队 音频 vinyl record music radio jazz audio",
    "prismatic_light": "棱镜 光谱 激光 舞蹈 现代舞 滑板 霓虹 运动 未来 演出 prism dance sport neon",
    "botanical_window": "花房 玻璃 植物 花艺 花园 自然 花卉 花窗 绿植 甜点 fruit botanical garden glass floral",
    "moonlit_scroll": "月影 月夜 山水 画师 水墨 旅行 古风 留白 东方 诗 月下 moon ink landscape travel",
}
CLASSIC = {
    "hero_typography": "大字 海报 poster",
    "japanese_editorial": "日系 杂志 editorial magazine",
    "kawaii_lace": "蕾丝 洛丽塔 甜美 lace lolita kawaii",
    "idol_stage": "偶像 应援 idol",
    "scrapbook": "手账 拼贴 scrapbook collage",
    "neo_y2k": "y2k 千禧",
    "digital_maximalism": "极繁 浏览器 maximalism",
    "cybercore": "终端 赛博 cyber",
    "acid_graphics": "酸性 acid",
}


def direction(path, theme, profile, *, general=False):
    info = analyze(path) if path else {}
    w, h = info.get("size", (1, 1))
    x, y, r, b = info.get("alphaBounds") or (0, 0, 1, 1)
    cx, cy = info.get("alphaCentroid", (0.5, 0.5))
    aspect = (r - x) * w / ((b - y) * h)
    center = [round(float((cx - x) / (r - x)), 4), round(float((cy - y) / (b - y)), 4)]
    cut = bool(info.get("bottomCut"))
    scores = dict.fromkeys(THEMES, 0)
    if general:
        scores.update(dict.fromkeys(CLASSIC, 0))
    if aspect < 0.63 and not cut:
        scores["moonlit_scroll"] += 4
    elif aspect > 1.13 or abs(center[0] - 0.5) > 0.05:
        scores["prismatic_light"] += 4
    elif cut or info.get("faces"):
        scores["botanical_window"] += 3
    else:
        scores["vinyl_sleeve"] += 2
    keywords = {**THEMES, **CLASSIC}
    title = str(profile.get("title") or "").lower()
    for name in scores:
        terms = keywords[name].split()
        # Explicit theme always outranks occupation, then pose breaks ties.
        scores[name] += 20 * any(term in (theme or "").lower() for term in terms)
        scores[name] += 6 * any(term in title for term in terms)
    return dict(
        grammar=max(scores, key=scores.get),
        scores=scores,
        aspect=round(aspect, 4),
        centroid=center,
        bottomCut=cut,
        colour=info.get("color"),
        faces=info.get("faces", []),
    )


def portrait_crop(whole, analysis):
    """Reject low or implausibly small detections. Otherwise estimate the head from the upper silhouette."""
    image, meta = whole
    x, y, r, b = meta["crop"]
    w, h = meta["sourceSize"]
    fw, fh = image.size
    candidates = []
    for l, t, right, bottom in analysis["faces"]:
        cx, cy = w * (l + right) / 2, h * (t + bottom) / 2
        span = max(w * (right - l), h * (bottom - t))
        if y <= cy <= y + 0.55 * fh and x < cx < r and span >= 0.17 * min(fw, fh):
            candidates.append((span, cx, cy))
    if candidates:
        span, cx, cy = max(candidates)
        side = max(0.47 * min(fw, fh), 1.85 * span)
        method = "face"
    else:
        a = np.asarray(image.getchannel("A").resize((128, 128), Image.Resampling.BOX))
        # Weight the densest upper cluster rather than the whole silhouette.
        # An outstretched hand or ribbon can otherwise drag the crop off the head.
        upper = a[:18].astype(float).sum(axis=0)
        if not upper.any():
            upper = a.astype(float).sum(axis=0)
        density = np.convolve(upper, np.ones(14), "same")
        peaks = np.flatnonzero(density >= 0.95 * density.max())
        middle = (np.searchsorted(upper.cumsum(), upper.sum() / 2) + 0.5) / 128
        peak = (peaks[len(peaks) // 2] + 0.5) / 128
        cx = x + fw * (peak if fw > 1.2 * fh or abs(peak - middle) > 0.1 else middle)
        if fw > 1.2 * fh:
            side = 0.4 * fh
        elif fw < 0.66 * fh:
            side = min(0.32 * fh, 0.88 * fw)
        elif abs(peak - middle) > 0.1 and not analysis["bottomCut"]:
            side = 0.54 * fh
        else:
            side = 0.93 * min(fw, fh)
        cy = y + side * 0.48
        method = "upper_silhouette"
    size = max(1, min(w, h, round(side)))
    x0 = min(w - size, max(0, round(cx - size / 2)))
    y0 = min(h - size, max(0, round(cy - size * 0.48)))
    return [x0, y0, x0 + size, y0 + size], method
