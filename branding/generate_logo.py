"""Generate the defunderbird logo as SVG previews and Android vector drawables.

All shapes are defined once, in a 512x512 design space. Outputs:
  out/preview_full.svg        full launcher icon (background tile + bird)
  out/preview_mono.svg        monochrome silhouette (preview)
  res/drawable/ic_app_logo.xml                 bird only (adaptive foreground, About screen, shortcuts)
  res/drawable/ic_app_logo_monochrome.xml      silhouette for themed icons
  res/drawable/ic_logo_thunderbird_white.xml   white notification icon (name kept so no code changes)
"""
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."

OUTLINE = "#B83260"
LEG = "#C2410C"


def ellipse_d(cx, cy, rx, ry, ccw=False):
    s = 0 if not ccw else 1
    return (f"M{cx - rx},{cy} A{rx},{ry} 0 1,{s} {cx + rx},{cy} "
            f"A{rx},{ry} 0 1,{s} {cx - rx},{cy} Z")


def rrect_d(x, y, w, h, r, ccw=False):
    if not ccw:
        return (f"M{x + r},{y} H{x + w - r} A{r},{r} 0 0,1 {x + w},{y + r} V{y + h - r} "
                f"A{r},{r} 0 0,1 {x + w - r},{y + h} H{x + r} A{r},{r} 0 0,1 {x},{y + h - r} "
                f"V{y + r} A{r},{r} 0 0,1 {x + r},{y} Z")
    return (f"M{x + r},{y} A{r},{r} 0 0,0 {x},{y + r} V{y + h - r} A{r},{r} 0 0,0 {x + r},{y + h} "
            f"H{x + w - r} A{r},{r} 0 0,0 {x + w},{y + h - r} V{y + r} A{r},{r} 0 0,0 {x + w - r},{y} Z")


# Each item: dict(d=path, fill=, stroke=, sw=, alpha=, rot=(deg, px, py), grad=bool)
TAIL = "M118,262 L62,222 L74,300 Z"
BEAK = "M408,206 L458,228 L408,252 Z"
HEAD_ARC = "M260,180 A80,80 0 1,1 392,290"
LEGS = "M215,395 L210,432 M196,434 L226,434 M285,395 L290,432 M276,434 L306,434"
FLAP = "M172,268 L237,316 L302,268"

COLOR = [
    dict(d=LEGS, stroke=LEG, sw=12, cap="round"),
    dict(d=TAIL, fill="#F27598", stroke=OUTLINE, sw=8, join="round"),
    dict(d=ellipse_d(245, 295, 150, 122), fill="grad", stroke=OUTLINE, sw=8),
    dict(d=ellipse_d(335, 222, 80, 80), fill="#FFA3BD"),
    dict(d=HEAD_ARC, stroke=OUTLINE, sw=8, cap="round"),
    dict(d=BEAK, fill="#FF7B00", stroke=LEG, sw=7, join="round"),
    dict(d=ellipse_d(358, 204, 14, 14), fill="#2B1B2E"),
    dict(d=ellipse_d(363, 199, 5, 5), fill="#FFFFFF"),
    dict(d=ellipse_d(372, 240, 14, 9), fill="#FF6F91", alpha=0.7),
    dict(d=rrect_d(165, 175, 80, 15, 7.5), fill="#5A1E33", rot=(-12, 205, 182)),
    dict(d=rrect_d(152, 168, 108, 26, 3), fill="#F7E7C6", stroke="#D9C49A", sw=3, rot=(14, 206, 181)),
    dict(d=rrect_d(152, 168, 108, 26, 3), fill="#F7E7C6", stroke="#D9C49A", sw=3, rot=(-34, 206, 181)),
    dict(d=rrect_d(168, 262, 138, 92, 10), fill="#FFFFFF", stroke=OUTLINE, sw=7, rot=(-10, 235, 305)),
    dict(d=FLAP, stroke=OUTLINE, sw=7, cap="round", join="round", rot=(-10, 235, 305)),
]


def _rot(x, y, a, px, py):
    import math
    r = math.radians(a)
    dx, dy = x - px, y - py
    return (round(px + dx * math.cos(r) - dy * math.sin(r), 2), round(py + dx * math.sin(r) + dy * math.cos(r), 2))


