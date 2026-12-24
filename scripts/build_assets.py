#!/usr/bin/env python3
"""Generate the animated SVGs used by README.md (dark and light variants).

    python scripts/build_assets.py

Everything is self-contained: SMIL animation only, no scripts, no external fonts or images.
GitHub renders these through <img>, which allows animation but blocks scripts.
"""

from __future__ import annotations

import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", text="#e6edf3", muted="#8b949e",
                 c1="#a371f7", c2="#58a6ff", c3="#3fb950", c4="#d29922", c5="#ff7b72", blob=0.20),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#1f2328", muted="#656d76",
                  c1="#8250df", c2="#0969da", c3="#1a7f37", c4="#9a6700", c5="#cf222e", blob=0.12),
}
MONO = "'JetBrains Mono','SF Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"


# ----------------------------------------------------------------------------- helpers
def n(x: float) -> str:
    return f"{x:.4f}".rstrip("0").rstrip(".")


def anim(attr: str, values, times, dur: float, extra: str = "") -> str:
    """One looping <animate>. keyTimes are clamped to be non-decreasing and to span 0..1."""
    ts, last = [], 0.0
    for t in times:
        last = min(max(t, last), 1.0)
        ts.append(last)
    ts[0], ts[-1] = 0.0, 1.0
    return (f'<animate attributeName="{attr}" values="{";".join(str(v) for v in values)}" '
            f'keyTimes="{";".join(n(t) for t in ts)}" dur="{n(dur)}s" repeatCount="indefinite" {extra}/>')


def appear(start: float, total: float, fade: float = 0.25, hold_end: float = 0.5) -> str:
    """Opacity 0 until ``start``, fade in, stay, then fade out just before the loop restarts."""
    return anim("opacity", [0, 0, 1, 1, 0],
                [0, start / total, (start + fade) / total, (total - hold_end) / total, 1], total)


def window(w: int, h: int, t: dict, title: str) -> str:
    return (f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>'
            f'<path d="M12.5 0.5 H{w - 12.5} A12 12 0 0 1 {w - 0.5} 12.5 V32 H0.5 V12.5 A12 12 0 0 1 12.5 0.5 Z" fill="{t["panel"]}"/>'
            f'<line x1="0.5" y1="32" x2="{w - 0.5}" y2="32" stroke="{t["border"]}"/>'
            f'<circle cx="20" cy="16" r="5" fill="#f85149" opacity="0.85"/>'
            f'<circle cx="38" cy="16" r="5" fill="#d29922" opacity="0.85"/>'
            f'<circle cx="56" cy="16" r="5" fill="#3fb950" opacity="0.85"/>'
            f'<text x="{w / 2}" y="20" text-anchor="middle" fill="{t["muted"]}" font-size="12" '
            f'font-family="{MONO}">{escape(title)}</text>')


def svg(w: int, h: int, body: str, label: str, defs: str = "") -> str:
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><defs>{defs}</defs>{body}</svg>\n')


# ----------------------------------------------------------------------------- hero
PHRASES = [
    "building AI agents that debug failed builds",
    "turning noisy logs into root causes",
    "giving LLMs real tools through MCP",
    "making the numbers come from code, not the model",
]
NODES = [(660, 70), (735, 38), (805, 105), (885, 55), (950, 120), (700, 175), (775, 225), (860, 170), (935, 235), (610, 215)]
EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (2, 7), (7, 4), (7, 8), (6, 7), (0, 5), (9, 5), (9, 6)]


