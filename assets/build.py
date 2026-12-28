"""Draws the SVGs used in the profile README.

Author: Lahav Pelts

Edit the text in CARDS / STACK below, then run:
    pip install fonttools brotli
    python assets/build.py

Text is converted to outlines, because GitHub does not load fonts inside images.
"""
import math
import random
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent

# Palette
GREEN, SAND, ORANGE, STONE, BROWN = "#222E20", "#D3A16E", "#B55E28", "#4E4A3E", "#402512"
CREAM, STEM, RUST = "#FBEBD6", "#A99F8A", "#8A431A"

# file, title, description lines, tech, background, title color, text color, icon
CARDS = [
    ("packetchess", "PacketChess", ["Two-player chess over the network. The", "server checks every move itself"],
     "Python, sockets, threading, Pygame", GREEN, SAND, CREAM, "pawn"),
    ("scouter", "General Scouter", ["Records what every robot does in a match,", "then ranks and compares the teams"],
     "React, TypeScript, Material UI, Recharts", SAND, BROWN, BROWN, "bars"),
    ("haydaybot", "hayday_bot", ["Plays a farming game by looking at the", "screen, and taps the way a person would"],
     "Python, OpenCV, ADB", STONE, SAND, CREAM, "target"),
    ("asciibloom", "asciibloom", ["A bouquet that moves in the wind, drawn", "entirely from text characters in 3D"],
     "JavaScript, WebGL 2", BROWN, SAND, CREAM, "flower"),
    ("glyphcam", "Glyphcam", ["Turns your camera into live text art. The", "video never leaves your device"],
     "JavaScript, canvas", SAND, BROWN, BROWN, "camera"),
    ("digitalcloset", "digitalCloset", ["My wardrobe as a phone app that works", "offline. Everything stays on the phone"],
     "JavaScript, IndexedDB, service worker", GREEN, SAND, CREAM, "hanger"),
    ("facetraking", "facetraking", ["A robot head that follows your face, turned", "by two servos"],
     "Python, MediaPipe, OpenCV, Arduino", BROWN, SAND, CREAM, "face"),
    ("pyshell", "PyShell", ["A Windows command shell from scratch.", "Commands in a pipe run in parallel"],
     "Python, subprocess", STONE, SAND, CREAM, "prompt"),
]

STACK = [
    ("languages", "Languages", ["Python, Java, C#", "TypeScript, JavaScript", "C, C++, HTML, CSS"], GREEN, SAND, CREAM),
    ("libraries", "Libraries", ["OpenCV, NumPy, Scapy", "React, Node.js, Flask", "Pygame, Selenium"], BROWN, SAND, CREAM),
    ("tools", "Tools", ["Git, Linux, Docker, Bash", "MySQL, SQLite, Wireshark", "VS Code, PyCharm"], STONE, SAND, CREAM),
]


class Face:
    def __init__(self, name):
        self.font = TTFont(HERE / "fonts" / name)
        self.glyphs, self.cmap = self.font.getGlyphSet(), self.font.getBestCmap()
        self.em = self.font["head"].unitsPerEm

    def text(self, s, x, y, size, fill):
        k, out = size / self.em, []
        for ch in s:
            glyph = self.glyphs[self.cmap[ord(ch)]]
            pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            glyph.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
            out.append(pen.getCommands())
            x += glyph.width * k
        self.end = x
        return f'<path fill="{fill}" d="{"".join(out)}"/>'


SERIF, SANS = Face("young-serif.woff2"), Face("hanken-grotesk.woff2")