def _poly_d(points, reverse=False):
    pts = list(reversed(points)) if reverse else points
    return "M" + " L".join(f"{x},{y}" for x, y in pts) + " Z"


def union_body_head(ecx, ecy, erx, ery, ccx, ccy, cr):
    """Outline of ellipse-union-circle as one counter-clockwise (on screen) subpath."""
    import math
    def on_circle(t):
        return ccx + cr * math.cos(t), ccy + cr * math.sin(t)
    def inside_e(x, y):
        return ((x - ecx) / erx) ** 2 + ((y - ecy) / ery) ** 2 - 1
    # find circle angles where the circle crosses the ellipse
    n = 3600
    hits = []
    for i in range(n):
        t0, t1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        f0, f1 = inside_e(*on_circle(t0)), inside_e(*on_circle(t1))
        if f0 == 0 or f0 * f1 < 0:
            for _ in range(60):
                tm = (t0 + t1) / 2
                if inside_e(*on_circle(t0)) * inside_e(*on_circle(tm)) <= 0:
                    t1 = tm
                else:
                    t0 = tm
            hits.append((t0 + t1) / 2)
    assert len(hits) == 2, hits
    # circle arc that lies outside the ellipse
    a, b = hits
    mid = (a + b) / 2
    if inside_e(*on_circle(mid)) < 0:
        a, b = b, a + 2 * math.pi  # outside part is the other way round
    span = b - a  # going from angle a to b with increasing angle = clockwise on screen (y down)
    pa, pb = on_circle(a), on_circle(b)
    r = lambda v: round(v, 2)
    # Counter-clockwise on screen: travel the circle from pb back to pa (decreasing angle), then the
    # ellipse the long way round from pa to pb, also counter-clockwise (sweep flag 0).
    large_c = 1 if span > math.pi else 0
    return (f"M{r(pb[0])},{r(pb[1])} A{cr},{cr} 0 {large_c},0 {r(pa[0])},{r(pa[1])} "
            f"A{erx},{ery} 0 1,0 {r(pb[0])},{r(pb[1])} Z")


def mono(color, hole_reverse=False):
    """Silhouette: body, head, tail, beak and legs, with the envelope and eye as real holes and the flap drawn in."""
    env = [_rot(x, y, -10, 235, 305) for x, y in [(172, 266), (302, 266), (302, 350), (172, 350)]]
    return [
        dict(d=LEGS, stroke=color, sw=14, cap="round"),
        # Solid shapes all wind counter-clockwise; holes wind clockwise (non-zero fill rule). The eye is
        # moved up slightly so it lies only inside the head, where a single reversed circle cuts it out.
        dict(d=" ".join([TAIL, union_body_head(245, 295, 154, 126, 335, 222, 84),
                         "M408,206 L408,252 L458,228 Z",
                         ellipse_d(360, 196, 11, 11, ccw=True), _poly_d(env, reverse=hole_reverse)]),
             fill=color),
        dict(d=FLAP, stroke=color, sw=12, cap="round", join="round", rot=(-10, 235, 305)),
    ]


def svg_item(it, cut_color):
    attrs = [f'd="{it["d"]}"']
    fill = it.get("fill")
    if fill == "grad":
        fill = "url(#body)"
    if fill and fill.startswith("#") and len(fill) == 9:
        fill = "none"
    attrs.append(f'fill="{fill or "none"}"')
    if it.get("stroke"):
        st = cut_color if it["stroke"] == "CUT" else it["stroke"]
        attrs.append(f'stroke="{st}" stroke-width="{it["sw"]}"')
        if it.get("cap"):
            attrs.append(f'stroke-linecap="{it["cap"]}"')
        if it.get("join"):
            attrs.append(f'stroke-linejoin="{it["join"]}"')
    if "alpha" in it:
        attrs.append(f'opacity="{it["alpha"]}"')
    el = f'<path {" ".join(attrs)}/>'
    if it.get("rot"):
        a, px, py = it["rot"]
        el = f'<g transform="rotate({a} {px} {py})">{el}</g>'
    return el


