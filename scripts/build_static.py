"""Draws the banner, skill list and tech tiles. Run by hand after changing the design."""
import random
import avatar
from art import *

FOCUS = ["AI agents", "Interpretability", "Computer vision", "Speech and audio", "Quant research"]
# (skill, what it covers, what the character holds, colour)
MOVES = [
    ("AI agents", "Tool use, memory and multi-agent systems", avatar.bots, AQUA),
    ("LLM interpretability", "Finding the neurons behind an answer", avatar.saw, "#FF8A3D"),
    ("Computer vision", "OCR and image classification", avatar.scan, PINK),
    ("Speech and audio", "Voice companions and music analysis", avatar.phones, "#8FA5FF"),
    ("Quant research", "Backtesting trading ideas on market data", avatar.katana, "#7BE07B"),
    ("Full-stack apps", "APIs, job queues and web front ends", avatar.rocket, "#FFE27A"),
]
STACK = {
    "AI and machine learning": [
        ("python", "Python", "#FFD43B", "OpenPersona"), ("pytorch", "PyTorch", "#FF6A4D", "tankri_ocr_proj"),
        ("scikitlearn", "scikit-learn", "#F7931E", "vibeai-ms1"), ("huggingface", "Hugging Face", "#FFD21E", "RAG_Project"),
        ("langchain", "LangChain", "#7FC8FF", "RAG_Project"), ("ollama", "Ollama", ICE, "OpenPersona"),
        ("opencv", "OpenCV", "#8C7BFF", "tankri_ocr_proj"), ("mlflow", "MLflow", "#3FB1F0", "vibeai-ms1")],
    "Data": [
        ("pandas", "pandas", "#E9A6FF", "MemEngine"), ("numpy", "NumPy", "#6FB7F2", "tankri_ocr_proj"),
        ("polars", "Polars", "#5FB4FF", "#now-building"), ("duckdb", "DuckDB", "#FFF000", "#now-building"),
        ("neo4j", "Neo4j", "#5DA9FF", "MemEngine"), ("mongodb", "MongoDB", "#5CC26B", "HealX.ai"),
        ("redis", "Redis", "#FF6A5E", "vibeai-ms1"), ("supabase", "Supabase", "#3FCF8E", "vibeai-fe")],
    "Building and shipping": [
        ("fastapi", "FastAPI", "#1FC7B0", "mandate-retry-orchestrator"), ("celery", "Celery", "#9BCB5A", "vibeai-ms1"),
        ("docker", "Docker", "#4DA6FF", "vibeai-ms1"), ("typescript", "TypeScript", "#5B9DEB", "OpenPersona"),
        ("react", "React", "#61DAFB", "HealX.ai"), ("nextdotjs", "Next.js", ICE, "vibeai-fe"),
        ("nodedotjs", "Node.js", "#78C257", "HealX.ai"), ("tailwindcss", "Tailwind", "#38C5F2", "HealX.ai")],
}


