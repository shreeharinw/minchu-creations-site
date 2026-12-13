"""Build every Minchu Creations logo asset from one source.

Run from anywhere:  python3 brand/logo/build.py
Needs: python3 with fontTools + Pillow, and rsvg-convert (brew install librsvg).

Writes, next to this file:
  svg/      master vectors, transparent background, text outlined (no font needed)
  png/      every master at 1x, 2x and 4x
  print/    PDF of every lockup
  favicon/  favicon.ico, favicon.svg, favicon-16/32/48.png
  app/      apple-touch-icon, PWA 192/512, maskable 512
  social/   Instagram/profile avatar 1080, Open Graph 1200x630
  preview.html
"""
import subprocess
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

HERE = Path(__file__).parent
FONT_FILE = HERE.parent / "fonts" / "NunitoSans.ttf"

# name: (M colour, bolt colour, wordmark colour, accent colour, background it is designed for)
THEMES = {
    "on-dark": ("#D7DAE0", "#F5B800", "#E6E8EC", "#F5B800", "#0E0F12"),
    "on-light": ("#1A1C21", "#E0A100", "#1A1C21", "#E0A100", "#FFFFFF"),
    "mono-black": ("#000000", "#000000", "#000000", "#000000", "#FFFFFF"),
    "mono-white": ("#FFFFFF", "#FFFFFF", "#FFFFFF", "#FFFFFF", "#000000"),
}
DARK = THEMES["on-dark"][4]

# Mark on a 200x200 grid. Ink spans x 8..192, y 26..176.
M = "M30,160 L30,40 L60,40 L100,98 L140,40 L170,40 L170,160 L142,160 L142,90 L100,150 L58,90 L58,160 Z"
BOLT = "M112,26 L74,108 L97,108 L87,176 L128,89 L104,89 Z"
RING = '<ellipse cx="100" cy="102" rx="96" ry="30" transform="rotate(-24 100 102)"'
MARK_BOX = (8, 26, 184, 150)  # x, y, w, h of the mark's ink

TITLE, TITLE_SIZE, TITLE_WGHT, TITLE_TRACK = "MINCHU", 96, 800, 6
SUB, SUB_SIZE, SUB_WGHT, SUB_TRACK = "CREATIONS", 30, 700, 13
SUB_DROP = 46  # baseline of CREATIONS below baseline of MINCHU


def _instance(wght):
    return instantiateVariableFont(TTFont(FONT_FILE), {"wght": wght, "wdth": 100, "opsz": 12, "YTLC": 500})


def outline(text, wght, size, track):
    """Return (svg path d with baseline at y=0, ink left, ink right, cap height)."""
    font = _instance(wght)
    gs, cmap, hmtx = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    s = size / font["head"].unitsPerEm
    pen, bounds, x = SVGPathPen(gs), BoundsPen(gs), 0.0
    for ch in text:
        name = cmap[ord(ch)]
        gs[name].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        gs[name].draw(TransformPen(bounds, (s, 0, 0, -s, x, 0)))
        x += hmtx[name][0] * s + track
    left, top, right, _ = bounds.bounds
    return pen.getCommands(), left, right, -top


TITLE_D, T_L, T_R, T_CAP = outline(TITLE, TITLE_WGHT, TITLE_SIZE, TITLE_TRACK)
SUB_D, S_L, S_R, S_CAP = outline(SUB, SUB_WGHT, SUB_SIZE, SUB_TRACK)
T_W, S_W = T_R - T_L, S_R - S_L


def mark(theme, uid, ring=True):
    m, bolt, _, accent, _ = THEMES[theme]
    cut = '<path d="{}" fill="#000" stroke="#000" stroke-width="{}" stroke-linejoin="round"/>'
    ring_svg = (
        # Ring passes behind; a mask cuts a gap where it meets the M and bolt, so the background stays transparent.
        f'<mask id="ring{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200">'
        f'<rect width="200" height="200" fill="#fff"/>{cut.format(M, 12)}{cut.format(BOLT, 12)}</mask>'
        f'<g mask="url(#ring{uid})">{RING} fill="none" stroke="{accent}" stroke-width="7"/></g>'
    ) if ring else ""
    return (
        f'<mask id="cut{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200">'
        f'<rect width="200" height="200" fill="#fff"/>{cut.format(BOLT, 11)}</mask>'
        f'{ring_svg}<path d="{M}" fill="{m}" mask="url(#cut{uid})"/><path d="{BOLT}" fill="{bolt}"/>'
    )


