"""Draws the arcade charts from the GitHub API. Run daily by GitHub Actions."""
import os
import subprocess
from datetime import date
from art import *

QUERY = """query($u:String!){user(login:$u){
contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}}
repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){nodes{languages(first:20){edges{size node{name}}}}}}}"""
FOES = {  # busier days are bigger, brighter invaders
    1: ("#6C86FF", ["...XX...", "..XXXX..", ".X.XX.X.", ".XXXXXX.", "..X..X..", ".X....X."]),
    2: (AQUA, [".X....X.", "..XXXX..", ".X.XX.X.", "XXXXXXXX", "X.XXXX.X", "..X..X.."]),
    3: (APRICOT, ["X..XX..X", "X.XXXX.X", "XX.XX.XX", "XXXXXXXX", ".XXXXXX.", ".X....X.", "X......X"]),
    4: (PINK, ["..XXXX..", ".XXXXXX.", "XX.XX.XX", "XXXXXXXX", "XXXXXXXX", ".XX..XX.", "XX.XX.XX", "X......X"]),
}
SHIP = ["....X....", "...XXX...", "...XXX...", ".X.XXX.X.", "XXXXXXXXX", "XXX.X.XXX", "XX.....XX"]
grid = lambda rows: [[c == "X" for c in r] for r in rows]


