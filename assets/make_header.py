"""Generates assets/header.svg (dark) and assets/header-light.svg (light) from one template.
Run: python3 assets/make_header.py   — edit TEXT / PALETTES below, never the SVGs by hand."""
import os

NAME = "Kamar Alam"
ROLE = "AI Engineer @ CoachEasily · Founder, KVL Business Solutions"
LINES = [
    ("✔", "LLM apps · AI agents · voice AI · chatbots · AI automation"),
    ("✔", "AI calling, live EN→Hindi translation, viral-video prediction"),
    ("✔", "25+ AI &amp; SaaS apps live on self-hosted infrastructure"),
]
PROMPT = "$ turning ideas into AI products — Patna, India"

PALETTES = {
    "header.svg": dict(bg1="#0B0F1A", bg2="#131A2B", g1="#F5D27A", g2="#D4A853", glow="#D4A853", grid="#FFFFFF",
                       grid_op="0.04", role="#C9D1E0", mono="#8FA3BF", ok="#34D399", node="#1E2740",
                       edge="#D4A853", n_in="#60A5FA", n_hid="#D4A853", n_out="#34D399", label="#C9D1E0", chip="#D4A853"),
    "header-light.svg": dict(bg1="#FBF8F1", bg2="#F1EBDD", g1="#B8862E", g2="#8A6118", glow="#D4A853", grid="#000000",
                             grid_op="0.05", role="#2B3345", mono="#55627A", ok="#0E9F6E", node="#FFFFFF",
                             edge="#B8862E", n_in="#2563EB", n_hid="#B8862E", n_out="#0E9F6E", label="#2B3345", chip="#8A6118"),
}

# neural network: 3 inputs → 4 hidden → 2 outputs, drawn on the right
LAYERS = [(0, [55, 115, 175]), (120, [35, 90, 145, 200]), (240, [80, 150])]


def network(p):
    ox, oy = 870, 48
    edges, nodes, i = [], [], 0
    for (x1, ys1), (x2, ys2) in zip(LAYERS, LAYERS[1:]):
        for y1 in ys1:
            for y2 in ys2:
                d = (i % 7) * 0.35
                edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="syn" style="animation-delay:{d:.2f}s"/>')
                i += 1
    colors = [p["n_in"], p["n_hid"], p["n_out"]]
    for li, (x, ys) in enumerate(LAYERS):
        for ni, y in enumerate(ys):
            d = (li * 0.5 + ni * 0.25)
            nodes.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{p["node"]}" stroke="{colors[li]}" stroke-width="2.5" class="neu" style="animation-delay:{d:.2f}s"/>')
    labels = (f'<text x="0" y="232" class="lbl">input</text><text x="120" y="232" class="lbl">hidden</text>'
              f'<text x="240" y="232" class="lbl">output</text>')
    return (f'<g transform="translate({ox},{oy})" stroke="{p["edge"]}" stroke-width="1.4">' + "".join(edges) + "</g>"
            f'<g transform="translate({ox},{oy})">' + "".join(nodes) + labels + "</g>")


def svg(p):
    lines = "".join(
        f'<text class="mono line l{k+1}" y="{k*26}"><tspan class="ok">{m}</tspan> {t}</text>' for k, (m, t) in enumerate(LINES))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="{NAME} — AI Engineer at CoachEasily · Founder, KVL Business Solutions">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["g1"]}"/><stop offset="1" stop-color="{p["g2"]}"/></linearGradient>
    <radialGradient id="glow" cx="0.82" cy="0.35" r="0.55"><stop offset="0" stop-color="{p["glow"]}" stop-opacity="0.24"/><stop offset="1" stop-color="{p["glow"]}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{p["grid"]}" stroke-opacity="{p["grid_op"]}"/></pattern>
    <style>
      .name{{font:700 56px 'Segoe UI',Inter,Helvetica,Arial,sans-serif;fill:url(#gold);letter-spacing:1px}}
      .role{{font:600 22px 'Segoe UI',Inter,Helvetica,Arial,sans-serif;fill:{p["role"]}}}
      .mono{{font:500 17px 'SFMono-Regular',Menlo,Consolas,monospace;fill:{p["mono"]}}}
      .ok{{fill:{p["ok"]}}}
      .chip{{font:700 13px 'SFMono-Regular',Menlo,Consolas,monospace;fill:{p["chip"]};letter-spacing:2px}}
      .lbl{{font:500 11px 'SFMono-Regular',Menlo,Consolas,monospace;fill:{p["label"]};text-anchor:middle;opacity:.8}}
      .line{{opacity:0;animation:show .5s ease forwards}}
      .l1{{animation-delay:.4s}}.l2{{animation-delay:1.1s}}.l3{{animation-delay:1.8s}}.l4{{animation-delay:2.5s}}
      .cursor{{animation:blink 1s steps(1) infinite}}
      .syn{{stroke-opacity:.15;animation:fire 2.8s ease-in-out infinite}}
      .neu{{animation:pulse 2.8s ease-in-out infinite}}
      @keyframes show{{to{{opacity:1}}}}
      @keyframes blink{{50%{{opacity:0}}}}
      @keyframes fire{{0%,100%{{stroke-opacity:.12}}45%{{stroke-opacity:.85}}}}
      @keyframes pulse{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
    </style>
  </defs>
  <rect width="1200" height="300" rx="18" fill="url(#bg)"/>
  <rect width="1200" height="300" rx="18" fill="url(#grid)"/>
  <rect width="1200" height="300" rx="18" fill="url(#glow)"/>
  <text x="62" y="52" class="chip">◆ AI ENGINEER</text>
  <text x="60" y="108" class="name">{NAME}</text>
  <text x="62" y="144" class="role">{ROLE}</text>
  <g transform="translate(62,182)">{lines}<text class="mono line l4" y="78">{PROMPT}<tspan class="cursor"> ▌</tspan></text></g>
  {network(p)}
</svg>
'''


here = os.path.dirname(os.path.abspath(__file__))
for fname, pal in PALETTES.items():
    with open(os.path.join(here, fname), "w") as f:
        f.write(svg(pal))
    print("wrote", fname)
