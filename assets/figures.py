"""Draw the ten service figures as one isometric set.

Run `python assets/figures.py` after editing. It writes templates/parts/figures/*.html.
Shapes are conceptual and carry no construction dimensions.
"""
from math import cos, pi, radians, sin
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "templates/parts/figures"
WIDTH, HEIGHT, MARGIN = 320, 230, 14
COS, SIN = cos(radians(30)), sin(radians(30))


def project(point):
    x, y, z = point
    return (x - y) * COS, (x + y) * SIN - z


class Figure:
    """Collects shapes back to front. The viewer looks from +x, +y, +z."""

    def __init__(self):
        self.shapes = []

    def add(self, points, kind="", close=False):
        self.shapes.append(([project(p) for p in points], kind, close))

    def face(self, *points, kind="face"):
        self.add(points, kind, True)

    def line(self, *points, kind=""):
        self.add(points, kind)

    def box(self, x, y, z, dx, dy, dz, kind="face"):
        a, b, c = x + dx, y + dy, z + dz
        self.face((x, y, c), (a, y, c), (a, b, c), (x, b, c), kind=kind)
        self.face((x, b, z), (a, b, z), (a, b, c), (x, b, c), kind=kind + " shade")
        self.face((a, y, z), (a, b, z), (a, b, c), (a, y, c), kind=kind + " dim")

    def ring(self, x, y, z, r, kind="", steps=28):
        self.add([(x + r * cos(2 * pi * i / steps), y + r * sin(2 * pi * i / steps), z)
                  for i in range(steps)], kind, True)

    def render(self):
        xs = [p[0] for pts, *_ in self.shapes for p in pts]
        ys = [p[1] for pts, *_ in self.shapes for p in pts]
        scale = min((WIDTH - 2 * MARGIN) / (max(xs) - min(xs)), (HEIGHT - 2 * MARGIN) / (max(ys) - min(ys)))
        left = (WIDTH - scale * (max(xs) + min(xs))) / 2
        top = (HEIGHT - scale * (max(ys) + min(ys))) / 2
        rows = []
        for pts, kind, close in self.shapes:
            d = "M" + " ".join(f"{left + scale * x:.1f} {top + scale * y:.1f}" for x, y in pts) + ("Z" if close else "")
            css = f' class="{kind}"' if kind else ""
            # A shared length lets the highlighted lines draw themselves on hover.
            if kind.startswith("hi") and "dash" not in kind:
                css += ' pathLength="1"'
            if rows and not close and rows[-1][0] == css and css:
                rows[-1][1].append(d)
            else:
                rows.append((css, [d]))
        body = "\n".join(f'  <path{css} d="{"".join(ds)}"/>' for css, ds in rows)
        return f'<svg class="figure" viewBox="0 0 {WIDTH} {HEIGHT}" aria-hidden="true" focusable="false">\n{body}\n</svg>\n'


def ground(f, x0, y0, x1, y1, step=1.0, z=0):
    n = int((x1 - x0) / step)
    for i in range(n + 1):
        f.line((x0 + i * step, y0, z), (x0 + i * step, y1, z), kind="grid")
    for i in range(int((y1 - y0) / step) + 1):
        f.line((x0, y0 + i * step, z), (x1, y0 + i * step, z), kind="grid")


def structural():
    f, t, h = Figure(), .26, 2.1
    ground(f, -1, -1, 8, 5)
    xs, ys = (0, 3.3, 6.6), (0, 3.6)
    for x in xs:
        for y in ys:
            f.box(x - .35, y - .35, 0, .95, .95, .22)
    for level in range(3):
        z = .22 + level * (h + t)
        for x, y in sorted(((x, y) for x in xs for y in ys), key=sum):
            f.box(x, y, z, t, t, h)
        for y in ys:
            for x in xs:
                if y == ys[1] and x < xs[2]:
                    f.box(x, ys[0] + t, z + h, t, ys[1] - t, t)
            f.box(0, y, z + h, xs[2] + t, t, t)
        f.box(xs[2], ys[0] + t, z + h, t, ys[1] - t, t)
        y = ys[1] + t
        a, b = (0 + t, 3.3) if level % 2 == 0 else (3.3 + t, 6.6)
        f.line((a, y, z), (b, y, z + h), kind="hi")
        f.line((b, y, z), (a, y, z + h), kind="hi")
    return f


