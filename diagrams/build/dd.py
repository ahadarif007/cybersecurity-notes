"""Small drawing helpers that follow the diagram-design skill's default skin.

Every diagram is a self-contained HTML file with one inline SVG
(see ~/.claude/skills/diagram-design/SKILL.md). Geometry sits on a 4px grid,
arrows are drawn before boxes, connectors are straight or rounded right-angle
elbows, and every arrow label sits on an opaque paper mask with a gap.
"""
from html import escape

PAPER = "#f5f5f5"
PAPER2 = "#ececec"
INK = "#2d3142"
MUTED = "#4f5d75"
SOFT = "#5a6580"
ACCENT = "#bf4520"
ACCENT_TINT = "rgba(191,69,32,0.08)"
LINK = "#2e5aa8"
RULE = "rgba(45,49,66,0.12)"
RULE_SOLID = "#bfc0c0"

SANS = "'Geist', system-ui, sans-serif"
MONO = "'Geist Mono', ui-monospace, monospace"
SERIF = "'Instrument Serif', 'Noto Serif', serif"

# Type ramp, one step above the standard ramp so labels stay legible when a
# Markdown viewer scales the 960px canvas down to its column width.
NAME = 14
SUB = 11
LABEL = 10
EYEBROW = 9
CALLOUT = 17

KINDS = {
    "backend": ("#ffffff", INK, None),
    "focal": (ACCENT_TINT, ACCENT, None),
    "store": ("rgba(45,49,66,0.05)", MUTED, None),
    "external": ("rgba(45,49,66,0.03)", "rgba(45,49,66,0.30)", None),
    "input": ("rgba(79,93,117,0.10)", SOFT, None),
    "optional": ("rgba(45,49,66,0.02)", "rgba(45,49,66,0.20)", "4,3"),
    "security": ("rgba(191,69,32,0.05)", "rgba(191,69,32,0.50)", "4,4"),
}


def tw(text, size, mono=False):
    """Width budget from the style guide: 0.60em sans, 0.62em mono per char."""
    return len(text) * size * (0.62 if mono else 0.60)


