"""Generate the woodland SVGs for the profile README.

Palette and seal motif come from conradmr94.github.io (src/App.css, public/mrc-seal-*.svg).
Run: python3 scripts/make_art.py  -> writes assets/*.svg
"""
import math
import os
import random

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

BG_DEEP = "#111d18"
BG = "#1b2a24"
PANEL = "#243530"
RAISED = "#293d35"
LINE = "#33443c"
LINE_STRONG = "#4d5f56"
FG = "#efece3"
FG_SOFT = "#cdd6d1"
FG_MUTE = "#98a9a0"
COPPER = "#c68f47"
AMBER = "#e2b66d"

SERIF = "'Cormorant Garamond', 'Iowan Old Style', Georgia, 'Times New Roman', serif"
MONO = "'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace"

REDUCED = """
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"""


def pine(x, base, h, w=None):
    """A stacked-tier pine silhouette as one path."""
    w = w or h * 0.42
    tiers = 4
    d = []
    for i in range(tiers):
        top = base - h + i * h * 0.2
        bottom = top + h * 0.38
        half = w * (0.45 + 0.55 * (i + 1) / tiers) / 2
        d.append(f"M{x:.1f},{top:.1f} L{x + half:.1f},{bottom:.1f} L{x - half:.1f},{bottom:.1f}Z")
    trunk = h * 0.06
    d.append(f"M{x - trunk / 2:.1f},{base - h * 0.12:.1f} h{trunk:.1f} v{h * 0.12:.1f} h{-trunk:.1f}Z")
    return " ".join(d)


def ridge(width, base, amp, seed, step=40):
    rnd = random.Random(seed)
    pts = []
    y = base
    for x in range(-step, width + 2 * step, step):
        y = base - amp * (0.5 + 0.5 * math.sin(x / (width / 3.1) + seed)) - rnd.uniform(0, amp * 0.35)
        pts.append((x, y))
    d = f"M{pts[0][0]},{pts[0][1]:.1f} " + " ".join(f"L{x},{y:.1f}" for x, y in pts[1:])
    return pts, d


def treeline(width, base, seed, hmin, hmax, gap):
    rnd = random.Random(seed)
    x = -10
    paths = []
    while x < width + 20:
        h = rnd.uniform(hmin, hmax)
        paths.append(pine(x, base + rnd.uniform(0, 6), h))
        x += rnd.uniform(gap * 0.6, gap * 1.3)
    return " ".join(paths)


def fireflies(n, box, seed, cls="ff"):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    out = []
    for i in range(n):
        x = rnd.uniform(x0, x1)
        y = rnd.uniform(y0, y1)
        r = rnd.uniform(1.4, 2.6)
        dur = rnd.uniform(4, 9)
        delay = rnd.uniform(0, 6)
        drift = rnd.choice(["d1", "d2", "d3"])
        out.append(
            f'<circle class="{cls} {drift}" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" '
            f'style="animation-duration:{dur:.1f}s,{dur * 2.2:.1f}s;animation-delay:-{delay:.1f}s,-{delay:.1f}s"/>'
        )
    return "\n    ".join(out)


def stars(n, box, seed):
    rnd = random.Random(seed)
    x0, y0, x1, y1 = box
    out = []
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r = rnd.choice([0.6, 0.8, 1.0, 1.3])
        d = rnd.uniform(3, 7)
        out.append(
            f'<circle class="star" cx="{x:.0f}" cy="{y:.0f}" r="{r}" '
            f'style="animation-duration:{d:.1f}s;animation-delay:-{rnd.uniform(0, 7):.1f}s"/>'
        )
    return "\n    ".join(out)


FIREFLY_CSS = f"""
  .ff {{ fill: {AMBER}; filter: url(#glow); animation-name: blink, drift1; animation-iteration-count: infinite; animation-timing-function: ease-in-out; }}
  .d2 {{ animation-name: blink, drift2; }}
  .d3 {{ animation-name: blink, drift3; }}
  @keyframes blink {{ 0%,100% {{ opacity: 0; }} 40%,60% {{ opacity: .95; }} }}
  @keyframes drift1 {{ 0%,100% {{ transform: translate(0,0); }} 50% {{ transform: translate(14px,-10px); }} }}
  @keyframes drift2 {{ 0%,100% {{ transform: translate(0,0); }} 50% {{ transform: translate(-12px,-14px); }} }}
  @keyframes drift3 {{ 0%,100% {{ transform: translate(0,0); }} 50% {{ transform: translate(8px,12px); }} }}"""