def architectural():
    f = Figure()
    ground(f, -1, -1, 8, 6)
    f.box(0, 0, 0, 6.2, 4, 4.8)
    for z in (.5, 2.0, 3.5):
        for x in (.5, 1.95, 3.4, 4.85):
            if z == .5 and x == 1.95:
                f.face((x, 4, 0), (x + .9, 4, 0), (x + .9, 4, 1.35), (x, 4, 1.35), kind="glass")
                continue
            f.face((x, 4, z), (x + .9, 4, z), (x + .9, 4, z + .95), (x, 4, z + .95), kind="glass")
        f.face((6.2, .5, z), (6.2, 3.5, z), (6.2, 3.5, z + .95), (6.2, .5, z + .95), kind="glass")
        for y in (1.25, 2, 2.75):
            f.line((6.2, y, z), (6.2, y, z + .95))
    for z in (1.6, 3.1):
        f.box(3.1, 4, z, 3.1, .75, .12)
        f.line((3.1, 4.75, z + .12), (3.1, 4.75, z + .6), (6.2, 4.75, z + .6), (6.2, 4.75, z + .12))
    f.box(.5, .5, 4.8, 3, 2.6, 1.5)
    f.face((.9, 3.1, 5), (3.1, 3.1, 5), (3.1, 3.1, 6), (.9, 3.1, 6), kind="glass")
    f.line((0, 5.6, 0), (6.2, 5.6, 0), kind="hi")
    f.line((0, 5.4, 0), (0, 5.8, 0), kind="hi")
    f.line((6.2, 5.4, 0), (6.2, 5.8, 0), kind="hi")
    f.line((7.4, 0, 0), (7.4, 4, 0), kind="hi")
    f.line((7.2, 0, 0), (7.6, 0, 0), kind="hi")
    f.line((7.2, 4, 0), (7.6, 4, 0), kind="hi")
    return f


def interior():
    f, h = Figure(), 3.6
    f.face((0, 0, 0), (7, 0, 0), (7, 5.6, 0), (0, 5.6, 0))
    f.face((0, 0, 0), (7, 0, 0), (7, 0, h), (0, 0, h), kind="face shade")
    f.face((0, 0, 0), (0, 5.6, 0), (0, 5.6, h), (0, 0, h), kind="face dim")
    f.face((1, 0, 1.1), (3.6, 0, 1.1), (3.6, 0, 2.9), (1, 0, 2.9), kind="glass")
    f.line((2.3, 0, 1.1), (2.3, 0, 2.9))
    f.face((4.6, 0, 1.6), (6.2, 0, 1.6), (6.2, 0, 2.6), (4.6, 0, 2.6))
    for i in range(1, 7):
        f.line((0, i * .8, 0), (7, i * .8, 0), kind="grid")
    f.face((1.5, 1.5, .02), (5.6, 1.5, .02), (5.6, 4.7, .02), (1.5, 4.7, .02), kind="hi fill")
    f.box(1.3, .5, 0, 4.2, 1.1, .5)
    f.box(1.3, .25, 0, 4.2, .35, 1.15)
    f.box(1.0, .25, 0, .35, 1.4, .8)
    f.box(5.4, .25, 0, .35, 1.4, .8)
    f.line((3.4, 1.6, 0), (3.4, 1.6, .5))
    f.box(2.5, 2.7, 0, 1.9, 1.1, .12)
    f.box(2.4, 2.6, .5, 2.1, 1.3, .12)
    f.box(.25, 2.6, 0, .7, 2.3, 1.1)
    f.line((.95, 3.75, 0), (.95, 3.75, 1.1))
    f.line((3.45, 3.2, 4.6), (3.45, 3.2, 2.75), kind="hi")
    f.ring(3.45, 3.2, 2.2, .62, kind="hi")
    r = .62 / 2 ** .5
    f.line((3.45 - r, 3.2 + r, 2.2), (3.45, 3.2, 2.75), (3.45 + r, 3.2 - r, 2.2), kind="hi")
    return f