def write_svg(path, items, background=True, cut_color="#FFB02E"):
    body = "\n  ".join(svg_item(i, cut_color) for i in items)
    bg = ('<rect width="512" height="512" rx="112" fill="url(#bg)"/>' if background else "")
    with open(path, "w") as f:
        f.write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD166"/><stop offset="1" stop-color="#FF9F1C"/></linearGradient>
    <linearGradient id="body" gradientUnits="userSpaceOnUse" x1="0" y1="173" x2="0" y2="417"><stop offset="0" stop-color="#FFA3BD"/><stop offset="1" stop-color="#F27598"/></linearGradient>
  </defs>
  {bg}
  {body}
</svg>
''')


# Bird bounding box in design space is about x 54..462, y 140..440; centre it in a square viewport.
VIEW = 432
TX, TY = VIEW / 2 - 258, VIEW / 2 - 290


def vd_item(it, cut_color, ind="        "):
    lines = [f'{ind}<path', f'{ind}    android:pathData="{it["d"]}"']
    fill = it.get("fill")
    grad = fill == "grad"
    if fill and not grad:
        lines.append(f'{ind}    android:fillColor="{fill}"')
    if "alpha" in it:
        lines.append(f'{ind}    android:fillAlpha="{it["alpha"]}"')
    if it.get("stroke"):
        st = cut_color if it["stroke"] == "CUT" else it["stroke"]
        lines.append(f'{ind}    android:strokeColor="{st}"')
        lines.append(f'{ind}    android:strokeWidth="{it["sw"]}"')
        if it.get("cap"):
            lines.append(f'{ind}    android:strokeLineCap="{it["cap"]}"')
        if it.get("join"):
            lines.append(f'{ind}    android:strokeLineJoin="{it["join"]}"')
    if grad:
        lines[-1] += ">"
        lines += [f'{ind}    <aapt:attr name="android:fillColor">',
                  f'{ind}        <gradient',
                  f'{ind}            android:type="linear"',
                  f'{ind}            android:startX="0"',
                  f'{ind}            android:startY="173"',
                  f'{ind}            android:endX="0"',
                  f'{ind}            android:endY="417">',
                  f'{ind}            <item android:offset="0" android:color="#FFFFA3BD" />',
                  f'{ind}            <item android:offset="1" android:color="#FFF27598" />',
                  f'{ind}        </gradient>',
                  f'{ind}    </aapt:attr>',
                  f'{ind}</path>']
    else:
        lines[-1] += " />"
    text = "\n".join(lines)
    if it.get("rot"):
        a, px, py = it["rot"]
        inner = "\n".join("    " + l for l in text.split("\n"))
        text = (f'{ind}<group\n{ind}    android:rotation="{a}"\n{ind}    android:pivotX="{px}"\n'
                f'{ind}    android:pivotY="{py}">\n{inner}\n{ind}</group>')
    return text


def write_vd(path, items, size_dp, cut_color, comment):
    body = "\n".join(vd_item(i, cut_color) for i in items)
    ns = ' xmlns:aapt="http://schemas.android.com/aapt"' if any(i.get("fill") == "grad" for i in items) else ""
    with open(path, "w") as f:
        f.write(f'''<?xml version="1.0" encoding="utf-8"?>
<!-- {comment} Generated from the defunderbird logo design. -->
<vector
    xmlns:android="http://schemas.android.com/apk/res/android"{ns}
    android:width="{size_dp}dp"
    android:height="{size_dp}dp"
    android:viewportWidth="{VIEW}"
    android:viewportHeight="{VIEW}">
    <group
        android:translateX="{TX}"
        android:translateY="{TY}">
{body}
    </group>
</vector>
''')


os.makedirs(os.path.join(OUT, "out"), exist_ok=True)
os.makedirs(os.path.join(OUT, "res/drawable"), exist_ok=True)
write_svg(os.path.join(OUT, "out/preview_full.svg"), COLOR)
write_svg(os.path.join(OUT, "out/preview_mono.svg"), mono("#000000"), background=False, cut_color="#FFFFFF")
write_vd(os.path.join(OUT, "res/drawable/ic_app_logo.xml"), COLOR, 72, None, "App logo.")
write_vd(os.path.join(OUT, "res/drawable/ic_app_logo_monochrome.xml"), mono("#FF000000"), 72, None,
         "Monochrome app logo for themed launcher icons.")
write_vd(os.path.join(OUT, "res/drawable/ic_logo_thunderbird_white.xml"), mono("#FFFFFFFF"), 24, None,
         "Notification icon. The resource name is kept so it overrides the theme's icon without code changes.")
