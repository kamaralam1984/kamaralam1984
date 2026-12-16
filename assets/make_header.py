"""Generates every animated SVG used by the profile README, in a dark and a light version:
  header.svg / header-light.svg   banner: AI chip, shimmering name, typed lines, neural network with travelling signals
  typing.svg / typing-light.svg   rotating typed tagline
  ticker.svg / ticker-light.svg   scrolling ticker of live sites
Run: python3 assets/make_header.py  — edit the texts / palettes below, never the SVGs by hand.
GitHub shows SVGs as images: CSS and SMIL animations run, JavaScript does not."""
import os

NAME = "Kamar Alam"
ROLE = "AI Engineer @ CoachEasily · Founder, KVL Business Solutions"
LINES = [
    "LLM apps · AI agents · voice AI · chatbots · AI automation",
    "AI calling, live EN→Hindi translation, viral-video prediction",
    "25+ AI &amp; SaaS apps live on self-hosted infrastructure",
]
PROMPT = "$ turning ideas into AI products — Patna, India"
TAGLINES = [
    "Building LLM apps that ship to production",
    "Shipping voice AI: calling, translation, assistants",
    "Running AI agents with guardrails and fallbacks",
    "Self-hosting 25+ AI &amp; SaaS apps, zero cloud bill",
]
SITES = ["kvlbusinesssolutions.com", "kvltrack", "gravitypro", "vidyt.com", "aapkaplot.com", "growthos", "superai",
         "crm · Maxness", "restro", "school", "jewellery ERP demo", "naazcreation", "ai · Piyu", "bodytracker",
         "launcher-demo", "builder-demo", "wp-demo", "kamaralam"]

PAL = {
    "dark": dict(bg1="#0B0F1A", bg2="#131A2B", g1="#F5D27A", g2="#D4A853", shine="#FFF4CF", glow="#D4A853", grid="#FFFFFF",
                 grid_op="0.04", role="#C9D1E0", mono="#8FA3BF", ok="#34D399", node="#1E2740", edge="#D4A853",
                 n_in="#60A5FA", n_hid="#D4A853", n_out="#34D399", label="#C9D1E0", chip="#D4A853", spark="#FFE9A8",
                 text="#E8ECF4", line="#243049", card="#141B2D"),
    "light": dict(bg1="#FBF8F1", bg2="#F1EBDD", g1="#B8862E", g2="#8A6118", shine="#FFF7DC", glow="#D4A853", grid="#000000",
                  grid_op="0.05", role="#2B3345", mono="#55627A", ok="#0E9F6E", node="#FFFFFF", edge="#B8862E",
                  n_in="#2563EB", n_hid="#B8862E", n_out="#0E9F6E", label="#2B3345", chip="#8A6118", spark="#E0A82E",
                  text="#141824", line="#E6E1D3", card="#FFFFFF"),
}
FONT = "'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Menlo,Consolas,monospace"

# ── banner ────────────────────────────────────────────────────────────────────
LAYERS = [(0, [55, 115, 175]), (120, [35, 90, 145, 200]), (240, [80, 150])]


def network(p):
    edges, sparks, nodes, i = [], [], [], 0
    for (x1, ys1), (x2, ys2) in zip(LAYERS, LAYERS[1:]):
        for y1 in ys1:
            for y2 in ys2:
                edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="syn" style="animation-delay:{(i % 7) * .35:.2f}s"/>')
                if i % 2 == 0:  # a signal travels along every other synapse
                    dur, begin = 1.6 + (i % 5) * .25, (i % 9) * .3
                    sparks.append(
                        f'<circle r="3.2" fill="{p["spark"]}" opacity="0"><animateMotion dur="{dur:.2f}s" begin="{begin:.2f}s" '
                        f'repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}"/><animate attributeName="opacity" '
                        f'values="0;1;1;0" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/></circle>')
                i += 1
    colors = [p["n_in"], p["n_hid"], p["n_out"]]
    for li, (x, ys) in enumerate(LAYERS):
        for ni, y in enumerate(ys):
            nodes.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{p["node"]}" stroke="{colors[li]}" stroke-width="2.5" '
                         f'class="neu" style="animation-delay:{li * .5 + ni * .25:.2f}s"/>')
    labels = ('<text x="0" y="232" class="lbl">input</text><text x="120" y="232" class="lbl">hidden</text>'
              '<text x="240" y="232" class="lbl">output</text>')
    return (f'<g transform="translate(870,48)" stroke="{p["edge"]}" stroke-width="1.4">{"".join(edges)}</g>'
            f'<g transform="translate(870,48)">{"".join(sparks)}{"".join(nodes)}{labels}</g>')