def assessment():
    f, n = Figure(), 30
    ground(f, -1, -1.5, 10, 3)
    f.box(0, 0, 0, .9, 1, 2.6)
    f.box(8.1, 0, 0, .9, 1, 2.6)
    f.box(-.4, 0, 2.6, 9.8, 1, .8)
    f.line((.9, 1, 3.0), (8.1, 1, 3.0), kind="faint")
    for i in range(9):
        x = .5 + i
        f.line((x, .5, 5), (x, .5, 3.55))
        f.line((x - .16, .5, 3.85), (x, .5, 3.5), (x + .16, .5, 3.85))
    f.line((.5, .5, 5), (8.5, .5, 5))
    curve = [(.45 + 8.1 * i / n, 1, 2.6 - 2.2 * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
    f.add(curve, "hi fill", True)
    for i in range(3, n, 3):
        x, _, z = curve[i]
        f.line((x, 1, 2.6), (x, 1, z), kind="hi thin")
    return f


def sheet(f, z, plan=False, size=(6.6, 4.8), at=(0, 0)):
    (w, d), (x, y) = size, at
    f.box(x, y, z, w, d, .07)
    if not plan:
        return
    z += .07
    m = .35
    f.add([(x + m, y + m, z), (x + w - m, y + m, z), (x + w - m, y + d - m, z), (x + m, y + d - m, z)], "faint", True)
    a, b, c, e = x + .9, y + .8, x + w - 1.9, y + d - .9
    f.line((a, b, z), (c, b, z), (c, e, z), (a, e, z), (a, b, z))
    f.line((a + 1.5, b, z), (a + 1.5, b + 1.2, z))
    f.line((a + 1.5, b + 1.9, z), (a + 1.5, e, z))
    f.line((a, b + 1.6, z), (a + .8, b + 1.6, z))
    f.line((a + 1.5, b + 1.6, z), (c, b + 1.6, z))
    for i in range(4):
        f.line((c + .5, b + .3 + i * .35, z), (x + w - .65, b + .3 + i * .35, z), kind="faint")


def tick(f, x, y, z, r):
    """Face the viewer: screen right is +x -y and screen up is +z."""
    f.line(*[(x + r * u * .7, y - r * u * .7, z + r * v)
             for u, v in ((-.75, .02), (-.2, -.42), (.8, .55))], kind="hi bold")


def vetting():
    f = Figure()
    ground(f, -1, -1, 8, 6)
    for i, shift in enumerate((.5, .25)):
        sheet(f, i * .55, at=(shift, shift))
    sheet(f, 1.1, plan=True)
    z = 1.2
    f.ring(4.2, 3, z + .5, 1.35, kind="hi fill")
    f.ring(4.2, 3, z + .62, 1.35, kind="hi")
    tick(f, 4.2, 3, z + .6, .75)
    f.line((5.55, 3, z + .6), (7.6, 3, z + .6), kind="hi bold")
    return f


def mep():
    f, h = Figure(), 4
    f.face((0, 0, 0), (7, 0, 0), (7, 5, 0), (0, 5, 0))
    f.face((0, 0, 0), (7, 0, 0), (7, 0, h), (0, 0, h), kind="face shade")
    f.face((0, 0, 0), (0, 5, 0), (0, 5, h), (0, 0, h), kind="face dim")
    f.box(.6, .25, .9, 1, .2, 1.4)
    for i in range(4):
        f.line((.75, .45, 1.15 + i * .28), (1.45, .45, 1.15 + i * .28))
    f.line((1.1, .3, 2.3), (1.1, .3, 3.7), (6.5, .3, 3.7), kind="faint")
    f.box(5.2, .2, 0, 1.2, .9, 1.1)
    f.ring(5.8, .65, 1.1, .34)
    for x in (2.6, 4.4):
        f.box(x, 2.1, 2.75, .55, .55, .3)
    f.box(.2, 1.5, 3.05, 6.3, .95, .7)
    f.box(3.2, 2.45, 3.1, .8, 2.2, .55)
    for i in range(1, 6):
        x = .2 + i * 1.05
        f.line((x, 2.45, 3.05), (x, 2.45, 3.75), (x, 1.5, 3.75))
    f.line((.3, 4.6, 0), (.3, 4.6, .4), (.3, .9, .4), (3.4, .9, .4), (3.4, .9, 1.4), kind="hi")
    f.line((.55, 4.6, 0), (.55, 4.6, .25), (.55, 1.2, .25), (5.8, 1.2, .25), (5.8, 1.2, .9), kind="hi")
    f.ring(3.4, .9, 1.4, .22, kind="hi")
    for x, y in ((1.7, 3.6), (5.5, 3.6)):
        f.line((x, y, 4), (x, y, 3), kind="hi")
        f.ring(x, y, 3, .3, kind="hi")
    return f


def soil():
    f, w, d = Figure(), 6.4, 4.4
    tops = (5, 3.9, 2.5, 1.2, 0)

    def wave(u, level, side):
        return .16 * sin(u * 1.5 + level * 1.7 + side) if 0 < level < 4 else 0

    n = 24
    for side in (0, 1):
        edge = (lambda t: (t * w, d)) if side == 0 else (lambda t: (w, d - t * d))
        for level in range(4):
            run = [i / n for i in range(n + 1)]
            phase = lambda t: t * w if side == 0 else w + t * d
            up = [(*edge(t), tops[level] + wave(phase(t), level, 0)) for t in run]
            down = [(*edge(t), tops[level + 1] + wave(phase(t), level + 1, 0)) for t in reversed(run)]
            f.face(*up, *down, kind="face shade" if side == 0 else "face dim")
            for row in range(1, 4):
                z = tops[level] + (tops[level + 1] - tops[level]) * row / 4
                for k in range(6 if side == 0 else 4):
                    s = (k + (.2 if row % 2 else .6)) / (6 if side == 0 else 4)
                    e = s + (.02, .07, .035, .1)[level] * (1 if side == 0 else 1.4)
                    if e < .97:
                        f.line((*edge(s), z), (*edge(e), z), kind="faint")
    f.face((0, 0, 5), (w, 0, 5), (w, d, 5), (0, d, 5))
    x = 3.1
    f.face((x - .22, d, .5), (x + .22, d, .5), (x + .22, d, 5), (x - .22, d, 5), kind="hi fill")
    for z in (1.1, 2.2, 3.2, 4.3):
        f.line((x - .22, d, z), (x + .22, d, z), kind="hi")
    f.line((x, d, 5), (x, 3.2, 8.4), kind="hi")
    for foot in ((1.6, 3.6), (4.6, 3.6), (3.1, 1.4)):
        f.line((*foot, 5), (3.1, 3.2, 8.4))
    f.ring(3.1, 3.2, 8.4, .16)
    return f


def height(x, y):
    return 1.0 * sin(x * .62 + .5) * cos(y * .55 - .3) + .55 * sin(x * .35 + y * .6) + 1.4


def survey():
    f, n, m = Figure(), 16, 12
    s = .5
    cells = sorted(((i, j) for i in range(n) for j in range(m)), key=sum)
    for i, j in cells:
        q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        f.face(*[(a * s, b * s, height(a * s, b * s)) for a, b in q], kind="face mesh")
    parcel = [(1.5, 1), (6.5, 1.5), (6, 5), (2, 4.5)]
    path = []
    for (ax, ay), (bx, by) in zip(parcel, parcel[1:] + parcel[:1]):
        path += [(ax + (bx - ax) * k / 10, ay + (by - ay) * k / 10) for k in range(10)]
    f.add([(x, y, height(x, y) + .03) for x, y in path], "hi fill", True)
    for x, y in parcel:
        z = height(x, y)
        f.line((x, y, z), (x, y, z + .7), kind="hi")
        f.ring(x, y, z + .7, .1, kind="hi")
    cx, cy = 4.1, 2.9
    z = height(cx, cy)
    top = z + 2
    for dx, dy in ((-.6, .4), (.6, .4), (0, -.7)):
        f.line((cx + dx, cy + dy, height(cx + dx, cy + dy)), (cx, cy, top))
    f.box(cx - .25, cy - .25, top, .5, .5, .6)
    f.line((cx, cy, top + .3), (6.5, 1.5, height(6.5, 1.5) + .7), kind="hi thin dash")
    f.line((cx, cy, top + .3), (2, 4.5, height(2, 4.5) + .7), kind="hi thin dash")
    return f


def approval():
    f = Figure()
    ground(f, -1, -1, 8, 6)
    sheet(f, 0, plan=True)
    x, y, z = 5.5, 3.55, .1
    f.ring(x, y, z, .85, kind="hi fill")
    f.ring(x, y, z, .62, kind="hi")
    tick(f, x, y, z, .42)
    for a, b in ((-.7, -.7), (.7, -.7), (-.7, .7), (.7, .7)):
        f.line((x + a, y + b, z), (x + a, y + b, 2), kind="faint dash")
    f.box(x - .85, y - .85, 2, 1.7, 1.7, .4)
    f.box(x - .3, y - .3, 2.4, .6, .6, 1.1)
    f.box(x - .5, y - .5, 3.5, 1, 1, .4)
    return f


def construction():
    f, t = Figure(), .24
    ground(f, -2, -2, 8, 5)
    mx, my = -1.2, -.6
    f.box(mx - .35, my - .35, 0, 1.3, 1.3, .3)
    for i in range(9):
        z = .3 + i * .95
        a, b = (mx, my + .6), (mx + .6, my + .6)
        c = (mx + .6, my)
        f.line((*a, z), (*b, z + .95), kind="")
        f.line((*b, z), (*c, z + .95), kind="")
        f.line((*a, z + .95), (*b, z + .95), (*c, z + .95), kind="")
    for p in ((mx, my + .6), (mx + .6, my + .6), (mx + .6, my)):
        f.line((*p, .3), (*p, 8.85))
    for level in range(3):
        z = level * 1.8
        done = 6 if level < 2 else 3.4
        if level:
            f.box(0, 0, z - .2, 6, 4, .2)
        else:
            f.box(0, 0, -.0, 6, 4, .12)
        for x, y in sorted(((x, y) for x in (.2, 2.9, 5.5) for y in (.2, 3.5)), key=sum):
            if x <= done:
                f.box(x, y, z + (.12 if not level else 0), t, t, 1.48 if not level else 1.6)
    f.box(0, 0, 5.2, 3.4, 4, .2)
    top = 8.85
    f.box(mx - .1, my - .1, top, .8, .8, .7)
    cx, cy = mx + .3, my + .3
    tip, tail = (6.8, cy), (cx - 2.4, cy)
    f.line((*tail, top + .7), (*tip, top + .7), (*tip, top + .9), (cx, cy, top + 1.2), (*tail, top + .95), (*tail, top + .7))
    for i in range(1, 15):
        x = cx + (tip[0] - cx) * i / 15
        f.line((x, cy, top + .7), (x + .25, cy, top + 1.15 - .3 * i / 15), kind="faint")
    f.line((cx, cy, top + 1.2), (cx, cy, top + 2.2), (tip[0] - 1.6, cy, top + .95))
    f.line((cx, cy, top + 2.2), (*tail, top + .95))
    f.box(tail[0] - .1, cy - .3, top, .7, .6, .7)
    hx = 4.6
    f.line((hx, cy, top + .7), (hx, cy, 7.4), kind="hi")
    f.line((hx - .8, cy, 6.9), (hx, cy, 7.4), (hx + .8, cy, 6.9), kind="hi")
    f.face((hx - .9, cy, 6.7), (hx + .9, cy, 6.7), (hx + .9, cy, 6.9), (hx - .9, cy, 6.9), kind="hi fill")
    return f


FIGURES = {
    "structural-design": structural, "architectural-design": architectural,
    "interior-solution": interior, "detailed-engineering-assessment": assessment,
    "project-vetting": vetting, "mep-design": mep, "soil-investigation": soil,
    "land-surveying": survey, "plan-approval": approval, "construction-management": construction,
}



def strata():
    """Flat ground layers behind the geotechnical advisor."""
    rows = []
    for level in range(15):
        pts = [(x, 40 + level * 30 + (6 + level * 1.6) * sin(x / 120 + level * .55) + 5 * sin(x / 47 + level))
               for x in range(0, 721, 24)]
        kind = ' class="hi"' if level == 6 else ' class="faint"' if level % 3 else ""
        rows.append(f'  <path{kind} d="M' + " ".join(f"{x} {y:.0f}" for x, y in pts) + '"/>')
    return ('<svg class="figure strata" viewBox="0 0 720 500" preserveAspectRatio="xMidYMid slice"'
            ' aria-hidden="true" focusable="false">\n' + "\n".join(rows) + "\n</svg>\n")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, draw in FIGURES.items():
        (OUT / f"{name}.html").write_text(draw().render(), encoding="utf8", newline="\n")
        print(name, (OUT / f"{name}.html").stat().st_size)
    (OUT / "strata.html").write_text(strata(), encoding="utf8", newline="\n")