def banner():
    s, base, x = 0.182, 192, 48.0
    # Each cluster: glyphs with x offsets from the font's mark anchors, advance, reading.
    clusters = [
        ([("𑚁", 0)], 703, "ā"), ([("𑚤", 0), ("ya.blw", 375)], 420, "rya"), ([("𑚝", 0)], 490, "na"), None,
        ([("𑚕", 0), ("𑚭", 340)], 515, "ṭhā"), ([("𑚊", 0), ("𑚰", 361)], 723, "ku"), ([("𑚤", 0)], 420, "ra"),
    ]
    out, i = "", 0
    for c in clusters:
        if c is None:
            x += 172 * s
            continue
        glyphs, adv, reading = c
        boxes = [(GLYPHS[k]["box"], dx) for k, dx in glyphs]
        x0 = x + min(b[0] + d for b, d in boxes) * s - 7
        x1 = x + max(b[2] + d for b, d in boxes) * s + 7
        y0 = base - max(b[3] for b, _ in boxes) * s - 8
        y1 = base - min(b[1] for b, _ in boxes) * s + 8
        write, seen = 0.2 + i * 0.38, 3.0 + 1.6 * (x1 - 20) / 800
        for k, dx in glyphs:
            out += (f'<path transform="translate({x+dx*s:.1f} {base}) scale({s} {-s})" d="{GLYPHS[k]["d"]}" '
                    f'class="ink" pathLength="1" style="animation-delay:{write:.2f}s"/>')
        L = 15
        corners = (f"M{x0:.1f} {y0+L:.1f}v{-L}h{L}M{x1-L:.1f} {y0:.1f}h{L}v{L}"
                   f"M{x1:.1f} {y1-L:.1f}v{L}h{-L}M{x0+L:.1f} {y1:.1f}h{-L}v{-L}")
        cx, w = (x0 + x1) / 2, 22 + 13 * len(reading)
        out += (f'<path d="{corners}" class="box" style="animation-delay:{seen:.2f}s"/>'
                f'<g class="chip" style="animation-delay:{seen+.12:.2f}s;transform-origin:{cx:.0f}px 278px">'
                f'<rect x="{cx-w/2:.1f}" y="261" width="{w}" height="34" rx="17" fill="{APRICOT}"/>'
                + text(f"{cx:.1f}", 285, reading, 23, INK, 700, 'text-anchor="middle"') + "</g>")
        x += adv * s + (30 if reading == "rya" else 18)
        i += 1
    rnd = random.Random(745)
    stars = "".join(f'<rect x="{rnd.randrange(10, 830)}" y="{rnd.randrange(8, 290)}" width="{(z := rnd.choice([2, 3, 4]))}" height="{z}" '
                    f'fill="{rnd.choice([ICE, AQUA, PINK])}" class="t" style="animation-delay:{-rnd.random()*4:.1f}s"/>' for _ in range(46))
    floor = "".join(f'<path d="M{420+k*22} 306L{420+k*150} 440"/>' for k in range(-14, 15))
    floor += "".join(f'<path class="h" d="M0 306H840" style="animation-delay:{-k*.5}s"/>' for k in range(8))
    n = len(FOCUS)
    focus = "".join(pixel(222, 386, f, 3, APRICOT, extra=f'class="f" style="animation-delay:{3*(k-n)}s;opacity:{int(k == 0)}"')
                    for k, f in enumerate(FOCUS))
    show = 100 / n
    css = f"""
.ink{{fill:{ICE};stroke:{ICE};stroke-width:12;stroke-dasharray:1;animation:write 1.1s ease-out both}}
.box{{fill:none;stroke:{APRICOT};stroke-width:3.5;animation:show .25s ease-out both}}
.chip{{animation:pop .45s cubic-bezier(.2,1.6,.4,1) both}}
.scan{{opacity:0;animation:scan 1.6s 3s linear both}}
.f{{animation:focus {3*n}s infinite both}}
.t{{animation:twinkle 4s steps(2) infinite}}
.h{{animation:floor 4s linear infinite}}
@keyframes write{{0%{{fill-opacity:0;stroke-dashoffset:1}}65%{{fill-opacity:0}}100%{{fill-opacity:1;stroke-dashoffset:0}}}}
@keyframes show{{from{{opacity:0}}}}
@keyframes twinkle{{50%{{opacity:.15}}}}
@keyframes floor{{0%{{transform:translateY(0)}}25%{{transform:translateY(7px)}}50%{{transform:translateY(24px)}}75%{{transform:translateY(58px)}}100%{{transform:translateY(125px)}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.4)}}}}
@keyframes scan{{0%{{opacity:1;transform:translateX(-130px)}}97%{{opacity:1}}100%{{opacity:0;transform:translateX(720px)}}}}
@keyframes focus{{0%,{show-.1:.1f}%{{opacity:1}}{show:.1f}%,100%{{opacity:0}}}}"""
    body = (f'<defs><linearGradient id="g" x2="0" y2="1"><stop offset="0" stop-color="{NIGHT}"/><stop offset=".45" stop-color="#1B2C96"/><stop offset="1" stop-color="{COBALT}"/></linearGradient>'
            f'<linearGradient id="b"><stop offset="0" stop-color="{APRICOT}" stop-opacity="0"/><stop offset="1" stop-color="{APRICOT}" stop-opacity=".5"/></linearGradient>'
            f'<pattern id="l" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{NIGHT}" fill-opacity=".13"/></pattern>'
            f'<clipPath id="c"><rect width="840" height="424" rx="6"/></clipPath></defs><g clip-path="url(#c)">'
            f'<rect width="840" height="306" fill="url(#g)"/>{stars}'
            f'<rect class="scan" y="0" width="120" height="306" fill="url(#b)"/>{out}'
            f'<rect y="306" width="840" height="118" fill="{NIGHT}"/><g stroke="{COBALT}" stroke-opacity=".55" stroke-width="2">{floor}</g>'
            f'<rect y="304" width="840" height="4" fill="{AQUA}"/>'
            f'<g>{pixel(50, 332, "Aryan Thakur", 6, PINK)}{pixel(46, 328, "Aryan Thakur", 6, ICE)}{pixel(46, 386, "I work on", 3, MIST)}{focus}</g>'
            f'<rect width="840" height="424" fill="url(#l)"/></g>')
    save("assets/banner.svg", svg(840, 424, "Aryan Thakur. The name is written in the Takri script and read letter by letter.", body, css))