def words(theme, x, baseline, centred, dividers):
    """MINCHU over CREATIONS. x is the centre (centred) or the ink left edge."""
    _, _, ink, accent, _ = THEMES[theme]
    tx = x - T_W / 2 - T_L if centred else x - T_L
    sx = x - S_W / 2 - S_L if centred else x - S_L + 2
    sub_base = baseline + SUB_DROP
    out = (
        f'<path transform="translate({tx:.2f},{baseline:.2f})" d="{TITLE_D}" fill="{ink}"/>'
        f'<path transform="translate({sx:.2f},{sub_base:.2f})" d="{SUB_D}" fill="{ink}"/>'
    )
    if dividers:
        y = sub_base - S_CAP / 2 - 1.5
        out += (
            f'<rect x="{x - S_W / 2 - 100:.2f}" y="{y:.2f}" width="70" height="3" fill="{accent}"/>'
            f'<rect x="{x + S_W / 2 + 30:.2f}" y="{y:.2f}" width="70" height="3" fill="{accent}"/>'
        )
    return out


def svg(box, body, bg=None, size=None):
    x, y, w, h = box
    wh = f' width="{size[0]}" height="{size[1]}"' if size else f' width="{w:.0f}" height="{h:.0f}"'
    back = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.2f} {y:.2f} {w:.2f} {h:.2f}"{wh}>'
        f"{back}{body}</svg>\n"
    )


PAD = 16


def lockups(theme):
    uid = theme.replace("-", "")
    mx, my, mw, mh = MARK_BOX

    # Stacked: mark centred above the words.
    st_w = max(T_W, S_W + 200) + 2 * PAD
    base = my + mh + 34 + T_CAP
    st_box = (100 - st_w / 2, my - PAD, st_w, base + SUB_DROP + PAD - (my - PAD))

    # Horizontal: words to the right of the mark, block centred on the mark.
    text_x = mx + mw + 28
    h_base = my + mh / 2 - (T_CAP + SUB_DROP) / 2 + T_CAP
    hz_box = (mx - PAD, my - PAD, text_x + max(T_W, S_W + 2) + PAD - (mx - PAD), mh + 2 * PAD)

    wm_w = max(T_W, S_W) + 2 * PAD
    return {
        "mark": svg((0, 0, 200, 200), mark(theme, uid)),
        "mark-small": svg((0, 0, 200, 200), mark(theme, uid, ring=False)),
        "stacked": svg(st_box, mark(theme, uid) + words(theme, 100, base, True, True)),
        "horizontal": svg(hz_box, mark(theme, uid) + words(theme, text_x, h_base, False, False)),
        "wordmark": svg((-wm_w / 2, -T_CAP - PAD, wm_w, T_CAP + SUB_DROP + 2 * PAD), words(theme, 0, 0, True, False)),
    }


def tile(size, content_scale, ring=True, radius=0.0, theme="on-dark"):
    """Square icon: mark centred on the dark brand background. content_scale = mark ink width / tile width."""
    mx, my, mw, mh = MARK_BOX
    s = size * content_scale / mw
    tx, ty = size / 2 - (mx + mw / 2) * s, size / 2 - (my + mh / 2) * s
    body = (
        f'<rect width="{size}" height="{size}" rx="{size * radius:.1f}" fill="{DARK}"/>'
        f'<g transform="translate({tx:.2f},{ty:.2f}) scale({s:.4f})">{mark(theme, f"t{size}", ring)}</g>'
    )
    return svg((0, 0, size, size), body)


def rsvg(src, dst, width=None, fmt="png"):
    cmd = ["rsvg-convert", "-f", fmt, "-o", str(dst)] + (["-w", str(width)] if width else []) + [str(src)]
    subprocess.run(cmd, check=True)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    return path


