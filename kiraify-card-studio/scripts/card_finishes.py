"""Optical finishes for V2 artwork. Keep the untouched layer as the fallback."""

from math import isfinite

# Position relative to the travelling highlight, colour and peak opacity.
BANDS = {
    "holographic": [
        (-0.34, "9480ff", 0),
        (-0.21, "9282ff", 0.65),
        (-0.12, "50deff", 0.84),
        (-0.05, "63ffca", 0.8),
        (0.02, "fff6a3", 0.92),
        (0.1, "ff94bc", 0.83),
        (0.18, "b990ff", 0.68),
        (0.32, "827cff", 0),
    ],
    "glass": [
        (-0.43, "8ddaff", 0),
        (-0.2, "81cbff", 0.35),
        (-0.11, "ffffff", 0.8),
        (-0.083, "ffffff", 0.12),
        (0.012, "c0ebff", 0.22),
        (0.043, "ffffff", 0.74),
        (0.054, "ffffff", 0.08),
        (0.28, "6dbeef", 0.26),
        (0.4, "8ddaff", 0),
    ],
    "specular": [
        (-0.16, "ffe2a3", 0),
        (-0.041, "fff2c3", 0.43),
        (0, "ffffff", 1),
        (0.03, "fffbe5", 0.54),
        (0.15, "ffe7b1", 0),
    ],
}
FINISHES = (*BANDS, "depth_blur")


def normalize(plan):
    """Accept legacy depths or explicit {depth, effect} per moving element."""
    if not isinstance(plan, dict):
        raise ValueError("Expected a layer plan object")
    depths, effects = {}, {}
    for key, entry in plan.items():
        if not isinstance(entry, dict):
            depths[key] = entry
            continue
        if set(entry) != {"depth", "effect"}:
            raise ValueError(f"{key}: expected depth and effect")
        depths[key] = entry["depth"]
        fx = entry["effect"]
        if not isinstance(fx, dict) or set(fx) - {"id", "params"} or fx.get("id") not in FINISHES:
            raise ValueError(f"{key}: choose one of {FINISHES}")
        opts = fx.get("params", {})
        if not isinstance(opts, dict) or set(opts) - {"strength"}:
            raise ValueError(f"{key}: only strength is supported")
        strength = opts.get("strength", 1)
        if type(strength) not in (int, float) or not isfinite(strength) or not 0 <= strength <= 1:
            raise ValueError(f"{key}: strength must be in [0, 1]")
        effects[key] = {"id": fx["id"], "params": {"strength": strength}}
    return depths, effects


def apply(image, effect, x, y, scale):
    """Proof the same diagonal gradient and logical blur radius as the editors."""
    import numpy as np
    from PIL import Image, ImageFilter

    if not effect:
        return image
    strength = effect["params"]["strength"] * min(1, max(abs(x), abs(y)))
    if not strength:
        return image
    if effect["id"] == "depth_blur":
        # Blur premultiplied pixels so transparent borders do not get dark seams.
        return image.convert("RGBa").filter(ImageFilter.GaussianBlur(scale * 3 * strength)).convert("RGBA")
    bands = BANDS[effect["id"]]
    w, h = image.size
    stops, colors, weights = zip(*bands)
    lut = np.linspace(-1, 1, 2049)
    a = np.interp(lut, stops, weights).astype("float32") * strength
    rgb = np.asarray([list(bytes.fromhex(c)) for c in colors])
    rim = np.array([np.interp(lut, stops, channel) for channel in rgb.T], dtype="float32") * a
    pixels = np.asarray(image).copy()
    center = 0.5 + 0.29 * x - 0.16 * y
    row = (np.arange(w, dtype="float32") + 0.5) * w
    for i in range(0, h, 128):
        col = (np.arange(i, min(i + 128, h), dtype="float32")[:, None] + 0.5) * h
        idx = np.rint(((row + col) / (w * w + h * h) - center + 1) * 1024).astype("int32").clip(0, 2048)
        for k in range(3):
            raw = pixels[i : i + 128, :, k]
            raw[:] = np.rint(raw * (1 - a[idx]) + rim[k, idx])
    result = Image.fromarray(pixels)
    return Image.composite(result, image, image.getchannel("A").point(lambda v: 255 if v else 0))