def header(p):
    typed = []
    for k, t in enumerate(LINES + [PROMPT]):
        start = .5 + k * 1.1
        w = 780
        mark = '' if k == 3 else f'<tspan class="ok">✔</tspan> '
        typed.append(
            f'<clipPath id="c{k}"><rect x="-4" y="{k*26-18}" height="26" width="0">'
            f'<animate attributeName="width" from="0" to="{w}" begin="{start:.1f}s" dur="1s" fill="freeze"/></rect></clipPath>'
            f'<text class="mono" y="{k*26}" clip-path="url(#c{k})">{mark}{t}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="{NAME} — AI Engineer at CoachEasily · Founder, KVL Business Solutions">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p["g2"]}"/><stop offset=".45" stop-color="{p["g1"]}"/><stop offset=".5" stop-color="{p["shine"]}"/>
      <stop offset=".55" stop-color="{p["g1"]}"/><stop offset="1" stop-color="{p["g2"]}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-700 0;700 0" dur="4.5s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="goldline" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["g2"]}"/><stop offset=".5" stop-color="{p["g1"]}"/><stop offset="1" stop-color="{p["g2"]}"/></linearGradient>
    <radialGradient id="glow" cx="0.82" cy="0.35" r="0.55"><stop offset="0" stop-color="{p["glow"]}" stop-opacity="0.26"/><stop offset="1" stop-color="{p["glow"]}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{p["grid"]}" stroke-opacity="{p["grid_op"]}"/></pattern>
    <style>
      .name{{font:700 56px {FONT};fill:url(#gold);letter-spacing:1px}}
      .role{{font:600 22px {FONT};fill:{p["role"]}}}
      .mono{{font:500 17px {MONO};fill:{p["mono"]}}}
      .ok{{fill:{p["ok"]}}}
      .chip{{font:700 13px {MONO};fill:{p["chip"]};letter-spacing:2px;animation:pulse 2.4s ease-in-out infinite}}
      .lbl{{font:500 11px {MONO};fill:{p["label"]};text-anchor:middle;opacity:.8}}
      .syn{{stroke-opacity:.15;animation:fire 2.8s ease-in-out infinite}}
      .neu{{animation:pulse 2.8s ease-in-out infinite}}
      .glowpulse{{animation:breathe 6s ease-in-out infinite}}
      @keyframes fire{{0%,100%{{stroke-opacity:.12}}45%{{stroke-opacity:.85}}}}
      @keyframes pulse{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
      @keyframes breathe{{0%,100%{{opacity:.6}}50%{{opacity:1}}}}
    </style>
  </defs>
  <rect width="1200" height="300" rx="18" fill="url(#bg)"/>
  <rect width="1200" height="300" rx="18" fill="url(#grid)"/>
  <rect width="1200" height="300" rx="18" fill="url(#glow)" class="glowpulse"/>
  <rect x="3" y="3" width="1194" height="294" rx="16" fill="none" stroke="url(#goldline)" stroke-width="2.5" stroke-dasharray="2980" stroke-dashoffset="2980">
    <animate attributeName="stroke-dashoffset" from="2980" to="0" dur="2.6s" fill="freeze"/></rect>
  <rect x="3" y="3" width="1194" height="294" rx="16" fill="none" stroke="{p["shine"]}" stroke-width="3" stroke-linecap="round" stroke-dasharray="140 2840" opacity=".9">
    <animate attributeName="stroke-dashoffset" from="0" to="-2980" dur="6s" begin="2.6s" repeatCount="indefinite"/></rect>
  <line x1="62" y1="156" x2="62" y2="156" stroke="url(#goldline)" stroke-width="2.5" stroke-linecap="round">
    <animate attributeName="x2" from="62" to="560" dur="1.4s" begin=".3s" fill="freeze"/></line>
  {kvl_mark(p, 1010, 16, 0.62)}
  <text x="62" y="52" class="chip">◆ AI ENGINEER</text>
  <text x="60" y="108" class="name">{NAME}</text>
  <text x="62" y="144" class="role">{ROLE}</text>
  <g transform="translate(62,182)">{"".join(typed)}</g>
  {network(p)}
</svg>
'''


# ── KVL Business Solutions branding (official K·V·L mark from kvlbusinesssolutions.com, recoloured gold) ──
def kvl_mark(p, x, y, sc):
    return (f'<g transform="translate({x},{y}) scale({sc})">'
            f'<rect x="0" y="0" width="74" height="74" rx="16" fill="none" stroke="{p["g1"]}" stroke-width="2.5" opacity=".85"/>'
            f'<text x="37" y="44" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="26" fill="{p["g1"]}" letter-spacing="1.5">'
            f'K<tspan font-size="14" baseline-shift="25%">·</tspan>V<tspan font-size="14" baseline-shift="25%">·</tspan>L</text>'
            f'<text x="37" y="60" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="6.5" letter-spacing="2" fill="{p["mono"]}">BUSINESS</text>'
            f'<text x="86" y="33" font-family="{FONT}" font-weight="800" font-size="15" letter-spacing="2.2" fill="{p["role"]}">KVL BUSINESS</text>'
            f'<text x="86" y="52" font-family="{FONT}" font-weight="800" font-size="15" letter-spacing="2.2" fill="{p["g1"]}">SOLUTIONS</text></g>')


def brand(p):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="120" viewBox="0 0 900 120" role="img" aria-label="KVL Business Solutions — ERP, CRM, AI automation and SaaS · kvlbusinesssolutions.com">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>
    <linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["g2"]}" stop-opacity="0"/><stop offset=".5" stop-color="{p["g1"]}"/><stop offset="1" stop-color="{p["g2"]}" stop-opacity="0"/></linearGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["shine"]}" stop-opacity="0"/><stop offset=".5" stop-color="{p["shine"]}"/><stop offset="1" stop-color="{p["shine"]}" stop-opacity="0"/></linearGradient>
    <linearGradient id="word" x1="0" y1="0" x2="1" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="{p["g2"]}"/><stop offset=".45" stop-color="{p["g1"]}"/><stop offset=".5" stop-color="{p["shine"]}"/><stop offset=".55" stop-color="{p["g1"]}"/><stop offset="1" stop-color="{p["g2"]}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-500 0;600 0" dur="5s" repeatCount="indefinite"/></linearGradient>
  </defs>
  <rect width="900" height="120" rx="14" fill="url(#bg)"/>
  <rect x="0" y="8" width="900" height="1.6" fill="url(#gl)"/>
  <rect x="0" y="110" width="900" height="1.6" fill="url(#gl)"/>
  <rect x="-220" y="7.5" width="220" height="2.6" fill="url(#beam)"><animate attributeName="x" from="-220" to="900" dur="3.2s" repeatCount="indefinite"/></rect>
  <rect x="900" y="109.5" width="220" height="2.6" fill="url(#beam)"><animate attributeName="x" from="900" to="-220" dur="3.2s" repeatCount="indefinite"/></rect>
  <g transform="translate(40,23)">
    <rect x="0" y="0" width="74" height="74" rx="16" fill="none" stroke="{p["g1"]}" stroke-width="2.5" stroke-dasharray="270" stroke-dashoffset="270">
      <animate attributeName="stroke-dashoffset" from="270" to="0" dur="1.6s" fill="freeze"/></rect>
    <text x="37" y="44" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="26" fill="{p["g1"]}" letter-spacing="1.5">K<tspan font-size="14" baseline-shift="25%">·</tspan>V<tspan font-size="14" baseline-shift="25%">·</tspan>L</text>
    <text x="37" y="60" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="6.5" letter-spacing="2" fill="{p["mono"]}">BUSINESS</text>
  </g>
  <text x="140" y="58" font-family="{FONT}" font-weight="800" font-size="32" letter-spacing="4" fill="url(#word)">KVL BUSINESS SOLUTIONS</text>
  <text x="142" y="86" font-family="{MONO}" font-weight="500" font-size="15" fill="{p["mono"]}">ERP · CRM · AI automation · SaaS · mobile apps</text>
  <text x="860" y="86" text-anchor="end" font-family="{MONO}" font-weight="700" font-size="14" fill="{p["g1"]}">kvlbusinesssolutions.com ↗</text>
</svg>
'''


def divider(p):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="14" viewBox="0 0 900 14" role="img" aria-label="">
  <defs>
    <linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["g2"]}" stop-opacity="0"/><stop offset=".5" stop-color="{p["g1"]}"/><stop offset="1" stop-color="{p["g2"]}" stop-opacity="0"/></linearGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{p["shine"]}" stop-opacity="0"/><stop offset=".5" stop-color="{p["shine"]}"/><stop offset="1" stop-color="{p["shine"]}" stop-opacity="0"/></linearGradient>
  </defs>
  <rect x="0" y="6" width="900" height="1.8" fill="url(#gl)"/>
  <rect x="-160" y="5" width="160" height="3.8" rx="2" fill="url(#beam)"><animate attributeName="x" from="-160" to="900" dur="2.8s" repeatCount="indefinite"/></rect>
  <g transform="translate(450,7)"><rect x="-4" y="-4" width="8" height="8" fill="{p["g1"]}" transform="rotate(45)"><animateTransform attributeName="transform" type="rotate" values="45;225;45" dur="6s" repeatCount="indefinite"/></rect></g>
</svg>
'''


# ── rotating typed tagline ────────────────────────────────────────────────────
def typing(p):
    n, per = len(TAGLINES), 4.0  # seconds per line
    total = n * per
    parts = []
    for k, t in enumerate(TAGLINES):
        a, b = k / n, (k + 1) / n
        # visible only during its own slot; width grows (type), holds, shrinks (erase)
        kt = f"0;{a:.4f};{a + .35/n:.4f};{b - .2/n:.4f};{b - .02/n:.4f};1"
        parts.append(
            f'<clipPath id="t{k}"><rect x="0" y="0" height="44" width="0"><animate attributeName="width" values="0;0;760;760;0;0" '
            f'keyTimes="{kt}" dur="{total:.0f}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text x="380" y="29" text-anchor="middle" class="tl" clip-path="url(#t{k})">{t}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="44" viewBox="0 0 760 44" role="img" aria-label="{' · '.join(TAGLINES)}">
  <style>.tl{{font:600 21px {MONO};fill:{p["g2"] if p is PAL["light"] else p["g1"]}}}</style>
  {"".join(parts)}
</svg>
'''


# ── scrolling ticker of live sites ────────────────────────────────────────────
def ticker(p):
    items, x = [], 0
    for s in SITES:
        items.append(f'<circle cx="{x + 8}" cy="22" r="4" fill="{p["ok"]}"><animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/></circle>'
                     f'<text x="{x + 20}" y="27" class="tk">{s}</text>')
        x += 20 + len(s) * 8.6 + 34
    width = x
    row = "".join(items)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="44" viewBox="0 0 900 44" role="img" aria-label="Live sites: {', '.join(SITES)}">
  <style>.tk{{font:600 14px {MONO};fill:{p["text"]}}}.lv{{font:800 12px {FONT};fill:#fff;letter-spacing:1.5px}}</style>
  <defs><clipPath id="win"><rect x="96" y="0" width="804" height="44"/></clipPath></defs>
  <rect width="900" height="44" rx="10" fill="{p["card"]}" stroke="{p["line"]}"/>
  <g clip-path="url(#win)"><g>
    <animateTransform attributeName="transform" type="translate" from="96 0" to="{96 - width:.0f} 0" dur="{width / 45:.0f}s" repeatCount="indefinite"/>
    <g>{row}</g><g transform="translate({width:.0f},0)">{row}</g>
  </g></g>
  <rect x="8" y="9" width="80" height="26" rx="6" fill="#DC2626"/>
  <circle cx="22" cy="22" r="4" fill="#fff"><animate attributeName="opacity" values="1;.2;1" dur="1s" repeatCount="indefinite"/></circle>
  <text x="32" y="27" class="lv">LIVE</text>
</svg>
'''


here = os.path.dirname(os.path.abspath(__file__))
for mode, pal in PAL.items():
    sfx = "" if mode == "dark" else "-light"
    for base, fn in (("header", header), ("typing", typing), ("ticker", ticker), ("brand", brand), ("divider", divider)):
        with open(os.path.join(here, f"{base}{sfx}.svg"), "w") as f:
            f.write(fn(pal))
        print("wrote", f"{base}{sfx}.svg")
