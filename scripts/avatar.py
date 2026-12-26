"""The pixel character and the thing it holds for each skill. One fine cell is half a px."""
import math
from art import APRICOT, AQUA, GLYPHS, ICE, PINK, runs

W, H, CX = 60, 52, 30
TONES = {"s": "#F3C197", "S": "#DA9F76", "b": "#D3A27E", "B": "#6B4C40", "K": "#1D171D", "M": "#A5564C", "m": "#D98A7A",
         "h": "#1A1822", "H": "#55517A", "g": "#D5DAE8", "l": "#1B2140", "L": "#5A2C4C", "i": "#8FA0D8"}
COAT = {"c": "#3D3956", "C": "#625D86", "D": "#27243A", "k": "#12111B", "a": "#8E95A6", "A": "#B9BFCC", "F": "#656B7D",
        "s": "#F3C197", "S": "#DA9F76", "p": "#2F2D42", "P": "#201E30", "q": "#F4F6FF", "Q": "#C9CEDC", "x": "#4A4A5E", "o": "#FF9A5C"}


def paint(rows, px, x=0, y=0, tones=TONES):
    return "".join(f'<path fill="{c}" d="{runs([[a == t for a in r] for r in rows], px, x, y)}"/>'
                   for t, c in tones.items() if any(t in r for r in rows))


def grid(w, h):
    g = [["."] * w for _ in range(h)]

    def put(x, y, c, only=None):
        if 0 <= x < w and 0 <= y < h and (only is None or g[y][x] in only):
            g[y][x] = c
    return g, put


def head():
    g, put = grid(W, H)

    def sym(xs, y, c):
        for x in xs:
            put(CX + x, y, c)
            put(CX - 1 - x, y, c)
    for y in range(44, 49):
        sym(range(5), y, "S")
    for y in range(14, 47):  # face, tapering to the chin, with light stubble along the jaw
        t = max(0, (y - 33) / 14.2)
        n = max(round(13 * math.sqrt(max(0, 1 - t ** 2.7)) * (1 - .1 * t)), 5)
        for x in range(CX - n, CX + n):
            edge = min(x - (CX - n), CX + n - 1 - x)
            put(x, y, "b" if y >= 45 or (y >= 36 and edge < (1 if y < 39 else 2 if y < 42 else 3)) else "s")
    for y in range(28, 34):
        for k in range(2 if 29 <= y <= 32 else 1):
            put(CX - 14 - k, y, "s")
            put(CX + 13 + k, y, "s")
    sym(range(3, 10), 25, "K")
    sym(range(5, 11), 24, "K")
    sym([0, 1], 35, "S")
    sym(range(1, 5), 38, "B")
    sym(range(2, 7), 39, "B")
    sym([0], 43, "b")
    sym(range(4), 41, "M")
    put(CX + 4, 40, "M")
    put(CX + 5, 40, "M")
    sym(range(2), 42, "m")
    curls = [(CX - .5 + 12.4 * math.cos(a), 18.5 + 8.6 * math.sin(a), 3.1 if i % 2 else 2.7)
             for i in range(9) for a in [math.pi * (1.04 + .92 * i / 8)]]
    curls += [(CX - 8 + i * 4, 15, 3.4) for i in range(5)]
    curls += [(CX - 9.5, 18.6, 2.4), (CX - 5.5, 19.3, 2.5), (CX - 1.5, 18.4, 2.3), (CX + 3, 17.6, 2.2), (CX + 7.5, 17.8, 2.3), (CX + 11, 19, 2.2)]
    for a, b, r in curls:
        for y in range(H):
            for x in range(W):
                if (x - a) ** 2 + (y - b) ** 2 <= r * r:
                    put(x, y, "h")
    for xs, end in (((-13, 12), 29), ((-14, 13), 26), ((-12, 11), 23)):
        for y in range(17, end):
            for x in xs:
                put(CX + x, y, "h")
    for x, y in ((-9, 13), (-3, 11), (4, 12), (9, 14)):
        for dx, dy in ((0, 1), (1, 0), (2, 0), (3, 1)):
            put(CX + x + dx, y + dy, "H", "h")
    for y in range(27, 35):  # sunglasses
        for x in range(2, 13):
            if y in (27, 34) and x in (2, 12):
                continue
            sym([x], y, "g" if y in (27, 34) or x in (2, 12) else "l" if y < 31 else "L")
    sym([0, 1], 29, "g")
    sym([13], 28, "g")
    for k in range(3):
        put(CX - 10 + k, 31 - k, "i")
        put(CX + 5 + k, 31 - k, "i")
    return g


