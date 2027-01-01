"""Draws for our manuals, all in the style of the website. A drawing fails when a text does not fit its box, when two boxes
lie over each other, or when something falls off the page. Use, see ledger.py beside this:

    from manual_draw import Drawing
    d = Drawing("blood_ledger/docs/blood_ledger_manual/svg/05_parts.svg", 960, 400, "What the picture says, in one sentence")
    d.head(20, 20, "YOU"); d.box(20, 54, 210, 76, "Title", ["a line", "another"], red=True); d.line((125, 130), (125, 178)); d.save()

The path is from the folder in which our repos lie beside each other. red=True: what the picture is about.
"""
import pathlib
CODE = pathlib.Path(__file__).resolve().parents[3]
RED, INK, DIM, BOX, EDGE, BACK = "#ff4258", "#f4f1ee", "#c9c3bc", "#161413", "#3a3431", "#0a0a0a"
WIDE = 0.605  # of a letter, in parts of its size


def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


class Drawing:
    def __init__(self, path, width, height, says):
        self.path, self.w, self.h, self.boxes, self.out = CODE / path, width, height, [], [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="ui-monospace, Menlo, Consolas, \'DejaVu Sans Mono\', monospace" role="img" aria-label="{esc(says)}">',
            f'<defs><marker id="r" markerWidth="9" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0L9 4L0 8z" fill="{RED}"/></marker><marker id="d" markerWidth="9" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0L9 4L0 8z" fill="{DIM}"/></marker></defs>',
            f'<rect width="{width}" height="{height}" fill="{BACK}"/>']

    def _in(self, x0, y0, x1, y1, what):
        assert x0 >= 0 and y0 >= 0 and x1 <= self.w and y1 <= self.h, f"{self.path.name}: off the page: {what}"

    def text(self, x, y, s, size=13, fill=DIM, bold=False, middle=False):
        n = len(s) * size * WIDE
        left = x - n / 2 if middle else x
        self._in(left, y - size, left + n, y + 4, s)
        b = ' font-weight="600"' if bold else ""
        m = ' text-anchor="middle"' if middle else ""
        self.out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"{b}{m}>{esc(s)}</text>')

    def head(self, x, y, s):
        """A red label above a group of boxes. 24 high."""
        self.out.append(f'<rect x="{x}" y="{y}" width="{len(s) * 8.6 + 16:.0f}" height="24" fill="{RED}"/>')
        self.text(x + 8, y + 17, s, 14, BACK, True)

    def box(self, x, y, w, h, title, lines=(), red=False):
        """Needs 40 in height for the title and 20 for each line."""
        for l, size in [(title, 15)] + [(l, 13) for l in lines]:
            assert len(l) * size * WIDE <= w - 24, f"{self.path.name}: does not fit in {w}: {l}"
        assert h >= 38 + 20 * len(lines), f"{self.path.name}: not high enough: {title}"
        self._in(x, y, x + w, y + h, title)
        for (a, b, c, e, t) in self.boxes:
            assert x + w <= a or a + c <= x or y + h <= b or b + e <= y, f"{self.path.name}: {title} lies over {t}"
        self.boxes.append((x, y, w, h, title))
        self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BOX}" stroke="{RED if red else EDGE}" stroke-width="{2 if red else 1.5}"/>')
        self.text(x + 12, y + 25, title, 15, INK, True)
        for i, l in enumerate(lines): self.text(x + 12, y + 48 + i * 20, l, 13)

    def frame(self, x, y, w, h):
        """A red line around a group."""
        self._in(x, y, x + w, y + h, "frame")
        self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="{RED}" stroke-width="2"/>')

    def line(self, *points, red=True, dash=False):
        """An arrow through these points. End it 2 before a box."""
        for x, y in points: self._in(x, y, x, y, "line")
        color, m = (RED, "r") if red else (DIM, "d")
        s = ' stroke-dasharray="5 5"' if dash else ""
        self.out.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in points)}" fill="none" stroke="{color}" stroke-width="2"{s} marker-end="url(#{m})"/>')

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text("\n".join(self.out + ["</svg>", ""]))
        print("made", self.path.relative_to(CODE))