GLOW = """<filter id="glow" x="-200%" y="-200%" width="500%" height="500%">
      <feGaussianBlur stdDeviation="2.2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""


def banner():
    W, H = 1200, 340
    _, far = ridge(W, 215, 70, 2)
    seal_pts = "560,262 640,168 690,200 770,128 850,196 905,160 960,200 1050,262"
    _, mid = ridge(W, 262, 46, 5, 30)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Matt Conrad, software engineer. A night forest with fireflies.">
  <title>Matt Conrad — software engineer</title>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BG_DEEP}"/>
      <stop offset=".7" stop-color="{BG}"/>
      <stop offset="1" stop-color="#2a3b33"/>
    </linearGradient>
    <linearGradient id="mist" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{FG_SOFT}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{FG_SOFT}" stop-opacity=".09"/>
      <stop offset="1" stop-color="{FG_SOFT}" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="moonglow">
      <stop offset="0" stop-color="{FG}" stop-opacity=".25"/>
      <stop offset="1" stop-color="{FG}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="14"/></clipPath>
    {GLOW}
  </defs>
  <style>{FIREFLY_CSS}
  .star {{ fill: {FG}; animation: twinkle ease-in-out infinite; }}
  @keyframes twinkle {{ 0%,100% {{ opacity: .25; }} 50% {{ opacity: .9; }} }}
  .mist {{ animation: mist 28s ease-in-out infinite alternate; }}
  .mist2 {{ animation-duration: 40s; animation-direction: alternate-reverse; }}
  @keyframes mist {{ from {{ transform: translateX(-140px); }} to {{ transform: translateX(140px); }} }}
  .trail {{ stroke-dasharray: 6 8; animation: walk 3s linear infinite; }}
  @keyframes walk {{ to {{ stroke-dashoffset: -28; }} }}
  .name {{ font: 600 64px {SERIF}; letter-spacing: .02em; fill: {FG}; }}
  .role {{ font: 500 15px {MONO}; letter-spacing: .14em; fill: {AMBER}; }}
  .tag {{ font: italic 400 21px {SERIF}; fill: {FG_SOFT}; }}{REDUCED}
  </style>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="url(#sky)"/>
    {stars(70, (0, 0, W, 170), 11)}
    <circle cx="1080" cy="70" r="70" fill="url(#moonglow)"/>
    <circle cx="1080" cy="70" r="22" fill="{FG}" opacity=".92"/>
    <circle cx="1089" cy="64" r="20" fill="{BG_DEEP}" opacity=".9"/>
    <path d="{far} L{W + 40},{H} L-40,{H}Z" fill="{RAISED}" opacity=".75"/>
    <polyline points="{seal_pts}" fill="none" stroke="{COPPER}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" opacity=".85"/>
    <g fill="{COPPER}"><circle cx="638" cy="170" r="3.4"/><circle cx="768" cy="130" r="3.4"/><circle cx="903" cy="162" r="3.4"/></g>
    <rect class="mist" x="0" y="196" width="{W}" height="40" fill="url(#mist)"/>
    <path d="{mid} L{W + 40},{H} L-40,{H}Z" fill="{PANEL}"/>
    <path d="{treeline(W, 282, 7, 38, 70, 26)}" fill="#1f302a"/>
    <rect class="mist mist2" x="0" y="262" width="{W}" height="34" fill="url(#mist)"/>
    <path class="trail" d="M560,{H} C620,318 720,312 760,300 S880,284 940,290" fill="none" stroke="{COPPER}" stroke-width="2" opacity=".55"/>
    <path d="{treeline(W, 340, 21, 70, 130, 58)}" fill="{BG_DEEP}"/>
    <path d="{pine(28, 345, 250)} {pine(92, 345, 190)} {pine(1170, 345, 260)} {pine(1118, 345, 170)}" fill="#0c1511"/>
    {fireflies(26, (40, 150, 1160, 320), 3)}
    <text class="role" x="72" y="96">SOFTWARE DEVELOPMENT ENGINEER II · AWS</text>
    <text class="name" x="68" y="160">Matt Conrad</text>
    <text class="tag" x="72" y="196">Secure cloud infrastructure, developer tooling, and shipped apps.</text>
  </g>
</svg>
"""