def g4(v):
    """Round up to the 4px grid."""
    return int(-(-v // 4) * 4)


class D:
    def __init__(self, slug, title, desc, eyebrow, h, w=960):
        self.slug, self.title, self.desc, self.eyebrow = slug, title, desc, eyebrow
        self.w, self.h = w, h
        self.arrows, self.nodes, self.top = [], [], []

    # ---------- connectors (painted first) ----------
    def _marker(self, color):
        return {ACCENT: "arrow-accent", LINK: "arrow-link"}.get(color, "arrow")

    def line(self, x1, y1, x2, y2, color=MUTED, dashed=False, head=True, width=1.2):
        dash = ' stroke-dasharray="5,4"' if dashed else ""
        mk = f' marker-end="url(#{self._marker(color)})"' if head else ""
        self.arrows.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
            f'stroke-width="{width}"{dash}{mk}/>')

    def elbow(self, pts, color=MUTED, dashed=False, head=True, r=8):
        """Orthogonal polyline with quarter-arc corners of radius r."""
        d = f"M{pts[0][0]},{pts[0][1]}"
        for i in range(1, len(pts) - 1):
            (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
            sx = (x1 > x0) - (x1 < x0); sy = (y1 > y0) - (y1 < y0)
            ex = (x2 > x1) - (x2 < x1); ey = (y2 > y1) - (y2 < y1)
            ax, ay = x1 - sx * r, y1 - sy * r
            bx, by = x1 + ex * r, y1 + ey * r
            sweep = 1 if (sx * ey - sy * ex) > 0 else 0
            d += f" L{ax},{ay} A{r},{r} 0 0 {sweep} {bx},{by}"
        d += f" L{pts[-1][0]},{pts[-1][1]}"
        dash = ' stroke-dasharray="5,4"' if dashed else ""
        mk = f' marker-end="url(#{self._marker(color)})"' if head else ""
        self.arrows.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.2"{dash}{mk}/>')

    def label(self, cx, y_line, text, side="above", color=SOFT, x_line=None):
        """Arrow label on an opaque mask, 8px clear of its stroke."""
        text = text.upper()
        w = g4(tw(text, LABEL, mono=True) + 12)
        h = 16
        if side == "above":
            mx, my = cx - w / 2, y_line - 8 - h
        elif side == "below":
            mx, my = cx - w / 2, y_line + 8
        elif side == "right":  # beside a vertical segment at x_line
            mx, my = x_line + 8, y_line - h / 2
        else:  # left
            mx, my = x_line - 8 - w, y_line - h / 2
        self.arrows.append(
            f'<rect x="{mx:g}" y="{my:g}" width="{w}" height="{h}" rx="2" fill="{PAPER}"/>'
            f'<text x="{mx + w / 2:g}" y="{my + 11.5:g}" fill="{color}" font-size="{LABEL}" '
            f'font-family="{MONO}" text-anchor="middle" letter-spacing="0.04em">{escape(text)}</text>')

    # ---------- nodes (painted after connectors) ----------
    def node(self, x, y, w, h, name, sub=(), kind="backend", tag=None, name_color=None):
        fill, stroke, dash = KINDS[kind]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{PAPER}"/>',
               f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" '
               f'stroke="{stroke}" stroke-width="1"{da}/>']
        lines = [s for s in sub if s]
        block = NAME + len(lines) * (SUB + 6)
        ty = y + (h - block) / 2 + NAME - 2
        if tag:
            tg = tag.upper(); tw_ = g4(tw(tg, EYEBROW - 1, True) + 10)
            out.append(f'<rect x="{x + 8}" y="{y + 8}" width="{tw_}" height="14" rx="2" '
                       f'fill="none" stroke="{stroke}" stroke-opacity="0.55" stroke-width="0.8"/>'
                       f'<text x="{x + 8 + tw_ / 2:g}" y="{y + 18}" fill="{SOFT}" font-size="{EYEBROW - 1}" '
                       f'font-family="{MONO}" text-anchor="middle" letter-spacing="0.08em">{escape(tg)}</text>')
            ty = max(ty, y + 22 + NAME + 4)
        nc = name_color or (ACCENT if kind == "focal" else INK)
        cx = x + w / 2
        out.append(f'<text x="{cx:g}" y="{ty:g}" fill="{nc}" font-size="{NAME}" font-weight="600" '
                   f'font-family="{SANS}" text-anchor="middle">{escape(name)}</text>')
        for i, s in enumerate(lines):
            out.append(f'<text x="{cx:g}" y="{ty + (i + 1) * (SUB + 6):g}" fill="{MUTED}" font-size="{SUB}" '
                       f'font-family="{MONO}" text-anchor="middle">{escape(s)}</text>')
        self.nodes.append("".join(out))
        return (x, y, w, h)

    def text(self, x, y, s, size=SUB, color=MUTED, font=MONO, anchor="start", weight=None,
             italic=False, spacing=None, layer="top"):
        extra = (f' font-weight="{weight}"' if weight else "") + \
                (' font-style="italic"' if italic else "") + \
                (f' letter-spacing="{spacing}"' if spacing else "")
        el = (f'<text x="{x:g}" y="{y:g}" fill="{color}" font-size="{size}" font-family="{font}" '
              f'text-anchor="{anchor}"{extra}>{escape(s)}</text>')
        (self.top if layer == "top" else self.arrows).append(el)

    def raw(self, svg, layer="top"):
        {"top": self.top, "under": self.arrows, "nodes": self.nodes}[layer].append(svg)

    def callout(self, x, y, s, anchor="start", color=MUTED):
        self.text(x, y, s, size=CALLOUT, color=color, font=SERIF, anchor=anchor, italic=True)

    def eyebrow_text(self, x, y, s, color=SOFT, anchor="start"):
        self.text(x, y, s.upper(), size=EYEBROW + 1, color=color, anchor=anchor, spacing="0.14em")

    def legend(self, y, items):
        """Horizontal legend strip. items: (kind | 'arrow' | 'arrow-accent' | 'dashed', label)."""
        self.raw(f'<line x1="32" y1="{y}" x2="{self.w - 32}" y2="{y}" stroke="rgba(45,49,66,0.10)" stroke-width="0.8"/>')
        self.eyebrow_text(32, y + 24, "Legend", color=MUTED)
        x = 112
        for kind, lab in items:
            if kind in KINDS:
                fill, stroke, dash = KINDS[kind]
                da = f' stroke-dasharray="{dash}"' if dash else ""
                self.raw(f'<rect x="{x}" y="{y + 14}" width="20" height="14" rx="3" fill="{fill}" stroke="{stroke}"{da}/>')
            else:
                col = ACCENT if kind == "arrow-accent" else MUTED
                da = ' stroke-dasharray="5,4"' if kind == "dashed" else ""
                self.raw(f'<line x1="{x}" y1="{y + 21}" x2="{x + 20}" y2="{y + 21}" stroke="{col}" stroke-width="1.2"{da}/>')
            self.text(x + 28, y + 25, lab, size=SUB, color=MUTED, font=SANS)
            x += 28 + g4(tw(lab, SUB) + 28)

    def html(self):
        s = self.slug
        svg = f'''<svg viewBox="0 0 {self.w} {self.h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{s}-title {s}-desc">
        <title id="{s}-title">{escape(self.title)}</title>
        <desc id="{s}-desc">{escape(self.desc)}</desc>
        <defs>
          <marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>
          <marker id="arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACCENT}"/></marker>
          <marker id="arrow-link" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{LINK}"/></marker>
        </defs>
        <rect width="100%" height="100%" fill="{PAPER}"/>
        {"".join(self.arrows)}
        {"".join(self.nodes)}
        {"".join(self.top)}
      </svg>'''
        return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(self.title)}</title>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: 'Geist', system-ui, sans-serif; background: {PAPER}; color: {INK};
           min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 3rem 2rem; }}
    .frame {{ max-width: 1200px; width: 100%; }}
    .diagram-container {{ width: 100%; overflow-x: auto; }}
    .eyebrow {{ font-family: 'Geist Mono', ui-monospace, monospace; font-size: 0.66rem; font-weight: 500;
               letter-spacing: 0.18em; text-transform: uppercase; color: {MUTED}; margin-bottom: 0.5rem; }}
    h1 {{ font-family: 'Instrument Serif', serif; font-size: clamp(1.5rem, 2.4vw + 0.75rem, 2rem);
          font-weight: 400; letter-spacing: -0.02em; line-height: 1.15; margin-bottom: 1.5rem; }}
    svg {{ width: 100%; min-width: {self.w}px; display: block; }}
    @media print {{ .diagram-container {{ overflow-x: visible; }} svg {{ min-width: 0; }} }}
  </style>