def moves():
    """Skill list. The character swaps what it holds as the highlight moves down."""
    px, T, n = 6, 15, len(MOVES)
    k = 100 / n
    H = 74 + n * 57 + 22
    foot = H - 50
    top = foot - 50 * px
    turn = lambda i: f'style="animation-delay:{i*T/n-T:g}s;opacity:{int(i == 0)}"'
    city = "".join(f'<rect x="{x}" y="{foot-h}" width="{w}" height="{h}" fill="#4A2350"/>' for x, w, h in [(-36, 30, 70), (-6, 30, 116), (274, 30, 62), (304, 30, 104), (24, 34, 92), (58, 26, 58), (84, 38, 120), (150, 30, 74), (180, 40, 108), (220, 24, 66), (244, 30, 96)])
    city += "".join(f'<rect x="{x}" y="{y}" width="5" height="7" fill="#FFB870" fill-opacity=".7"/>' for x, y in [(34, foot-70), (30, foot-46), (192, foot-90), (232, foot-52), (256, foot-78), (256, foot-50)])
    held = "".join(f'<g class="m" {turn(i)}>{item(px)}</g>' for i, (_, _, item, _) in enumerate(MOVES))
    scene = lambda x, y, w, h: (
        f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{149-w/2} {H-24-h} {w} {h}" shape-rendering="crispEdges"><rect x="-100" y="{H-24-h}" width="500" height="{h}" fill="url(#dusk)"/>'
        f'<circle cx="132" cy="{top+92}" r="100" fill="#FF7A45"/>{city}<rect x="-100" y="{foot}" width="500" height="60" fill="#170E26"/><rect x="-100" y="{foot}" width="500" height="4" fill="#FF7A45"/>'
        f'<g transform="translate(38 {top})">{avatar.hero(px)}{held}</g></svg>')
    rows = ""
    for i, (name, line, _, colour) in enumerate(MOVES):
        y = 74 + i * 57
        rows += (f'<g class="m" {turn(i)}><rect x="294" y="{y-9}" width="522" height="52" fill="{colour}" fill-opacity=".2"/><rect x="294" y="{y-9}" width="5" height="52" fill="{colour}"/></g>'
                 + pixel(312, y, name, 2.6, ICE) + text(312, y + 37, line, 17, MIST)
                 + f'<rect x="784" y="{y+7}" width="18" height="18" fill="{colour}"/>')
    css = f""".m{{animation:pick {T}s infinite both}}{avatar.CSS}
@keyframes pick{{0%,{k-.1:.1f}%{{opacity:1}}{k:.1f}%,100%{{opacity:0}}}}"""
    body = (f'<defs><linearGradient id="dusk" x2="0" y2="1"><stop offset="0" stop-color="#2B1450"/><stop offset="1" stop-color="#C23A4B"/></linearGradient></defs>'
            + panel(840, H) + scene(24, 24, 250, H - 48) + pixel(296, 32, "Skills", 3.4, AQUA) + rows)
    title = "Skills: " + "; ".join(f"{a}, {b}" for a, b, *_ in MOVES)
    save("assets/moves.svg", svg(840, H, title, body, css))
    # Phones: the same scene on top, full-width rows underneath.
    rows, first = "", 412
    for i, (name, line, _, colour) in enumerate(MOVES):
        y = first + i * 64
        rows += (f'<g class="m" {turn(i)}><rect x="14" y="{y-11}" width="372" height="60" fill="{colour}" fill-opacity=".2"/><rect x="14" y="{y-11}" width="5" height="60" fill="{colour}"/></g>'
                 + pixel(30, y, name, 2.6, ICE) + text(30, y + 39, line, 17, MIST))
    tall = first + n * 64 + 6
    defs = body[:body.index("</defs>") + 7]
    save("assets/moves-phone.svg", svg(400, tall, title, defs + panel(400, tall) + scene(14, 14, 372, 370) + rows, css))


def surgeon():
    """Neurons light up, a blade passes, and the ones it cuts go dark."""
    rnd = random.Random(7)
    dots, cut = "", {(2, 1), (3, 3), (4, 2), (6, 0), (7, 3), (8, 2), (10, 1), (11, 3), (12, 2)}
    for c in range(15):
        for r in range(5):
            x, y, hot = 32 + c * 24, 72 + r * 22, (c, r) in cut
            col = "#FF8A3D" if hot else rnd.choice(["#26346E", "#2E3F86", "#384C9C"])
            dots += f'<rect x="{x}" y="{y}" width="12" height="12" fill="{col}"' + (f' class="n" style="animation-delay:{c*.13-6:.2f}s"' if hot else "") + "/>"
    css = """.n{animation:cut 6s infinite}.bl{animation:go 6s linear infinite}
@keyframes cut{0%,18%{opacity:1;transform:none}19%{opacity:1;fill:#fff}22%,88%{opacity:.12}94%,100%{opacity:1}}
@keyframes go{0%,17%{transform:translateX(-30px);opacity:0}18%{transform:translateX(0);opacity:1}51%{transform:translateX(366px);opacity:1}52%,100%{transform:translateX(366px);opacity:0}}"""
    body = (panel(410, 290) + pixel(28, 28, "Model Surgeon", 2.6, "#FF8A3D") + dots + f'<rect class="bl" x="24" y="62" width="4" height="118" fill="{ICE}" opacity="0"/>'
            + text(28, 218, "Finds the neurons behind an LLM's answer,", 17.5, ICE) + text(28, 240, "then cuts them to check.", 17.5, ICE)
            + text(28, 266, "Cutting 100 of 116,736 changes 86% of answers", 15.5, MIST))
    save("assets/surgeon.svg", svg(410, 290, "Model Surgeon finds the neurons behind an LLM's answer, then cuts them to check. Cutting 100 of 116,736 changes 86% of answers.", body, css))


def algomon():
    """Illustrative candles, revealed one at a time like the replay mode."""
    rnd, price, bars = random.Random(11), 50.0, ""
    for i in range(22):
        move = rnd.uniform(-15, 16)
        nxt = max(12, min(92, price + move))
        x, up = 32 + i * 16, nxt >= price
        y, h = 180 - max(price, nxt) * 1.1, max(abs(nxt - price) * 1.1, 4)
        col = "#7BE07B" if up else PINK
        bars += (f'<g class="k" style="animation-name:k{i}"><rect x="{x+4}" y="{y-7:.0f}" width="2" height="{h+14:.0f}" fill="{col}"/>'
                 f'<rect x="{x}" y="{y:.0f}" width="10" height="{h:.0f}" fill="{col}"/></g>')
        price = nxt
    # Every candle stays hidden until its turn, then holds until the loop restarts.
    css = ".k{animation:7s steps(1) infinite}" + "".join(f"@keyframes k{i}{{0%{{opacity:0}}{4+i*3.2:.1f}%,100%{{opacity:1}}}}" for i in range(22))
    body = (panel(410, 290) + pixel(28, 28, "Algomon", 2.6, "#7BE07B") + bars
            + text(28, 218, "A quant lab where AI agents pitch ideas and", 17.5, ICE) + text(28, 240, "a skeptic tries to kill them.", 17.5, ICE)
            + text(28, 266, "Replays the past with the future hidden", 16, MIST))
    save("assets/algomon.svg", svg(410, 290, "Algomon is a quant lab where AI agents pitch ideas and a skeptic tries to kill them. It replays the past with the future hidden.", body, css))


def devops():
    """Tickets ride a belt into a bot and come out solved. Drawn wide, and again for phones."""
    bot = ["......a......", "......g......", "..ggggggggg..", ".ggggggggggg.", ".gKKKKKKKKKg.", "ggKccKKKccKgg", "ggKccKKKccKgg", ".gKKKKKKKKKg.", ".ggggggggggg.", "..ggggggggg..", "...gg...gg..."]
    tones = {"a": PINK, "g": "#DCE6FF", "K": "#14203F", "c": AQUA}
    check = ["......X", ".....XX", "X...XX.", "XX.XX..", ".XXX...", "..X...."]
    n, T = 5, 7.5
    art = f'<rect y="100" width="354" height="4" fill="{LINE}"/>' + "".join(f'<rect class="b" x="{x}" y="108" width="10" height="4" fill="{LINE}"/>' for x in range(-20, 354, 20))
    for i in range(n):
        at = f'style="animation-delay:{(i-n)*T/n:g}s"'
        lines = f'<path d="M8 12h26M8 20h18" stroke="{MIST}" stroke-width="3"/>'
        art += (f'<g class="tk" {at}><g class="open" {at}><rect y="66" width="44" height="32" fill="#26346E"/><rect y="66" width="4" height="32" fill="{APRICOT}"/><g transform="translate(4 66)">{lines}</g></g>'
                f'<g class="done" {at}><rect y="66" width="44" height="32" fill="#1D5A4B"/><path transform="translate(11 73)" fill="#7BE07B" d="{runs([[c == "X" for c in r] for r in check], 3)}"/></g></g>')
    art += f'<g class="bt" shape-rendering="crispEdges">{avatar.paint(bot, 6, 138, 34, tones)}</g>'
    css = f""".tk{{animation:ride {T}s linear infinite}}.open{{animation:open {T}s infinite}}.done{{opacity:0;animation:done {T}s infinite}}.bt{{animation:work .75s steps(2,jump-none) infinite alternate}}.b{{animation:belt .45s linear infinite}}
@keyframes ride{{from{{transform:translateX(-50px)}}to{{transform:translateX(360px)}}}}@keyframes open{{0%,50%{{opacity:1}}50.1%,100%{{opacity:0}}}}@keyframes done{{0%,50%{{opacity:0}}50.1%,100%{{opacity:1}}}}
@keyframes work{{to{{transform:translateY(-4px)}}}}@keyframes belt{{to{{transform:translateX(20px)}}}}"""
    title = "DevOps agents. Interning at Razorpay as an AI builder on the DevOps team, building agents that solve tickets and make the team's work easier."
    clip = lambda x, y: f'<svg x="{x}" y="{y}" width="354" height="124" viewBox="0 0 354 124">{art}</svg>'
    save("assets/devops.svg", svg(840, 184, title, panel(840, 184) + pixel(28, 30, "DevOps agents", 2.6, AQUA)
         + text(28, 86, "Building AI agents that solve tickets and", 17.5, ICE) + text(28, 108, "make the DevOps team's work easier.", 17.5, ICE)
         + text(28, 146, "Interning at Razorpay as an AI builder", 16, MIST) + clip(456, 28), css))
    save("assets/devops-phone.svg", svg(410, 290, title, panel(410, 290) + pixel(28, 28, "DevOps agents", 2.6, AQUA) + clip(28, 56)
         + text(28, 218, "Building AI agents that solve tickets and", 17.5, ICE) + text(28, 240, "make the DevOps team's work easier.", 17.5, ICE)
         + text(28, 266, "Interning at Razorpay as an AI builder", 16, MIST), css))


def tiles():
    icons = json.loads((HERE / "icons.json").read_text())["icons"]
    md = ""
    for group, items in STACK.items():
        md += f"**{group}**\n\n"
        for i, (slug, label, colour, repo) in enumerate(items):
            css = f".i{{transform-origin:50px 40px;animation:in .4s {i*.07:.2f}s steps(4) both}}@keyframes in{{from{{opacity:0;transform:scale(.3)}}}}"
            body = (panel(100, 100, n=5) + f'<g class="i"><path transform="translate(31 20) scale(1.6)" d="{icons[slug]}" fill="{colour}"/></g>'
                    + text(50, 83, label, 13.5, ICE, 500, 'text-anchor="middle"'))
            save(f"assets/stack/{slug}.svg", svg(100, 100, label, body, css))
            md += f'<a href="https://github.com/Arkur745{'' if repo[0] == '#' else '/'}{repo}"><img src="assets/stack/{slug}.svg" width="98" alt="{label}"></a>\n'
        md += "\n"
    return md


if __name__ == "__main__":
    banner()
    moves()
    surgeon()
    algomon()
    devops()
    save("docs/font.json", json.dumps(PIXELS))
    stack = tiles()
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    a, b = "<!-- stack -->\n", "<!-- /stack -->"
    save("README.md", readme.split(a)[0] + a + stack + b + readme.split(b)[1])