def hero(t: dict) -> str:
    w, h = 1000, 280
    loop = 16.0
    defs = (f'<clipPath id="r"><rect width="{w}" height="{h}" rx="16"/></clipPath>'
            f'<filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="45"/></filter>'
            f'<linearGradient id="ng" x1="0" x2="1"><stop offset="0" stop-color="{t["c1"]}"/>'
            f'<stop offset="1" stop-color="{t["c2"]}"/></linearGradient>')
    parts = [f'<rect width="{w}" height="{h}" rx="16" fill="{t["bg"]}"/>',
             f'<g clip-path="url(#r)">',
             f'<circle cx="140" cy="70" r="130" fill="{t["c1"]}" opacity="{t["blob"]}" filter="url(#b)">'
             + anim("cx", [140, 300, 140], [0, 0.5, 1], 14) + "</circle>",
             f'<circle cx="860" cy="230" r="150" fill="{t["c2"]}" opacity="{t["blob"]}" filter="url(#b)">'
             + anim("cx", [860, 720, 860], [0, 0.5, 1], 17) + "</circle>",
             '</g>',
             f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{t["border"]}"/>']
    # network of agents and tools
    for a, b in EDGES:
        (x1, y1), (x2, y2) = NODES[a], NODES[b]
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["border"]}" stroke-width="1.5"/>')
    for i, (a, b) in enumerate(EDGES):
        if i % 2 == 0:
            (x1, y1), (x2, y2) = NODES[a], NODES[b]
            col = (t["c1"], t["c2"], t["c3"])[i % 3]
            parts.append(f'<circle r="3" fill="{col}"><animateMotion dur="{2.4 + (i % 4) * 0.5}s" '
                         f'begin="{n(i * 0.4)}s" repeatCount="indefinite" path="M{x1} {y1} L{x2} {y2}"/></circle>')
    for i, (x, y) in enumerate(NODES):
        col = (t["c1"], t["c2"], t["c3"])[i % 3]
        parts.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{t["bg"]}" stroke="{col}" stroke-width="2">'
                     + anim("r", [6, 8.5, 6], [0, 0.5, 1], 3 + (i % 3) * 0.6, f'begin="{n(i * 0.37)}s"') + "</circle>")
    # text
    parts += [
        f'<text x="48" y="112" font-family="{SANS}" font-size="46" font-weight="700" fill="url(#ng)">Shivansh Shrish Tripathi</text>',
        f'<text x="50" y="148" font-family="{SANS}" font-size="20" fill="{t["text"]}">AI Engineer · Bengaluru, India</text>',
        f'<text x="50" y="196" font-family="{MONO}" font-size="17" fill="{t["c3"]}">&gt;</text>',
    ]
    k = len(PHRASES)
    for i, p in enumerate(PHRASES):
        a, b = i / k, (i + 1) / k
        if i == 0:
            vals, times = [1, 1, 0, 0], [0, b - 0.03, b - 0.005, 1]
        elif i == k - 1:
            vals, times = [0, 0, 1, 1, 0], [0, a, a + 0.03, 1 - 0.03, 1]
        else:
            vals, times = [0, 0, 1, 1, 0, 0], [0, a, a + 0.03, b - 0.03, b - 0.005, 1]
        parts.append(f'<text x="70" y="196" font-family="{MONO}" font-size="17" fill="{t["text"]}">{escape(p)}'
                     + anim("opacity", vals, times, loop) + "</text>")
    parts.append(f'<text x="50" y="246" font-family="{MONO}" font-size="13" fill="{t["muted"]}">'
                 'agents  ·  rag  ·  mcp  ·  context engineering  ·  agent evaluation</text>')
    return svg(w, h, "".join(parts), "Shivansh Shrish Tripathi, AI Engineer", defs)


# ----------------------------------------------------------------------------- terminal
TERMINAL = [
    ("cmd", "whoami"),
    ("out", "shivansh · AI engineer · Bengaluru"),
    ("cmd", "cat focus.txt"),
    ("out", "✓ agents that call tools, not just chat"),
    ("out", "✓ retrieval grounded in real data"),
    ("out", "✓ numbers computed by code, never guessed by the model"),
    ("cmd", 'agent ask "why did this build fail?"'),
    ("out", "→ log: 2.0M tokens, model context 128k → 19 chunks"),
    ("out", "→ map: 19 chunk analyses in parallel · reduce: 1 report"),
    ("out", '→ root cause: dependency download timed out in stage "Build"'),
    ("dim", "# illustrative output; chunk plan as computed by log-analyzer"),
]


