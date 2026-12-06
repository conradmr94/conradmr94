"""Draw the last year of GitHub contributions as a woodland: one tree per day.

Bare ground for quiet days; saplings grow into tall pines on busier days, and the
busiest days carry a firefly. No counts are printed.

Usage:
  GITHUB_TOKEN=... python3 scripts/forest.py out.svg            # fetch live
  python3 scripts/forest.py out.svg --input calendar.json        # from a saved GraphQL response
"""
import datetime as dt
import json
import math
import os
import random
import sys
import urllib.request

USER = "conradmr94"
QUERY = """query($login:String!){user(login:$login){contributionsCollection{
  contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""

BG_DEEP = "#111d18"
BG = "#1b2a24"
PANEL = "#243530"
LINE = "#33443c"
FG = "#efece3"
FG_SOFT = "#cdd6d1"
FG_MUTE = "#98a9a0"
COPPER = "#c68f47"
AMBER = "#e2b66d"
# ground, sapling ... old growth
GREENS = ["#2b3d34", "#3f6150", "#4f7d5f", "#64996f", "#7fb47e"]

SERIF = "'Cormorant Garamond', 'Iowan Old Style', Georgia, 'Times New Roman', serif"
MONO = "'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace"


def fetch():
    token = os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def weeks_from(resp):
    cal = resp["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]]


def level(count, cuts):
    if count == 0:
        return 0
    for i, c in enumerate(cuts):
        if count <= c:
            return i + 1
    return 4


def cuts_for(counts):
    """Log-scaled thresholds so one huge day doesn't flatten the rest of the year."""
    nz = sorted(c for c in counts if c > 0)
    if not nz:
        return [1, 2, 3]
    logs = [math.log1p(c) for c in nz]
    lo, hi = logs[0], logs[-1]
    if hi - lo < 1e-9:
        return [nz[0]] * 3
    return [math.expm1(lo + (hi - lo) * f) for f in (0.25, 0.5, 0.75)]


def tree(x, base, lvl, rnd):
    if lvl == 0:
        w = 3 + rnd.random() * 2
        return f'<ellipse cx="{x:.1f}" cy="{base:.1f}" rx="{w:.1f}" ry="1.4" fill="{GREENS[0]}"/>'
    h = [0, 10, 16, 22, 28][lvl] + rnd.uniform(-1.2, 1.2)
    w = h * 0.62
    col = GREENS[lvl]
    tiers = 2 if lvl == 1 else 3
    parts = []
    for i in range(tiers):
        top = base - h + i * h * 0.26
        bot = top + h * 0.5
        half = w * (0.5 + 0.5 * (i + 1) / tiers) / 2
        parts.append(f"M{x:.1f},{top:.1f}L{x + half:.1f},{bot:.1f}L{x - half:.1f},{bot:.1f}Z")
    trunk = f'<rect x="{x - 0.8:.1f}" y="{base - h * 0.16:.1f}" width="1.6" height="{h * 0.16:.1f}" fill="#5b4630"/>'
    out = f'{trunk}<path d="{"".join(parts)}" fill="{col}"/>'
    if lvl == 4:
        d = rnd.uniform(3, 7)
        out += (
            f'<circle class="ff" cx="{x + rnd.uniform(-7, 7):.1f}" cy="{base - h - rnd.uniform(2, 8):.1f}" r="1.8" '
            f'style="animation-duration:{d:.1f}s;animation-delay:-{rnd.uniform(0, d):.1f}s"/>'
        )
    return out