</head>
<body>
  <div class="frame">
    <p class="eyebrow">{escape(self.eyebrow)} · CSSP revision</p>
    <h1>{escape(self.title)}</h1>
    <div class="diagram-container">
      {svg}
    </div>
  </div>
</body>
</html>
'''


def row(d, y, h, specs, gap=48, x0=32, x1=None, labels=None):
    """Boxes of given widths, spread across [x0, x1] and joined by straight arrows.
    specs: (name, [sub lines], width, kind)."""
    x1 = x1 or d.w - 32
    total = sum(sp[2] for sp in specs)
    n = len(specs)
    gap = (x1 - x0 - total) // (n - 1) if n > 1 else 0
    boxes, x = [], x0
    for name, subs, w, kind in specs:
        boxes.append(d.node(x, y, w, h, name, subs, kind=kind))
        x += w + gap
    for i in range(n - 1):
        ax = boxes[i][0] + boxes[i][2]
        bx = boxes[i + 1][0]
        col = ACCENT if specs[i + 1][3] == "focal" else MUTED
        d.line(ax, y + h / 2, bx - 1, y + h / 2, color=col)
        if labels and labels[i]:
            d.label((ax + bx) / 2, y + h / 2, labels[i])
    return boxes


def chain(d, y, items, x0=32, x1=None, gap=48, h=88, labels=None, kinds=None, label_side="above"):
    """A left-to-right row of equal boxes joined by straight arrows."""
    x1 = x1 or d.w - 32
    n = len(items)
    w = g4((x1 - x0 - gap * (n - 1)) / n)
    gap = (x1 - x0 - w * n) // (n - 1) if n > 1 else 0
    boxes = []
    for i, it in enumerate(items):
        name, sub = it[0], it[1:]
        kind = (kinds or {}).get(i, "backend")
        x = x0 + i * (w + gap)
        boxes.append(d.node(x, y, w, h, name, sub, kind=kind))
    for i in range(n - 1):
        ax = boxes[i][0] + w
        bx = boxes[i + 1][0]
        col = ACCENT if (kinds or {}).get(i + 1) == "focal" else MUTED
        d.line(ax, y + h / 2, bx - 1, y + h / 2, color=col)
        if labels and labels[i]:
            d.label((ax + bx) / 2, y + h / 2, labels[i], side=label_side)
    return boxes, w