def terminal(t: dict) -> str:
    w, ch, lh, fs = 760, 8.4, 24, 14
    pad_top = 62
    h = pad_top + lh * (len(TERMINAL) + 1) + 18
    # schedule
    sched, cur = [], 0.6
    for kind, text in TERMINAL:
        if kind == "cmd":
            dur = len(text) * 0.045
            sched.append((cur, cur + dur))
            cur += dur + 0.55
        else:
            sched.append((cur, cur))
            cur += 0.5
    total = cur + 4.5
    body = [window(w, h, t, "shivansh@agents: ~")]
    defs = []
    for i, ((kind, text), (s, e)) in enumerate(zip(TERMINAL, sched)):
        y = pad_top + i * lh
        if kind == "cmd":
            W = len(text) * ch
            defs.append(f'<clipPath id="c{i}"><rect x="{44}" y="{y - 16}" width="0" height="{lh}">'
                        + anim("width", [0, 0, W, W, 0], [0, s / total, e / total, (total - 0.5) / total, 1], total)
                        + "</rect></clipPath>")
            body.append(
                f'<g><text x="24" y="{y}" font-family="{MONO}" font-size="{fs}" fill="{t["c3"]}">$</text>'
                f'<text x="44" y="{y}" font-family="{MONO}" font-size="{fs}" fill="{t["text"]}" textLength="{n(W)}" '
                f'lengthAdjust="spacingAndGlyphs" clip-path="url(#c{i})">{escape(text)}</text>'
                f'<rect x="44" y="{y - 13}" width="8" height="17" fill="{t["c2"]}" opacity="0">'
                + anim("x", [44, 44, 44 + W, 44 + W, 44], [0, s / total, e / total, (e + 0.01) / total, 1], total)
                + anim("opacity", [0, 0, 1, 1, 0, 0],
                       [0, s / total, (s + 0.01) / total, e / total, (e + 0.4) / total, 1], total)
                + "</rect>" + appear(s, total, 0.1) + "</g>")
        else:
            col = t["muted"] if kind == "dim" else t["text"]
            body.append(f'<text x="44" y="{y}" font-family="{MONO}" font-size="{fs - (1 if kind == "dim" else 0)}" '
                        f'fill="{col}">{escape(text)}' + appear(s, total) + "</text>")
    y = pad_top + len(TERMINAL) * lh
    body.append(f'<g><text x="24" y="{y}" font-family="{MONO}" font-size="{fs}" fill="{t["c3"]}">$</text>'
                f'<rect x="44" y="{y - 13}" width="8" height="17" fill="{t["c2"]}">'
                '<animate attributeName="opacity" values="1;0" keyTimes="0;0.5" dur="1s" calcMode="discrete" '
                'repeatCount="indefinite"/></rect>' + appear(cur, total) + "</g>")
    return svg(w, int(h), "".join(body), "Animated terminal introducing Shivansh", "".join(defs))


# ----------------------------------------------------------------------------- flow
FLOW = ["Question", "Router", "LLM agent|tool calling", "Tools", "Elasticsearch", "Python|computes metrics", "Answer"]


