"""Draw Veil, the picture behind the site's text: loose threads finding a shared direction.

Run `python scripts/drift_graphics.py` to rewrite docs/assets/graphics/*.svg.
It is scaled to fit whole inside its frame, so nothing is ever cut off, and stretches to the size the stylesheet gives it.
There is a light and a dark file, plus an upright pair for phones.
The seed is fixed, so output only changes when this file does.
"""

import math
import random
from pathlib import Path

OUT = Path(__file__).parent.parent / "docs" / "assets" / "graphics"
# Faint enough to keep links readable on top of it
TONES = {"light": "#c4d7d4", "dark": "#21444a"}
SIZE = (1600, 1000)
PAD = 6


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def smooth(points):
    """An SVG path that runs smoothly through the middle of each pair of points."""
    mid = lambda a, b: f"{(a[0] + b[0]) / 2:.1f} {(a[1] + b[1]) / 2:.1f}"
    at = lambda p: f"{p[0]:.1f} {p[1]:.1f}"
    return f"M{at(points[0])}" + "".join(f"Q{at(a)} {mid(a, b)}" for a, b in zip(points[1:], points[2:])) + f"L{at(points[-1])}"


def save(name, lines, fade):
    """Fit the lines whole inside the frame. They appear gradually over the first `fade` share of its width."""
    xs = [x for points in lines for x, _ in points]
    ys = [y for points in lines for _, y in points]
    wide, high = SIZE
    scale = min((wide - 2 * PAD) / (max(xs) - min(xs)), (high - 2 * PAD) / (max(ys) - min(ys)))
    dx = wide / 2 - scale * (max(xs) + min(xs)) / 2
    dy = high / 2 - scale * (max(ys) + min(ys)) / 2
    d = "".join(smooth([(x * scale + dx, y * scale + dy) for x, y in points]) for points in lines)
    OUT.mkdir(parents=True, exist_ok=True)
    for scheme, tone in TONES.items():
        body = (
            f'<linearGradient id="g"><stop stop-color="#000"/><stop offset="{fade}" stop-color="#fff"/></linearGradient>'
            f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{wide}" height="{high}">'
            f'<path fill="url(#g)" d="M0 0h{wide}v{high}H0z"/></mask>'
            f'<g mask="url(#m)"><path fill="none" stroke="{tone}" stroke-width="1.1" vector-effect="non-scaling-stroke" stroke-linecap="round" d="{d}"/></g>'
        )
        turned = f'<g transform="translate({high} 0) rotate(90)">{body}</g>'
        for suffix, box, drawing in (("", f"{wide} {high}", body), ("-upright", f"{high} {wide}", turned)):
            (OUT / f"{name}{suffix}-{scheme}.svg").write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {box}" preserveAspectRatio="none">{drawing}</svg>\n'
            )


def veil():
    """A sheet of fine lines sweeping across the page, gathered to a point at the far end."""
    rng, lines, count = random.Random(11), [], 76
    for k in range(count):
        t = k / (count - 1) - 0.5
        a, wander, start = rng.uniform(0, 6.3), rng.uniform(10, 70), rng.uniform(0, 0.16)
        points = []
        for i in range(80):
            s = start + (1 - start) * i / 79
            turn, loose = 0.5 + s * 5.0, (1 - ease(s * 2.6)) ** 1.5
            width = t * (1 - ease((s - 0.45) / 0.55))
            x = s * 1560 + width * 260 * math.sin(turn)
            y = 720 - 520 * s + 150 * math.sin(s * 5.4) + width * 620 * math.cos(turn) + wander * loose * math.sin(s * 17 + a)
            points.append((x, y))
        lines.append(points)
    save("veil", lines, fade=0.12)


if __name__ == "__main__":
    veil()