def render(weeks):
    counts = [c for w in weeks for _, c in w]
    cuts = cuts_for(counts)
    rnd = random.Random(7)

    col_w, row_h = 17, 15
    left, top = 56, 104
    W = left + col_w * len(weeks) + 30
    H = top + row_h * 7 + 62

    # rows drawn back (Sunday) to front (Saturday) so lower trees overlap the ones behind
    trees = []
    for row in range(7):
        for wi, week in enumerate(weeks):
            if row >= len(week):
                continue
            date, c = week[row]
            x = left + wi * col_w + col_w / 2 + (row % 2) * 2.5
            base = top + row * row_h + 8
            trees.append(tree(x, base, level(c, cuts), rnd))

    # month labels at the first week that starts a new month
    months = []
    last = None
    for wi, week in enumerate(weeks):
        m = dt.date.fromisoformat(week[0][0]).strftime("%b")
        if m != last and wi < len(weeks) - 2 and (wi > 0 or dt.date.fromisoformat(week[0][0]).day <= 7):
            months.append(f'<text class="mo" x="{left + wi * col_w}" y="{top - 26}">{m}</text>')
        last = m

    # today: a lantern on the last day
    lw, ld = len(weeks) - 1, len(weeks[-1]) - 1
    lx = left + lw * col_w + col_w / 2 + (ld % 2) * 2.5
    ly = top + ld * row_h - 14

    first = dt.date.fromisoformat(weeks[0][0][0])
    final = dt.date.fromisoformat(weeks[-1][-1][0])
    span = f"{first:%b %Y} – {final:%b %Y}"

    star_rnd = random.Random(3)
    stars = "".join(
        f'<circle class="st" cx="{star_rnd.uniform(0, W):.0f}" cy="{star_rnd.uniform(0, 60):.0f}" r="{star_rnd.choice([0.6, 0.9, 1.2])}" '
        f'style="animation-delay:-{star_rnd.uniform(0, 6):.1f}s"/>'
        for _ in range(45)
    )

    legend_x = W - 250
    legend = "".join(tree(legend_x + 60 + i * 24, H - 22, i, random.Random(i)) for i in range(5))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A year of GitHub contributions drawn as a forest, one tree per day: taller trees on busier days. {span}.">
  <title>A year in the woods — GitHub contributions, {span}</title>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG_DEEP}"/><stop offset="1" stop-color="{BG}"/></linearGradient>
    <filter id="glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="f"><rect width="{W}" height="{H}" rx="14"/></clipPath>
  </defs>
  <style>
  .ff {{ fill: {AMBER}; filter: url(#glow); animation: blink ease-in-out infinite; }}
  @keyframes blink {{ 0%,100% {{ opacity: .15; }} 50% {{ opacity: 1; }} }}
  .st {{ fill: {FG}; animation: tw 5s ease-in-out infinite; }}
  @keyframes tw {{ 0%,100% {{ opacity: .2; }} 50% {{ opacity: .8; }} }}
  .lantern {{ animation: pulse 2.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  @keyframes pulse {{ 0%,100% {{ transform: scale(1); opacity: 1; }} 50% {{ transform: scale(1.5); opacity: .55; }} }}
  .h {{ font: 600 22px {SERIF}; fill: {FG}; }}
  .sub {{ font: 400 12px {MONO}; letter-spacing: .1em; fill: {AMBER}; }}
  .mo {{ font: 400 11px {MONO}; fill: {FG_MUTE}; }}
  .lg {{ font: 400 11px {MONO}; fill: {FG_MUTE}; }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
  </style>
  <g clip-path="url(#f)">
    <rect width="{W}" height="{H}" fill="url(#sky)"/>
    {stars}
    <text class="sub" x="{left}" y="30">A YEAR IN THE WOODS · {span.upper()}</text>
    <text class="h" x="{left}" y="54">Every day on GitHub, grown into a forest</text>
    {"".join(months)}
    <rect x="0" y="{top + row_h * 7 + 2}" width="{W}" height="{H}" fill="{PANEL}" opacity=".5"/>
    {"".join(trees)}
    <circle class="lantern" cx="{lx:.1f}" cy="{ly:.1f}" r="3.2" fill="{COPPER}" filter="url(#glow)"/>
    <text class="lg" x="{legend_x}" y="{H - 19}">quiet</text>
    {legend}
    <text class="lg" x="{legend_x + 60 + 4 * 24 + 14}" y="{H - 19}">busy</text>
    <text class="lg" x="{left}" y="{H - 19}">updated {final:%-d %b %Y}</text>
  </g>
</svg>
"""


def main():
    out = sys.argv[1]
    if "--input" in sys.argv:
        resp = json.load(open(sys.argv[sys.argv.index("--input") + 1]))
    else:
        resp = fetch()
    weeks = weeks_from(resp)
    with open(out, "w") as f:
        f.write(render(weeks))
    print(out, sum(len(w) for w in weeks), "days")


if __name__ == "__main__":
    main()