def divider(label=None):
    W, H = 900, 44
    c = W / 2
    left = f'<path d="M40,{H / 2} H{c - 70}" stroke="{LINE_STRONG}" stroke-width="1.2"/>'
    right = f'<path d="M{c + 70},{H / 2} H{W - 40}" stroke="{LINE_STRONG}" stroke-width="1.2"/>'
    peaks = f'<polyline points="{c - 54},{H / 2 + 8} {c - 30},{H / 2 - 8} {c - 16},{H / 2} {c},{H / 2 - 16} {c + 18},{H / 2 + 2} {c + 32},{H / 2 - 6} {c + 54},{H / 2 + 8}" fill="none" stroke="{COPPER}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'
    pines = f'<path d="{pine(c - 82, H / 2 + 6, 18)} {pine(c + 82, H / 2 + 6, 18)} {pine(52, H / 2 + 5, 14)} {pine(W - 52, H / 2 + 5, 14)}" fill="{LINE_STRONG}"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="divider">
  <defs>{GLOW}</defs>
  <style>{FIREFLY_CSS}{REDUCED}</style>
  {left}{right}{pines}{peaks}
  <circle class="ff" cx="{c}" cy="{H / 2 - 16}" r="2.4" style="animation-duration:5s,11s"/>
</svg>
"""


def trail():
    W, H = 1000, 300
    # (x, y, label_above, year, org, role)
    stops = [
        (120, 215, True, "2012", "U.S. Marine Corps", "Counterintelligence"),
        (310, 140, False, "2021", "University of Michigan", "ML research"),
        (500, 205, True, "2023", "Northrop Grumman", "Systems architecture"),
        (690, 125, False, "2025", "Concord Systems", "Trading infrastructure"),
        (880, 80, False, "Now", "Amazon Web Services", "SDE II"),
    ]
    d = f"M{stops[0][0]},{stops[0][1]}"
    for (x0, y0, *_), (x1, y1, *_) in zip(stops, stops[1:]):
        mx = (x0 + x1) / 2
        d += f" C{mx},{y0} {mx},{y1} {x1},{y1}"
    marks = []
    for i, (x, y, above, yr, org, role) in enumerate(stops):
        last = i == len(stops) - 1
        ty = y - 62 if above else y + 34
        marks.append(f"""<g>
      <circle cx="{x}" cy="{y}" r="{11 if last else 8}" fill="{BG_DEEP}" stroke="{COPPER}" stroke-width="2.4"/>
      <circle cx="{x}" cy="{y}" r="{4.5 if last else 3}" fill="{AMBER if last else COPPER}"{' class="beacon"' if last else ''}/>
      <text x="{x}" y="{ty}" text-anchor="middle" class="yr">{yr}</text>
      <text x="{x}" y="{ty + 20}" text-anchor="middle" class="org">{org}</text>
      <text x="{x}" y="{ty + 37}" text-anchor="middle" class="role">{role}</text>
    </g>""")
    flag_x, flag_y = stops[-1][0], stops[-1][1]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Career trail: U.S. Marine Corps 2012, University of Michigan 2021, Northrop Grumman 2023, Concord Systems 2025, Amazon Web Services now.">
  <defs>{GLOW}<clipPath id="f"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs>
  <style>{FIREFLY_CSS}
  .path {{ stroke-dasharray: 2 9; stroke-linecap: round; animation: walk 2.4s linear infinite; }}
  @keyframes walk {{ to {{ stroke-dashoffset: -22; }} }}
  .beacon {{ animation: pulse 2.2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes pulse {{ 0%,100% {{ transform: scale(1); opacity: 1; }} 50% {{ transform: scale(1.6); opacity: .6; }} }}
  .yr {{ font: 600 13px {MONO}; letter-spacing: .12em; fill: {AMBER}; }}
  .org {{ font: 600 17px {SERIF}; fill: {FG}; }}
  .role {{ font: 400 12px {MONO}; fill: {FG_MUTE}; }}{REDUCED}
  </style>
  <g clip-path="url(#f)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <path d="{ridge(W, 250, 60, 9)[1]} L{W + 40},{H} L-40,{H}Z" fill="{PANEL}" opacity=".7"/>
    <path d="{treeline(W, 302, 4, 26, 52, 22)}" fill="{BG_DEEP}"/>
    <path d="{d}" fill="none" stroke="{LINE_STRONG}" stroke-width="6" stroke-linecap="round" opacity=".5"/>
    <path class="path" d="{d}" fill="none" stroke="{FG_SOFT}" stroke-width="3"/>
    {''.join(marks)}
    <path d="M{flag_x},{flag_y - 11} v-30 l20,7 l-20,7" fill="{COPPER}" stroke="{COPPER}" stroke-width="1.5" stroke-linejoin="round"/>
    {fireflies(10, (20, 20, W - 20, H - 30), 17)}
  </g>
</svg>
"""