def body():
    """Open puffer coat, long scarf, dark trousers, white trainers. The right arm is raised."""
    g, put = grid(52, 52)
    c = 26
    for y in range(26, 49):  # legs
        for x in range(5 if y > 30 else 0, 14 if y < 38 else 13):
            put(c + x, y, "p" if x > 6 else "P")
            put(c - 1 - x, y, "p" if x < 11 else "P")
    for y in range(46, 52):
        for x in range(3, 15 if y < 49 else 17):
            tone = "x" if y > 49 else "Q" if y == 49 or (y == 47 and x % 3 == 0) else "q"
            put(c + x, y, tone)
            put(c - 1 - x, y, tone)
    for y in range(28):  # coat: rows of quilting that bulge between seams
        q = (y - 3) % 6
        n = {0: 9, 1: 12, 2: 14}.get(y, 16 if q in (0, 5) else 17)
        for x in range(-n, n):
            put(c + x, y, "D" if q == 5 and y > 3 else "C" if q == 1 and y > 3 and 9 <= abs(x + .5) < 14 else "c")
    for y in range(4, 25):  # lowered arm
        q = (y - 3) % 6
        for x in range(1 if q in (0, 5) else 0, 7):
            put(c - 23 + x + (y < 6) * 2, y, "D" if q == 5 or x == 6 else "C" if q == 1 and 1 < x < 5 else "c")
    for y in range(25, 29):
        for x in range(3, 7):
            put(c - 24 + x, y, "S" if y == 28 else "s")
    for x in range(15, 25):  # raised arm
        for y in range(5 if x < 23 else 6, 14 if x < 23 else 13):
            put(c + x, y, "D" if x in (18, 23) or y == 13 else "C" if y == 6 else "c")
    for y in range(28):  # black top between the open zips
        for x in range(-4, 4):
            put(c + x, y, "k")
    for y in range(26):  # scarf
        for x in range(4):
            if y < 25 or x % 2:
                put(c - 8 + x, y, "F" if x == 3 else "A" if x == 1 and y % 9 < 6 else "a")
            if y < 20 or (y < 22 and x % 2):
                put(c + 4 + x, y, "F" if x == 0 else "A" if x == 2 and y % 8 < 5 else "a")
    for y, n in enumerate((6, 8, 9, 8, 6)):
        for x in range(-n, n):
            put(c + x, y, "F" if y == 4 or (y == 2 and x > -3) else "A" if y == 1 and x < 3 else "a")
    for y in range(4, 46):  # sunset catching the left edge
        x = next((i for i, v in enumerate(g[y]) if v != "."), None)
        if x is not None and g[y][x] in "cCDpP":
            g[y][x] = "o"
    return g


def blocks(px, *rects):
    return "".join(f'<rect x="{x*px:g}" y="{y*px:g}" width="{w*px:g}" height="{h*px:g}" fill="{c}"/>' for x, y, w, h, c in rects)


def hand(px, y=24):
    return blocks(px, (22, y, 4, 3, COAT["s"]), (22, y + 2, 4, 1, COAT["S"]))


SAW = ["...gggg...", "..gGGGGg.."] + ["..gGddGg.."] * 15 + ["..gGGGGg..", ".kkkkkkkk.", ".rrrrrrrr.", "rrRRrrrrrr", "rrRrrrkkrr",
       "rrrrrrkkrr", "rrrrrrrrrr", ".rrrrrrrr.", ".kkssssk..", "...ssss..."]
SAW_TONES = {"g": "#8D97BE", "G": "#E4E9FA", "d": "#5A6490", "k": "#14172F", "r": "#FF6A2B", "R": "#FFC08A", "s": COAT["s"]}


def bots(px):
    bot = ["...a...", "..ggg..", ".ggggg.", "gKcKcKg", "gKKKKKg", ".ggggg.", "..f.f.."]
    t = {"a": PINK, "g": "#DCE6FF", "K": "#14203F", "c": AQUA, "f": APRICOT}
    return (hand(px) + f'<g class="fa">{paint(bot, px, 23.5*px, 14*px, t)}</g><g class="fb">{paint(bot, px, 28*px, 3*px, t)}</g>'
            f'<g class="fa">{paint(bot, px*.8, -1.6*px, 5*px, t)}</g>')


def saw(px):
    teeth = lambda odd: runs([[(r + odd) % 3 == 0 and c in (1, 8) for c in range(10)] for r in range(1, 18)], px, 0, px)
    return (f'<g transform="translate({22*px} {3*px})"><g class="rev"><path class="f1" fill="#E4E9FA" d="{teeth(0)}"/>'
            f'<path class="f2" fill="#E4E9FA" d="{teeth(1)}"/>{paint(SAW, px, 0, 0, SAW_TONES)}</g></g>')


