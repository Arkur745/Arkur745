"""Shared palette, pixel font and helpers for the profile graphics. Standard library only."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).parent
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf8"))["glyphs"]

NIGHT, INK, LINE, COBALT = "#0A0F2B", "#111839", "#2E3B78", "#2F50F0"
ICE, MIST, APRICOT, AQUA, PINK = "#F1F5FF", "#A9B6E3", "#FFB870", "#4FE3D0", "#FF6FA8"
FONT = "'Segoe UI', -apple-system, 'Helvetica Neue', 'Noto Sans', Arial, sans-serif"

# 5x7 bitmap letters, one hex pair per row.
PIXELS = {k: [int(v[i:i+2], 16) for i in range(0, 14, 2)] for k, v in {
    "A": "0E11111F111111", "B": "1E11111E11111E", "C": "0E11101010110E", "D": "1E11111111111E", "E": "1F10101E10101F",
    "F": "1F10101E101010", "G": "0E11101711110F", "H": "1111111F111111", "I": "0E04040404040E", "J": "0702020202120C",
    "K": "11121418141211", "L": "1010101010101F", "M": "111B1515111111", "N": "11111915131111", "O": "0E11111111110E",
    "P": "1E11111E101010", "Q": "0E11111115120D", "R": "1E11111E141211", "S": "0F10100E01011E", "T": "1F040404040404",
    "U": "1111111111110E", "V": "11111111110A04", "W": "1111111515150A", "X": "11110A040A1111", "Y": "1111110A040404",
    "Z": "1F01020408101F", "0": "0E11131519110E", "1": "040C040404040E", "2": "0E11010204081F", "3": "1F02040201110E",
    "4": "02060A121F0202", "5": "1F101E0101110E", "6": "0608101E11110E", "7": "1F010204080808", "8": "0E11110E11110E",
    "9": "0E11110F01020C", " ": "00000000000000", ".": "00000000000C0C", ",": "000000000C0408", ":": "000C0C000C0C00",
    "-": "0000001F000000", "%": "18190204081303", "!": "04040404040004", "/": "00010204081000"}.items()}


def svg(w, h, title, body, css=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{title}"><title>{title}</title><style>text{{font-family:{FONT}}}'
        f"{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n"
    )


def text(x, y, s, size, fill, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'


def runs(rows, px, x0=0, y0=0):
    """Path data for rows of truthy cells, merging horizontal neighbours."""
    d = ""
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            if row[c]:
                n = 1
                while c + n < len(row) and row[c + n]:
                    n += 1
                d += f"M{x0+c*px:g} {y0+r*px:g}h{n*px:g}v{px:g}h{-n*px:g}z"
                c += n
            else:
                c += 1
    return d


def pixel(x, y, s, px, fill, anchor="start", extra=""):
    """Bitmap lettering; y is the top edge. Each letter is 6 cells wide including its gap."""
    s = str(s).upper()
    w = (len(s) * 6 - 1) * px
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    d = "".join(runs([[row >> (4 - b) & 1 for b in range(5)] for row in PIXELS[ch]], px, x + i * 6 * px, y) for i, ch in enumerate(s))
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def panel(w, h, fill=INK, line=LINE, n=6):
    """A box with stepped pixel corners."""
    p = lambda i: (f"M{2*n} {i}H{w-2*n}V{n+i}H{w-n}V{2*n}H{w-i}V{h-2*n}H{w-n}V{h-n}H{w-2*n}V{h-i}H{2*n}V{h-n}H{n}V{h-2*n}H{i}V{2*n}H{n}V{n}H{2*n}Z")
    return f'<path d="{p(2)}" fill="{fill}" stroke="{line}" stroke-width="3" shape-rendering="crispEdges"/>'


def save(path, content):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf8", newline="\n")
