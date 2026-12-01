#!/usr/bin/env python3
"""
Draws assets/contributions.svg from your REAL GitHub contribution calendar
(same data and colours as the graph on your profile page).

Runs daily in GitHub Actions (.github/workflows/contributions.yml).
Needs a token in GITHUB_TOKEN. With a personal token (secret PROFILE_TOKEN,
scope read:user) your private-repo contributions are counted too, exactly
like your profile graph when "Private contributions" is switched on.

Local preview with made-up data (never committed):  python3 scripts/contributions.py --demo /tmp/demo.svg
"""
import json, os, sys, random, datetime as dt, urllib.request
from html import escape
from pathlib import Path

USER = os.environ.get("USERNAME", "Chanaka089")
OUT = Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"

BG, LINE, TEXT, MUTED, DIM, GREEN, LIME = "#050607", "#1B241D", "#F2F5EF", "#8C978E", "#5A665D", "#95BF47", "#D4F28B"
# GitHub's own dark-mode contribution colours
LEVEL = {"NONE": "#161B22", "FIRST_QUARTILE": "#0E4429", "SECOND_QUARTILE": "#006D32",
         "THIRD_QUARTILE": "#26A641", "FOURTH_QUARTILE": "#39D353"}
SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,Menlo,monospace"

QUERY = """query($login:String!){ user(login:$login){
  contributionsCollection{ contributionYears
    contributionCalendar{ totalContributions
      weeks{ contributionDays{ date contributionCount contributionLevel } } } } } }"""
YEAR_Q = """query($login:String!,$from:DateTime!,$to:DateTime!){ user(login:$login){
  contributionsCollection(from:$from,to:$to){ contributionCalendar{ totalContributions } } } }"""


def gql(query, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]["contributionsCollection"]


def fetch():
    c = gql(QUERY, login=USER)
    cal = c["contributionCalendar"]
    years = {}
    for y in sorted(c["contributionYears"]):
        yc = gql(YEAR_Q, login=USER, **{"from": f"{y}-01-01T00:00:00Z", "to": f"{y}-12-31T23:59:59Z"})
        years[y] = yc["contributionCalendar"]["totalContributions"]
    return cal["totalContributions"], cal["weeks"], years


def demo():
    today = dt.date.today()
    start = today - dt.timedelta(days=today.weekday() + 1 + 52 * 7)
    weeks, d, total = [], start, 0
    while d <= today:
        wk = []
        for _ in range(7):
            if d > today:
                break
            n = random.choice([0, 0, 1, 2, 3, 5, 8])
            lvl = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"][min(4, (n + 1) // 2)]
            wk.append({"date": d.isoformat(), "contributionCount": n, "contributionLevel": lvl})
            total += n
            d += dt.timedelta(days=1)
        weeks.append({"contributionDays": wk})
    return total, weeks, {today.year - 1: 312, today.year: total}


def streaks(days):
    longest = cur = 0
    for x in days:
        cur = cur + 1 if x["contributionCount"] > 0 else 0
        longest = max(longest, cur)
    current = 0
    for i, x in enumerate(reversed(days)):
        if x["contributionCount"] > 0:
            current += 1
        elif i == 0:
            continue  # today not done yet doesn't break the streak
        else:
            break
    return current, longest