def footer():
    W, H = 1200, 170
    cx, base = 600, 150
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A campfire in the woods. Thanks for visiting.">
  <defs>{GLOW}
    <radialGradient id="fireglow"><stop offset="0" stop-color="{AMBER}" stop-opacity=".45"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
    <clipPath id="f"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  </defs>
  <style>{FIREFLY_CSS}
  .flame {{ transform-box: fill-box; transform-origin: 50% 100%; animation: flick 1.1s ease-in-out infinite alternate; }}
  .f2 {{ animation-duration: .8s; animation-delay: -.3s; }}
  .f3 {{ animation-duration: 1.4s; animation-delay: -.6s; }}
  @keyframes flick {{ from {{ transform: scale(1,1) skewX(0); }} to {{ transform: scale(.88,1.12) skewX(4deg); }} }}
  .halo {{ animation: halo 2.6s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }}
  @keyframes halo {{ from {{ opacity: .7; transform: scale(.95); }} to {{ opacity: 1; transform: scale(1.06); }} }}
  .spark {{ fill: {AMBER}; animation: rise 3s ease-out infinite; }}
  @keyframes rise {{ from {{ transform: translate(0,0); opacity: 1; }} to {{ transform: translate(10px,-70px); opacity: 0; }} }}
  .msg {{ font: italic 400 20px {SERIF}; fill: {FG_SOFT}; }}{REDUCED}
  </style>
  <g clip-path="url(#f)">
    <rect width="{W}" height="{H}" fill="{BG_DEEP}"/>
    {stars(30, (0, 0, W, 70), 41)}
    <path d="{treeline(W, 175, 12, 60, 120, 44)}" fill="#0c1511"/>
    <ellipse class="halo" cx="{cx}" cy="{base - 18}" rx="120" ry="70" fill="url(#fireglow)"/>
    <path d="M{cx - 34},{base + 4} L{cx + 30},{base - 10} M{cx - 30},{base - 10} L{cx + 34},{base + 4}" stroke="#5b4630" stroke-width="9" stroke-linecap="round"/>
    <path class="flame" d="M{cx},{base - 62} C{cx + 22},{base - 36} {cx + 24},{base - 14} {cx},{base - 4} C{cx - 24},{base - 14} {cx - 22},{base - 36} {cx},{base - 62}Z" fill="{COPPER}"/>
    <path class="flame f2" d="M{cx + 2},{base - 44} C{cx + 15},{base - 28} {cx + 14},{base - 12} {cx + 1},{base - 6} C{cx - 13},{base - 12} {cx - 12},{base - 28} {cx + 2},{base - 44}Z" fill="{AMBER}"/>
    <path class="flame f3" d="M{cx},{base - 26} C{cx + 7},{base - 18} {cx + 7},{base - 10} {cx},{base - 7} C{cx - 7},{base - 10} {cx - 7},{base - 18} {cx},{base - 26}Z" fill="{FG}"/>
    <circle class="spark" cx="{cx - 4}" cy="{base - 50}" r="1.6" style="animation-delay:-.4s"/>
    <circle class="spark" cx="{cx + 6}" cy="{base - 46}" r="1.3" style="animation-delay:-1.6s"/>
    <circle class="spark" cx="{cx}" cy="{base - 54}" r="1.1" style="animation-delay:-2.5s"/>
    {fireflies(14, (60, 60, W - 60, 150), 29)}
    <text class="msg" x="{cx}" y="38" text-anchor="middle">Thanks for stopping by the trailhead.</text>
  </g>
</svg>
"""


for name, svg in {
    "banner.svg": banner(),
    "divider.svg": divider(),
    "trail.svg": trail(),
    "footer.svg": footer(),
}.items():
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)
    print(name, len(svg))