def flow(t: dict) -> str:
    w, h, bw, bh, gap, y0 = 940, 250, 104, 56, 28, 70
    x0 = (w - (len(FLOW) * bw + (len(FLOW) - 1) * gap)) / 2
    cy = y0 + bh / 2
    loop = 9.0
    parts = [f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>',
             f'<text x="{w / 2}" y="32" text-anchor="middle" font-family="{SANS}" font-size="15" font-weight="600" '
             f'fill="{t["text"]}">The model decides what to do. Code does the counting.</text>']
    xs = [x0 + i * (bw + gap) for i in range(len(FLOW))]
    # connectors
    for i in range(len(FLOW) - 1):
        parts.append(f'<line x1="{n(xs[i] + bw)}" y1="{cy}" x2="{n(xs[i + 1])}" y2="{cy}" stroke="{t["border"]}" stroke-width="2"/>')
    # travelling packets
    path = f"M{n(xs[0] + bw)} {cy} L{n(xs[-1])} {cy}"
    for k in range(4):
        parts.append(f'<circle r="4" cy="0" fill="{t["c2"]}"><animateMotion dur="{loop}s" begin="{n(k * loop / 4)}s" '
                     f'repeatCount="indefinite" path="{path}"/></circle>')
    # nodes, highlighted in sequence
    for i, label in enumerate(FLOW):
        hot = i in (2, 5)
        col = t["c1"] if i == 2 else (t["c3"] if i == 5 else t["c2"])
        a, b = i / len(FLOW), (i + 1) / len(FLOW)
        parts.append(f'<rect x="{n(xs[i])}" y="{y0}" width="{bw}" height="{bh}" rx="10" fill="{t["panel"]}" '
                     f'stroke="{col if hot else t["border"]}" stroke-width="{2 if hot else 1.2}"/>')
        parts.append(f'<rect x="{n(xs[i])}" y="{y0}" width="{bw}" height="{bh}" rx="10" fill="{col}" opacity="0">'
                     + anim("opacity", [0, 0, 0.22, 0, 0], [0, a * 0.8, (a + b) / 2 * 0.8, b * 0.8, 1], loop) + "</rect>")
        lines = label.split("|")
        for j, line in enumerate(lines):
            ty = cy + 5 + (j - (len(lines) - 1) / 2) * 15 - (0 if len(lines) == 1 else 0)
            parts.append(f'<text x="{n(xs[i] + bw / 2)}" y="{n(ty)}" text-anchor="middle" font-family="{SANS}" '
                         f'font-size="{13 if j == 0 else 11}" font-weight="{600 if j == 0 else 400}" '
                         f'fill="{t["text"] if j == 0 else t["muted"]}">{escape(line)}</text>')
    # feedback loop: metrics return to the agent as JSON
    x_from, x_to = xs[5] + bw / 2, xs[2] + bw / 2
    yb = y0 + bh
    parts.append(f'<path d="M{n(x_from)} {yb} C{n(x_from)} {yb + 70}, {n(x_to)} {yb + 70}, {n(x_to)} {yb + 3}" '
                 f'fill="none" stroke="{t["c3"]}" stroke-width="2" stroke-dasharray="6 6">'
                 '<animate attributeName="stroke-dashoffset" from="0" to="-24" dur="1.2s" repeatCount="indefinite"/></path>')
    parts.append(f'<path d="M{n(x_to)} {yb + 3} l-5 9 l10 0 z" fill="{t["c3"]}"/>')
    parts.append(f'<text x="{n((x_from + x_to) / 2)}" y="{yb + 62}" text-anchor="middle" font-family="{MONO}" '
                 f'font-size="12" fill="{t["c3"]}">metrics returned as JSON</text>')
    parts.append(f'<text x="{w / 2}" y="{h - 16}" text-anchor="middle" font-family="{SANS}" font-size="12" '
                 f'fill="{t["muted"]}">Reproducible numbers: the LLM routes and formats, it never counts.</text>')
    return svg(w, h, "".join(parts), "Animated diagram: question, router, LLM agent, tools, Elasticsearch, Python metrics, answer")