def save(name, w, h, label, body):
    (HERE / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{label}</title>{body}</svg>\n", encoding="utf-8")


def mushroom(x, ground, h, cap, lean, seed, color=ORANGE):
    """A birch bolete standing at (x, ground): h = stem height, cap = cap width."""
    r = random.Random(seed)
    b, t, c = cap * .19, cap * .12, cap / 2
    stem = f"M{-b:.1f} 8C{-b*1.15:.1f} {-h*.35:.1f} {-t:.1f} {-h*.6:.1f} {-t:.1f} {-h:.1f}H{t:.1f}C{t:.1f} {-h*.6:.1f} {b*1.15:.1f} {-h*.35:.1f} {b:.1f} 8Z"
    flecks = ""
    for _ in range(int(h / 2.6)):
        fy = -r.uniform(.02, .9) * h
        half = b + (t - b) * (-fy / h)
        fx = r.uniform(-.8, .8) * half
        flecks += f"M{fx:.1f} {fy:.1f}l{r.uniform(-1.5, 1.5):.1f} {r.uniform(3, 6):.1f}"
    top = -h - cap * .5
    dome = f"M{-c:.1f} {-h+2:.1f}C{-c*1.02:.1f} {-h-cap*.32:.1f} {-c*.55:.1f} {top:.1f} 0 {top:.1f}S{c*1.02:.1f} {-h-cap*.32:.1f} {c:.1f} {-h+2:.1f}Q0 {-h+cap*.13:.1f} {-c:.1f} {-h+2:.1f}Z"
    under = f"M{-c:.1f} {-h+2:.1f}Q0 {-h-cap*.1:.1f} {c:.1f} {-h+2:.1f}Q0 {-h+cap*.17:.1f} {-c:.1f} {-h+2:.1f}Z"
    shine = f"M{-c*.72:.1f} {-h-cap*.2:.1f}Q{-c*.5:.1f} {-h-cap*.4:.1f} {-c*.08:.1f} {-h-cap*.43:.1f}"
    return (f'<g transform="translate({x} {ground}) rotate({lean})"><path d="{stem}" fill="{STEM}"/>'
            f'<path d="{flecks}" stroke="{STONE}" stroke-width="2" stroke-linecap="round" fill="none"/>'
            f'<path d="{dome}" fill="{color}"/><path d="{under}" fill="{RUST}"/>'
            f'<path d="{shine}" stroke="{SAND}" stroke-width="{cap*.05:.1f}" stroke-linecap="round" fill="none" opacity=".75"/></g>')


def banner():
    W, H, G = 840, 300, 196
    shrooms = [(622, 44, 60, -14, 1, SAND), (742, 62, 84, 13, 2, ORANGE), (676, 92, 112, -3, 3, ORANGE), (790, 26, 38, 8, 5, SAND)]
    r = random.Random(11)
    # The mycelium is a real network: a minimum spanning tree rooted at the stems.
    roots = [(x, G + 8) for x, *_ in shrooms]
    pts = list(roots)
    for _ in range(4000):
        p = (r.uniform(20, W - 20), r.uniform(G + 24, H - 16))
        if len(pts) < 50 and all(math.hypot(p[0] - q[0], (p[1] - q[1]) * 1.3) > 32 for q in pts):
            pts.append(p)
    parent, left = {}, set(range(len(roots), len(pts)))
    linked = set(range(len(roots)))
    while left:
        a, b = min(((a, b) for a in linked for b in left), key=lambda e: math.dist(pts[e[0]], pts[e[1]]))
        parent[b] = a
        linked.add(b)
        left.remove(b)

    def curve(a, b):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        m = (x1 + x2) / 2
        return f"C{m:.1f} {y1:.1f} {m:.1f} {y2:.1f} {x2:.1f} {y2:.1f}"

    threads = "".join(f"M{pts[a][0]:.1f} {pts[a][1]:.1f}{curve(a, b)}" for b, a in parent.items())
    nodes = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.6 if i % 4 else 5.5}"/>' for i, (x, y) in enumerate(pts[len(roots):]))
    pulses = ""
    ends = sorted((b for b in parent if b not in parent.values()), key=lambda b: pts[b][0])
    for i, end in enumerate(ends[:4]):
        route = [end]
        while route[-1] in parent:
            route.append(parent[route[-1]])
        route.reverse()
        d = f"M{pts[route[0]][0]:.1f} {pts[route[0]][1]:.1f}" + "".join(curve(a, b) for a, b in zip(route, route[1:]))
        pulses += f'<path class="p" pathLength="100" d="{d}" style="animation-delay:{i*1.7:.1f}s"/>'
    grass = "".join(f"M{x:.0f} {G+2}q{r.uniform(-4,4):.1f} -7 {r.uniform(-6,6):.1f} {-r.uniform(8,17):.1f}" for x in (r.uniform(16, 824) for _ in range(46)))
    body = (
        "<style>.p{fill:none;stroke:#FBEBD6;stroke-width:3;stroke-linecap:round;stroke-dasharray:3 200;stroke-dashoffset:4;"
        "animation:run 7s linear infinite}@keyframes run{to{stroke-dashoffset:-101}}"
        "@media(prefers-reduced-motion:reduce){.p{animation:none}}</style>"
        f'<clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath><g clip-path="url(#c)">'
        f'<rect width="{W}" height="{H}" fill="{GREEN}"/>'
        f'<path d="{grass}" stroke="{STONE}" stroke-width="2" stroke-linecap="round" fill="none"/>'
        + "".join(mushroom(x, G + 4, h, c, l, s, col) for x, h, c, l, s, col in shrooms)
        + f'<path d="M0 {G}Q210 {G-7} 420 {G}T840 {G}V{H}H0Z" fill="{BROWN}"/>'
        f'<path d="{threads}" fill="none" stroke="{SAND}" stroke-width="1.6" opacity=".6"/>{pulses}<g fill="{ORANGE}">{nodes}</g>'
        + SERIF.text("Lahav Pelts", 38, 104, 74, SAND)
        + SANS.text("Head of software, FRC 2230 General Angels", 42, 146, 23, CREAM) + "</g>")
    save("banner", W, H, "Lahav Pelts, head of software at FRC 2230 General Angels", body)