def build():
    dirs = {d: HERE / d for d in ("svg", "png", "print", "favicon", "app", "social")}
    for d in dirs.values():
        d.mkdir(exist_ok=True)

    for theme in THEMES:
        for lockup, text in lockups(theme).items():
            name = f"minchu-{lockup}-{theme}"
            src = write(dirs["svg"] / f"{name}.svg", text)
            w = float(text.split('width="')[1].split('"')[0])
            for k in (1, 2, 4):
                rsvg(src, dirs["png"] / f"{name}@{k}x.png", round(w * k))
            if lockup != "mark-small":
                rsvg(src, dirs["print"] / f"{name}.pdf", fmt="pdf")

    # Favicon: ringless mark on a rounded dark tile; the ring breaks up below ~48 px.
    fav = write(dirs["favicon"] / "favicon.svg", tile(64, 0.86, ring=False, radius=0.22))
    sizes = (16, 32, 48)
    for s in sizes:
        rsvg(fav, dirs["favicon"] / f"favicon-{s}.png", s)
    icons = [Image.open(dirs["favicon"] / f"favicon-{s}.png") for s in sizes]
    icons[-1].save(dirs["favicon"] / "favicon.ico", sizes=[(s, s) for s in sizes], append_images=icons[:-1])

    # App icons: full-bleed square (iOS and Android apply their own rounding).
    for name, size, scale in (
        ("apple-touch-icon.png", 180, 0.78),
        ("icon-192.png", 192, 0.78),
        ("icon-512.png", 512, 0.78),
        ("icon-maskable-512.png", 512, 0.62),  # mark stays inside the 80% safe circle
    ):
        rsvg(write(dirs["app"] / "_tmp.svg", tile(size, scale)), dirs["app"] / name, size)

    # Social: avatar fits Instagram's circle crop; OG image carries the horizontal lockup.
    rsvg(write(dirs["social"] / "_tmp.svg", tile(1080, 0.62)), dirs["social"] / "avatar-1080.png", 1080)
    hz = lockups("on-dark")["horizontal"]
    hx, hy, hw, hh = (float(v) for v in hz.split('viewBox="')[1].split('"')[0].split())
    s = 1200 * 0.66 / hw
    og = svg((0, 0, 1200, 630), f'<rect width="1200" height="630" fill="{DARK}"/>'
             f'<g transform="translate({600 - (hx + hw / 2) * s:.2f},{315 - (hy + hh / 2) * s:.2f}) scale({s:.4f})">'
             + hz.split(">", 1)[1].rsplit("</svg>", 1)[0] + "</g>")
    rsvg(write(dirs["social"] / "_tmp.svg", og), dirs["social"] / "og-1200x630.png", 1200)
    for tmp in (dirs["app"] / "_tmp.svg", dirs["social"] / "_tmp.svg"):
        tmp.unlink()

    write(HERE / "preview.html", preview())


def preview():
    def cell(file, bg, w):
        return f'<figure style="background:{bg}"><img src="{file}" width="{w}"><figcaption>{Path(file).name}</figcaption></figure>'

    rows = []
    for lockup, w in (("stacked", 260), ("horizontal", 340), ("wordmark", 260), ("mark", 110), ("mark-small", 110)):
        rows.append(f"<h3>{lockup}</h3><div class=row>"
                    + "".join(cell(f"svg/minchu-{lockup}-{t}.svg", THEMES[t][4], w) for t in THEMES) + "</div>")
    small = "".join(f'<img src="favicon/favicon-{s}.png" width="{s}">' for s in (16, 32, 48))
    apps = "".join(f'<img src="app/{n}" width="96">' for n in ("apple-touch-icon.png", "icon-512.png", "icon-maskable-512.png"))
    return (
        "<!DOCTYPE html><html><head><meta charset=utf-8><title>Minchu Creations logo kit</title>"
        '<link rel="icon" href="favicon/favicon.svg"><style>'
        "body{font-family:-apple-system,sans-serif;background:#ececf0;color:#222;margin:32px}"
        ".row{display:flex;gap:14px;flex-wrap:wrap;align-items:stretch}"
        "figure{margin:0;padding:14px;border-radius:10px;display:flex;flex-direction:column;justify-content:center;align-items:center}"
        "figcaption{font-size:11px;color:#888;margin-top:8px}h3{margin:22px 0 8px;font-size:14px}"
        ".avatar{border-radius:50%}"
        "</style></head><body><h1>Minchu Creations logo kit</h1>"
        + "".join(rows)
        + f"<h3>Favicon 16 / 32 / 48</h3><div class=row>{small}</div>"
        + f"<h3>App icons (apple-touch, PWA 512, maskable 512)</h3><div class=row>{apps}</div>"
        + '<h3>Social</h3><div class=row><img class=avatar src="social/avatar-1080.png" width="160">'
        + '<img src="social/og-1200x630.png" width="480"></div></body></html>\n'
    )


if __name__ == "__main__":
    build()
    print("done")