# ----------------------------------------------------------------------------- chat demo
def chat(t: dict) -> str:
    w, h = 760, 392
    question = "what is the failure rate of shop-deploy in the last 3 days?"
    chip = "⚙ pipeline_insights · intent=failure_rate · pipeline=shop-deploy · last_days=3"
    fs, ch = 13, 7.8
    qw = len(question) * ch
    s_q, e_q = 0.8, 0.8 + len(question) * 0.04
    s_chip = e_q + 0.7
    s_flow = s_chip + 0.9
    rows = [("Total executions", "13", t["text"]), ("Failed executions", "4", t["text"]), ("Failure rate", "30.77%", t["c5"])]
    s_card = s_flow + 0.9
    s_rows = [s_card + 0.6 + 0.5 * i for i in range(len(rows))]
    s_bar = s_rows[-1] + 0.4
    total = s_bar + 6
    bw = qw + 28
    bx = w - 24 - bw
    defs = (f'<clipPath id="q"><rect x="{n(bx + 14)}" y="52" width="0" height="36">'
            + anim("width", [0, 0, qw, qw, 0], [0, s_q / total, e_q / total, (total - 0.5) / total, 1], total)
            + "</rect></clipPath>")
    body = [window(w, h, t, "es-agent · chat"),
            f'<rect x="{n(bx)}" y="52" width="{n(bw)}" height="36" rx="10" fill="{t["c2"]}" fill-opacity="0.16"'
            f' stroke="{t["c2"]}">' + appear(s_q, total, 0.15) + "</rect>",
            f'<text x="{n(bx + 14)}" y="75" font-family="{MONO}" font-size="{fs}" fill="{t["text"]}" textLength="{n(qw)}" '
            f'lengthAdjust="spacingAndGlyphs" clip-path="url(#q)">{escape(question)}</text>',
            # tool call chip
            f'<g><rect x="24" y="104" width="{n(len(chip) * 7.4 + 28)}" height="30" rx="15" fill="{t["panel"]}" '
            f'stroke="{t["c4"]}"/><text x="38" y="123" font-family="{MONO}" font-size="12" fill="{t["c4"]}" '
            f'textLength="{n(len(chip) * 7.4)}" lengthAdjust="spacingAndGlyphs">{escape(chip)}</text>'
            + appear(s_chip, total) + "</g>",
            f'<text x="26" y="156" font-family="{MONO}" font-size="12" fill="{t["muted"]}">elasticsearch → python computes the metrics → llm formats the answer'
            + appear(s_flow, total) + "</text>",
            # answer card
            f'<g><rect x="24" y="170" width="712" height="190" rx="10" fill="{t["panel"]}" stroke="{t["border"]}"/>'
            f'<text x="44" y="198" font-family="{SANS}" font-size="15" font-weight="700" fill="{t["c2"]}">shop-deploy · last 3 days</text>'
            f'<line x1="44" y1="210" x2="716" y2="210" stroke="{t["border"]}"/>' + appear(s_card, total) + "</g>"]
    for i, ((label, value, col), s) in enumerate(zip(rows, s_rows)):
        y = 236 + i * 28
        body.append(f'<g><text x="44" y="{y}" font-family="{SANS}" font-size="14" fill="{t["muted"]}">{label}</text>'
                    f'<text x="716" y="{y}" text-anchor="end" font-family="{MONO}" font-size="15" font-weight="700" '
                    f'fill="{col}">{value}</text>' + appear(s, total) + "</g>")
    bar_w = 672 * 0.3077
    body.append(f'<g><rect x="44" y="326" width="672" height="8" rx="4" fill="{t["border"]}"/>'
                f'<rect x="44" y="326" width="0" height="8" rx="4" fill="{t["c5"]}">'
                + anim("width", [0, 0, bar_w, bar_w, 0], [0, s_bar / total, (s_bar + 1.2) / total, (total - 0.5) / total, 1], total)
                + "</rect>" + appear(s_bar, total, 0.1) + "</g>")
    body.append(f'<text x="24" y="{h - 14}" font-family="{SANS}" font-size="11" fill="{t["muted"]}">'
                'Demo run on the synthetic dataset that ships with the es-agent repo.</text>')
    return svg(w, h, "".join(body), "Animated chat: a question about failure rate and the computed answer", defs)


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("hero", hero), ("terminal", terminal), ("flow", flow), ("chat", chat)):
        for mode, theme in THEMES.items():
            path = os.path.join(OUT, f"{name}-{mode}.svg")
            with open(path, "w", encoding="utf-8") as f:
                f.write(fn(theme))
            print(path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