def fetch():
    user = os.environ.get("PROFILE_USER", "Arkur745")
    r = subprocess.run(["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"u={user}"],
                       capture_output=True, text=True, check=True, encoding="utf8")
    return json.loads(r.stdout)["data"]["user"]


def level(n):
    return 0 if not n else 1 if n < 4 else 2 if n < 8 else 3 if n < 14 else 4


def shooter(cal):
    """A ship plays through the year, week by week, scoring each day's contributions."""
    weeks, total = cal["weeks"], cal["totalContributions"]
    days = [d for w in weeks for d in w["contributionDays"]]
    best = max(days, key=lambda d: d["contributionCount"])
    run = streak = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        streak = max(streak, run)
    PX, PY, X0, Y0, SHIPY = 14.8, 18, 30, 92, 292
    cx = lambda i: X0 + i * PX + 6.4
    t, at, score = 1.0, 0, 0
    path, shots, scores = [(0, cx(0))], [], [(0, 0)]
    for i, w in enumerate(weeks):
        hits = [d for d in w["contributionDays"] if d["contributionCount"]]
        if not hits:
            continue
        path.append((t, cx(at)))
        t += min(.08 * (i - at), .5) + .06
        path.append((t, cx(i)))
        at = i
        for d in sorted(hits, key=lambda d: -d["weekday"]):
            shots.append((t, i, d))
            score += d["contributionCount"]
            scores.append((t + .2, score))
            t += .19
    path.append((t, cx(at)))
    T = t + 4
    pc = lambda s: f"{100*s/T:.2f}%"
    foes = bullets = keys = ""
    for i, w in enumerate(weeks):
        for d in w["contributionDays"]:
            if not d["contributionCount"]:
                foes += f'<rect x="{cx(i)-1:.1f}" y="{Y0+d["weekday"]*PY+5}" width="2" height="2" fill="{LINE}"/>'
    for n, (s, i, d) in enumerate(shots):
        y = Y0 + d["weekday"] * PY
        hit = s + .18
        keys += (f"@keyframes e{n}{{0%,{pc(hit)}{{opacity:1;transform:none;fill:var(--c)}}{pc(hit+.02)}{{opacity:1;fill:#fff;transform:scale(1.7)}}{pc(hit+.16)}{{opacity:0;fill:#fff;transform:scale(1.7)}}{pc(hit+.17)},{pc(T-.4)}{{opacity:.22;transform:none;fill:var(--c)}}100%{{opacity:1;transform:none}}}}"
                 f"@keyframes s{n}{{0%,{pc(s)}{{opacity:0;transform:none}}{pc(s+.01)}{{opacity:1;transform:none}}{pc(hit)}{{opacity:1;transform:translateY({y+8-SHIPY}px)}}{pc(hit+.01)},100%{{opacity:0}}}}")
        lv = level(d["contributionCount"])
        foes += (f'<path class="e" style="--c:{FOES[lv][0]};transform-origin:{cx(i):.1f}px {y+6}px;animation-name:e{n}" '
                 f'd="{runs(grid(FOES[lv][1]), 1.6, cx(i)-6.4, y)}"/>')
        bullets += f'<rect class="s" x="{cx(i)-1.5:.1f}" y="{SHIPY-8}" width="3" height="9" style="animation-name:s{n}"/>'
    keys += "@keyframes ship{" + "".join(f"{pc(a)}{{transform:translateX({x:.1f}px)}}" for a, x in path) + f"{pc(T-.5)}{{transform:translateX({cx(at):.1f}px)}}100%{{transform:translateX({cx(0):.1f}px)}}}}"
    # One score label per week is enough to read as counting.
    tally, last = "", None
    marks = [m for k, m in enumerate(scores) if k == len(scores) - 1 or k % 4 == 0]
    for n, (a, v) in enumerate(marks):
        b = marks[n + 1][0] if n + 1 < len(marks) else T
        final = n == len(marks) - 1
        keys += f"@keyframes n{n}{{0%{{opacity:{int(a == 0)}}}{pc(max(a-.01, 0))}{{opacity:{int(a == 0)}}}{pc(a)},{pc(b-.01)}{{opacity:1}}{pc(b)}{'' if final else ',100%'}{{opacity:{int(final)}}}}}"
        tally += pixel(30, 48, f"{v:04d}", 4, ICE, extra=f'class="n" style="opacity:{int(final)};animation-name:n{n}"')
    keys += f"@keyframes over{{0%,{pc(t+.5)}{{opacity:0}}{pc(t+.55)},{pc(T-.4)}{{opacity:1}}{pc(T-.35)},100%{{opacity:0}}}}"
    months, seen = "", None
    for i, w in enumerate(weeks):
        m = date.fromisoformat(w["contributionDays"][0]["date"])
        if m.month != seen:
            if seen is not None and i < 51:
                months += pixel(cx(i) - 6, 230, m.strftime("%b"), 2.2, MIST)
            seen = m.month
    bd = date.fromisoformat(best["date"])
    hud = (pixel(30, 26, "Score", 2.4, PINK) + tally
           + pixel(420, 26, "Longest streak", 2.4, PINK, "middle") + pixel(420, 48, f"{streak} days", 4, ICE, "middle")
           + pixel(810, 26, f"Best day {bd.day} {bd.strftime('%b')}", 2.4, PINK, "end") + pixel(810, 48, best["contributionCount"], 4, ICE, "end"))
    css = (f".e{{fill:var(--c);animation:{T:.2f}s linear infinite}}.s{{fill:#FFE27A;opacity:0;animation:{T:.2f}s linear infinite}}.n{{animation:{T:.2f}s linear infinite}}"
           f".ship{{transform:translateX({cx(at):.1f}px);animation:ship {T:.2f}s linear infinite}}.over{{opacity:0;animation:over {T:.2f}s linear infinite}}{keys}")
    body = (panel(840, 356, NIGHT) + hud + foes + months + bullets
            + f'<path class="ship" fill="{ICE}" d="{runs(grid(SHIP), 3, -13.5, SHIPY)}"/>'
            + f'<rect x="24" y="318" width="792" height="3" fill="{AQUA}"/>' + pixel(420, 329, f"{total} contributions in a year - click to play", 2.6, AQUA, "middle")
            + f'<g class="over">{pixel(420, 146, "Year cleared!", 6, "#FFE27A", "middle")}</g>')
    save("assets/shooter.svg", svg(840, 356, f"An arcade ship shoots through {total} contributions from the past year. Longest streak {streak} days.", body, css))
    save("docs/data.json", json.dumps({"total": total, "weeks": [[[d["date"], d["weekday"], d["contributionCount"]] for d in w["contributionDays"] if d["contributionCount"]] for w in weeks]}, separators=(",", ":")))


def languages(repos):
    sizes = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            if e["node"]["name"] != "Jupyter Notebook":  # notebook output swamps real code
                sizes[e["node"]["name"]] = sizes.get(e["node"]["name"], 0) + e["size"]
    ranked = sorted(sizes.items(), key=lambda kv: -kv[1])[:4]
    total = sum(sizes.values()) or 1
    body = panel(410, 270) + pixel(28, 28, "Languages", 2.6, AQUA)
    for i, (name, v) in enumerate(ranked):
        y, pct = 76 + i * 44, 100 * v / total
        on = max(round(pct / 5), 1)
        body += text(28, y + 2, name, 17, ICE, 600) + text(382, y + 2, f"{pct:.0f}%" if pct >= 1 else "&lt;1%", 17, ICE, 700, 'text-anchor="end"')
        body += "".join(f'<rect x="{28+k*17.8:.1f}" y="{y+9}" width="15" height="14" fill="{AQUA if k < on else "#222D5C"}" '
                        + (f'class="p" style="animation-delay:{i*.2+k*.05:.2f}s"' if k < on else "") + "/>" for k in range(20))
    body += text(28, 252, "Share of code in public repos, notebooks left out", 13.5, MIST)
    css = f".p{{animation:on .1s steps(1) both}}@keyframes on{{from{{fill:#222D5C}}}}"
    save("assets/languages.svg", svg(410, 270, "Languages: " + ", ".join(f"{n} {v/total:.0%}" for n, v in ranked), body, css))


def rhythm(cal):
    totals = [0] * 7
    for w in cal["weeks"]:
        for d in w["contributionDays"]:
            totals[d["weekday"]] += d["contributionCount"]
    top = max(max(totals), 1)
    body = panel(410, 270) + pixel(28, 28, "Contributions by day", 2.6, APRICOT)
    for i, d in enumerate([1, 2, 3, 4, 5, 6, 0]):
        name, x, hot = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"][d], 28 + i * 51.5, totals[d] == top
        on = max(round(10 * totals[d] / top), 1) if totals[d] else 0
        body += "".join(f'<rect x="{x:.1f}" y="{210-k*13}" width="44" height="10" fill="{(PINK if hot else APRICOT)}" class="p" style="animation-delay:{i*.08+k*.06:.2f}s"/>' for k in range(on))
        body += text(f"{x+22:.1f}", 213 - on * 13, totals[d], 15, ICE, 700, 'text-anchor="middle"') + text(f"{x+22:.1f}", 246, name, 16, ICE if hot else MIST, 700 if hot else 400, 'text-anchor="middle"')
    css = ".p{animation:on .1s steps(1) both}@keyframes on{from{opacity:0}}"
    save("assets/rhythm.svg", svg(410, 270, "Contributions by weekday: " + ", ".join(f"{n} {totals[k]}" for k, n in enumerate(["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"])), body, css))


if __name__ == "__main__":
    user = fetch()
    cal = user["contributionsCollection"]["contributionCalendar"]
    shooter(cal)
    languages(user["repositories"]["nodes"])
    rhythm(cal)