ICONS = {  # 48 x 48 line icons
    "pawn": "M24 6a8 8 0 1 1 0 16a8 8 0 1 1 0-16M17 22h14M20 22q0 11-7 16h22q-7-5-7-16M10 43h28",
    "bars": "M5 43h38M11 43V28h7v15M21 43V8h7v35M31 43V19h7v24",
    "hanger": "M18 13a6 6 0 1 1 8 6q-2 1-2 5L5 36q-2 4 2 4h34q4 0 2-4L24 24",
    "target": "M4 15V5h10M34 5h10v10M44 33v10H34M14 43H4V33M24 15a9 9 0 1 1 0 18a9 9 0 1 1 0-18M24 23v2",
    "face": "M24 4L8 14v18l16 13l16-13V14ZM8 14l16 7l16-7M24 21v13M8 32l16 2l16-2M24 34v11M24 4v17",
    "prompt": "M6 10l14 14L6 38M25 39h18",
    "flower": "M24 13a4 4 0 1 1 0 8a4 4 0 1 1 0-8M20 15C10 14 14 2 24 13C34 2 38 14 28 15C40 20 30 30 24 21C18 30 8 20 20 15M24 24V45M24 38q-2-7-10-7q1 8 10 7M24 42q2-6 9-6q-1 7-9 6",
    "camera": "M8 14h7l4-6h10l4 6h7q4 0 4 4v18q0 4-4 4H8q-4 0-4-4V18q0-4 4-4M16 34l8-16l8 16M19 29h10",
}


def cards():
    for name, title, lines, tech, bg, head, ink, icon in CARDS:
        body = (f'<rect width="410" height="168" rx="12" fill="{bg}"/>' + SERIF.text(title, 24, 50, 29, head)
                + "".join(SANS.text(s, 24, 83 + 24 * i, 17.5, ink) for i, s in enumerate(lines))
                + SANS.text(tech, 24, 145, 15.5, CREAM if bg == STONE else head)
                + f'<path transform="translate(338 18)" d="{ICONS[icon]}" fill="none" stroke="{ORANGE if bg != STONE else SAND}" '
                  'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        save(f"card-{name}", 410, 168, title, body)
    for name, title, lines, bg, head, ink in STACK:
        body = (f'<rect width="270" height="142" rx="12" fill="{bg}"/>' + SERIF.text(title, 22, 42, 23, head)
                + "".join(SANS.text(s, 22, 73 + 24 * i, 17, ink) for i, s in enumerate(lines)))
        save(f"stack-{name}", 270, 142, title, body)


if __name__ == "__main__":
    banner()
    cards()