def render(total, weeks, years):
    days = [d for w in weeks for d in w["contributionDays"]]
    current, longest = streaks(days)
    active = sum(1 for d in days if d["contributionCount"] > 0)
    best = max(days, key=lambda d: d["contributionCount"])
    best_txt = f'{best["contributionCount"]} on {dt.date.fromisoformat(best["date"]).strftime("%b %d")}' if best["contributionCount"] else "—"

    cell, gap, x0, y0 = 15, 4, 74, 138
    W = 1200
    gridw = len(weeks) * (cell + gap)
    x0 = (W - gridw) / 2 + 18
    H = 442
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" role="img" aria-label="{total} contributions in the last year">',
         f'<title>{total} contributions in the last year</title>',
         f'<style>text{{font-family:{SANS}}}.mono{{font-family:{MONO}}}'
         '.today{transform-box:fill-box;transform-origin:center;animation:p 2s ease-out infinite}'
         '@keyframes p{0%{transform:scale(1);opacity:.8}100%{transform:scale(2.4);opacity:0}}'
         '@media (prefers-reduced-motion: reduce){*{animation:none!important}}</style>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="24" fill="{BG}" stroke="{LINE}"/>',
         f'<text x="{x0-30}" y="56" font-size="12.5" font-weight="700" letter-spacing="3" fill="{GREEN}">GITHUB ACTIVITY</text>',
         f'<text x="{x0-30}" y="90" font-size="26" font-weight="800" letter-spacing="-.5" fill="{TEXT}">{total:,} contributions in the last year</text>']
    # legend
    lx = x0 + gridw - 5 * (cell + gap) - 40
    o.append(f'<text x="{lx-10}" y="88" font-size="12.5" fill="{DIM}" text-anchor="end">Less</text>')
    for i, c in enumerate(LEVEL.values()):
        o.append(f'<rect x="{lx + i*(cell+gap)}" y="76" width="{cell}" height="{cell}" rx="3.5" fill="{c}"/>')
    o.append(f'<text x="{lx + 5*(cell+gap) + 6}" y="88" font-size="12.5" fill="{DIM}">More</text>')
    # month labels
    last_m = None
    for wi, w in enumerate(weeks):
        d0 = dt.date.fromisoformat(w["contributionDays"][0]["date"])
        if d0.month != last_m and wi < len(weeks) - 2:
            if last_m is not None or d0.day <= 7:
                o.append(f'<text x="{x0 + wi*(cell+gap)}" y="{y0-12}" font-size="12" fill="{MUTED}">{d0.strftime("%b")}</text>')
            last_m = d0.month
    for i, lab in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        o.append(f'<text x="{x0-12}" y="{y0 + i*(cell+gap) + 12}" font-size="12" fill="{MUTED}" text-anchor="end">{lab}</text>')
    # cells
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            wd = (dt.date.fromisoformat(d["date"]).weekday() + 1) % 7  # Sunday = 0, like GitHub
            x, y = x0 + wi*(cell+gap), y0 + wd*(cell+gap)
            n = d["contributionCount"]
            tip = f'{n} contribution{"s" if n != 1 else ""} on {d["date"]}'
            o.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3.5" fill="{LEVEL[d["contributionLevel"]]}"><title>{tip}</title></rect>')
    last = days[-1]
    wd = (dt.date.fromisoformat(last["date"]).weekday() + 1) % 7
    tx, ty = x0 + (len(weeks)-1)*(cell+gap), y0 + wd*(cell+gap)
    o.append(f'<rect class="today" x="{tx}" y="{ty}" width="{cell}" height="{cell}" rx="3.5" stroke="{LIME}" stroke-width="1.5" fill="none"/>')
    # stat tiles
    stats = [("CURRENT STREAK", f"{current} day{'s' if current != 1 else ''}"),
             ("LONGEST STREAK", f"{longest} day{'s' if longest != 1 else ''}"),
             ("ALL-TIME", f"{sum(years.values()):,} contributions"),
             ("BEST DAY", best_txt)]
    tw = (gridw + 30 - 3 * 14) / 4
    sy = y0 + 7*(cell+gap) + 30
    for i, (lab, val) in enumerate(stats):
        sx = x0 - 30 + i*(tw + 14)
        o.append(f'<rect x="{sx}" y="{sy}" width="{tw}" height="74" rx="14" fill="#FFFFFF" fill-opacity=".03" stroke="#FFFFFF" stroke-opacity=".08"/>'
                 f'<text x="{sx+20}" y="{sy+28}" font-size="11" font-weight="700" letter-spacing="1.8" fill="{DIM}">{lab}</text>'
                 f'<text x="{sx+20}" y="{sy+56}" font-size="21" font-weight="800" fill="{TEXT}">{escape(val)}</text>')
    # per-year totals (real, from GitHub)
    if years:
        txt = "   ·   ".join(f"{y}: {n:,}" for y, n in sorted(years.items(), reverse=True))
        o.append(f'<text class="mono" x="{x0-30}" y="{H-26}" font-size="12.5" fill="{DIM}">YEARLY  {escape(txt)}</text>')
    o.append(f'<text class="mono" x="{x0+gridw}" y="{H-26}" font-size="12" fill="{DIM}" text-anchor="end">updated {dt.date.today().isoformat()} · live from GitHub</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--demo":
        Path(sys.argv[2]).write_text(render(*demo()))
    else:
        OUT.write_text(render(*fetch()))
        print("wrote", OUT)