def scan(px):
    g = GLYPHS["\U000116A9"]
    s, x, y, w = 9 * px / 900, 27 * px, 7 * px, 9 * px
    corners = f"M{x} {y+2*px}v{-2*px}h{2*px}M{x+w-2*px} {y}h{2*px}v{2*px}M{x+w} {y+11*px}v{2*px}h{-2*px}M{x+2*px} {y+13*px}h{-2*px}v{-2*px}"
    lens = blocks(px, (7.5, 14, 4.5, 3, PINK), (14, 14, 4.5, 3, PINK))
    return (hand(px) + f'<g class="bob"><g class="pulse">{lens}</g></g>'
            f'<path class="pulse" fill="{PINK}" fill-opacity=".4" d="M{18.5*px} {15.5*px}L{36*px} {6*px}V{21*px}z"/>'
            f'<path fill="{ICE}" transform="translate({x+px} {y+10.5*px}) scale({s:.4f} {-s:.4f})" d="{g["d"]}"/>'
            f'<path fill="none" stroke="{ICE}" stroke-width="{px*.7:g}" d="{corners}"/>')


def phones(px):
    """Headphones on, equaliser rising from the palm."""
    f, cells = px / 2, [["."] * W for _ in range(H)]
    for y in range(4, 28):
        for x in range(W):
            d = math.hypot((x + .5 - CX) / 17.2, (y - 24) / 18.5)
            if .9 <= d <= 1.02 and y < 25:
                cells[y][x] = "u" if d < .96 else "U"
    for y in range(23, 37):
        for k in range(5):
            if y in (23, 36) and k in (0, 4):
                continue
            tone = "n" if k == 4 else "U" if 26 <= y <= 33 and k == 1 else "u"
            cells[y][CX - 19 + k] = tone
            cells[y][CX + 18 - k] = tone
    on = paint(cells, f, -4 * f, 0, {"u": "#6C7DFF", "U": "#C9D2FF", "n": "#20233D"})
    bars = "".join(f'<rect class="eq" style="animation-delay:-{d}s" x="{(20.5+i*2.2)*px:g}" y="{(22-h)*px:g}" width="{1.5*px:g}" height="{h*px:g}" fill="{c}"/>'
                   for i, (h, d, c) in enumerate([(5, .1, AQUA), (9, .5, "#6CB8FF"), (13, .3, "#8FA5FF"), (16, .7, "#B58CFF"), (11, .2, PINK), (7, .6, APRICOT)]))
    return hand(px) + f'<g class="bob">{on}</g>' + bars


def katana(px):
    r, y = hand(px) + blocks(px, (23, 22, 2, 8, "#20203A"), (23, 24, 2, 1, "#FFE27A"), (21, 21, 6, 1, "#FFE27A")), 21
    for i, (h, up) in enumerate([(3, 1), (2, 0), (4, 1), (3, 1), (2, 0), (4, 1)]):
        y -= h
        c = "#7BE07B" if up else PINK
        r += f'<g class="gl" style="animation-delay:{i*.12:.2f}s">' + blocks(px, (23.5, y, 1, h, c), (22.5, y + .4, 3, h - .8, c)) + "</g>"
    return r


def rocket(px):
    ship = ["...rr...", "..rrrr..", "..wwww..", ".wwwwww.", ".wwbbww.", ".wbLLbw.", ".wwbbww.", ".wwwwww.", ".wwwwww.", ".wwwwww.", "rwwwwwwr", "rrwwwwrr", "rr.kk.rr"]
    t = {"r": "#FF6A5E", "w": ICE, "b": "#3C5BFF", "L": "#8FE8FF", "k": "#3A3F5E"}
    fire = "".join(f'<path class="f{k+1}" fill="{c}" d="M{25*px} {17*px}h{4*px}v{(2+k)*px}h{-px}v{2*px}h{-2*px}v{-2*px}h{-px}z"/>' for k, c in enumerate(["#FFE27A", APRICOT]))
    return hand(px) + f'<g class="fb">{fire}{paint(ship, px, 23*px, 4*px, t)}</g>'


CSS = """.bob{animation:bob 1.2s steps(2,jump-none) infinite alternate}.rev{animation:rev .12s steps(2,jump-none) infinite alternate}
.f1{animation:flap .16s infinite}.f2{opacity:0;animation:flap .16s -.08s infinite}.fa{animation:float 1.6s ease-in-out infinite alternate}
.fb{animation:float 1.3s -.6s ease-in-out infinite alternate}.pulse{animation:pulse 1s infinite alternate}.gl{animation:glint 1.4s infinite}
.eq{transform-box:fill-box;transform-origin:50% 100%;animation:eq .55s steps(5) infinite alternate}
@keyframes bob{to{transform:translateY(3px)}}@keyframes rev{to{transform:translate(1.5px,-1.5px)}}@keyframes flap{0%,49.9%{opacity:1}50%,100%{opacity:0}}
@keyframes float{to{transform:translateY(-8px)}}@keyframes pulse{from{opacity:.25}to{opacity:.9}}@keyframes glint{0%,70%,100%{opacity:1}80%{opacity:.8}}
@keyframes eq{from{transform:scaleY(.25)}to{transform:scaleY(1)}}"""


def hero(px):
    f = px / 2
    return paint(body(), f, 0, 24 * px, COAT) + f'<g class="bob">{paint(head(), f, -4*f)}</g>'
