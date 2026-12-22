"""Draws the site's vector artwork: hero layers, abstract project covers, monogram and favicon.
Run from the project root: python tools/make_art.py  (needs: pip install fonttools brotli)"""
import math, pathlib
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

P, INK, LAV, IVORY, BEIGE, WHITE = "#6A4A91", "#222222", "#E5DDF5", "#FAF9F6", "#EDE8E2", "#FFFFFF"
root = pathlib.Path(__file__).resolve().parent.parent
petrona = instantiateVariableFont(TTFont(root / "static/fonts/petrona-latin-wght-normal.woff2"), {"wght": 460})

def text(s, x, y, size, fill):
    gs, cmap, k = petrona.getGlyphSet(), petrona.getBestCmap(), size / petrona["head"].unitsPerEm
    d = ""
    for ch in s:
        g = gs[cmap[ord(ch)]]; pen = SVGPathPen(gs, lambda v: f"{v:.1f}")
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); d += pen.getCommands(); x += g.width * k * .985
    return f'<path fill="{fill}" d="{d}"/>'

def rr(x, y, w, h, r, **a):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ' + " ".join(f'{k.replace("_","-")}="{v}"' for k, v in a.items()) + "/>"

MONO = "M9 33V7h8.2a7.3 7.3 0 0 1 0 14.6H9M16.5 33 26 11l9.5 22M20 25.6h12"
def mono(x, y, s, c, w=3):
    return f'<path transform="translate({x} {y}) scale({s})" d="{MONO}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def art(name, bg, body):
    (root / f"templates/components/art/{name}.html").write_text(
        f'<svg class="art" viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><rect width="1200" height="800" fill="{bg}"/>{body}</svg>\n')

# Graded meter: every bar is one more reason to be sure
b, n = "", 57
for i in range(n):
    a = math.pi * (1 - i / (n - 1)); on = i <= 41; ln = 70 + 150 * (i / 41) ** 1.6 if on else 70
    r0 = 236; col = P if on else "#BDABDD"
    b += f'<path d="M{600+r0*math.cos(a):.1f} {567-r0*math.sin(a):.1f}L{600+(r0+ln)*math.cos(a):.1f} {567-(r0+ln)*math.sin(a):.1f}" stroke="{col}" stroke-width="11" stroke-linecap="round" opacity="{.35+.65*i/41 if on else 1:.2f}"/>'
b += f'<circle cx="600" cy="567" r="140" fill="{IVORY}"/><path d="M544 569l40 40 78-87" fill="none" stroke="{P}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'
art("meter", LAV, b)
# Ripples spreading from one drop
b = "".join(f'<ellipse cx="640" cy="500" rx="{r}" ry="{r*.42:.0f}" fill="{c}"/>' for r, c in ((760, "#CFE2E3"), (600, "#BDD7D9"), (455, "#A6C8CC"), (325, "#86B2B8"), (210, "#5B8F98"), (110, "#2F6470")))
b += '<path d="M640 120c62 92 104 146 104 208a104 104 0 0 1-208 0c0-62 42-116 104-208z" fill="#2F6470"/><path d="M586 338a56 56 0 0 0 44 52" fill="none" stroke="#DCEBEC" stroke-width="12" stroke-linecap="round"/>'
art("ripple", "#DFECEC", b)
# Steps up to the light
b = '<circle cx="862" cy="248" r="102" fill="#E9A84C"/>'
for i, (h, c) in enumerate(((150, "#EBC48C"), (250, "#DDA35B"), (350, "#C27C31"), (450, "#A35F1B"))):
    x = 250 + i * 175; y = 800 - h; b += f'<path d="M{x} 800V{y+24}a24 24 0 0 1 24-24h127a24 24 0 0 1 24 24V800z" fill="{c}"/>'
    if i < 3: b += f'<circle cx="{x+87}" cy="{y+62}" r="27" fill="#FBF3E6"/><path d="M{x+75} {y+63}l9 9 16-19" fill="none" stroke="{c if i else "#C27C31"}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    else: b += f'<circle cx="{x+87}" cy="{y+62}" r="24" fill="none" stroke="#FBF3E6" stroke-width="6"/>'
art("steps", "#F8EAD3", b)
# A home seen from above, one room asking for help
w = 'fill="none" stroke="#35502F" stroke-width="16" stroke-linecap="square"'
b = '<path d="M520 150h380v250H520z" fill="#B9CBAE"/>' + f'<path {w} d="M280 150h620v500H280zM520 150v90M520 330v70M280 400h130M500 400h110M700 400h200M660 400v70M660 560v90"/>'
b += '<path d="M520 240a90 90 0 0 0 90 90M410 400a90 90 0 0 0 90-90" fill="none" stroke="#35502F" stroke-width="5" opacity=".6"/><path d="M718 196c-44 0-78 34-78 77 0 58 78 122 78 122s78-64 78-122c0-43-34-77-78-77z" fill="#C4552D"/><circle cx="718" cy="272" r="28" fill="#FAF9F6"/>'
art("plan", "#E3EADC", b)
# A week of lectures, one of them moving to a free slot
b = ""
N = "#2F4A7A"
fill = {(0,0):N,(1,0):"#8FA6D0",(3,0):"#5C78AE",(4,0):"#C3CFE8",(0,1):"#C3CFE8",(2,1):N,(3,1):"#8FA6D0",(1,2):"#5C78AE",(2,2):"#C3CFE8",(4,2):N,(0,3):"#8FA6D0",(2,3):"#5C78AE",(4,3):"#8FA6D0"}
for c in range(5):
    for r in range(4):
        x, y = 236 + c * 150, 156 + r * 126
        b += rr(x, y, 128, 104, 12, fill=fill.get((c, r), "#F2F5FB"))
b += rr(536, 408, 128, 104, 12, fill="#E3E8F5", stroke=N, stroke_width=4, stroke_dasharray="10 9")
b += f'<g transform="rotate(5 760 340)">' + rr(690, 286, 140, 114, 13, fill="#E9A84C") + rr(712, 312, 74, 11, 5, fill=INK) + rr(712, 336, 48, 9, 4, fill=INK, opacity=.5) + '</g>'
art("timetable", "#E3E8F5", b)
# Half drawn by hand, half read by a machine
L = 'fill="none" stroke="#F3EEE6" stroke-linecap="round" stroke-linejoin="round"'
b = f'<path {L} stroke-width="7" d="M600 128C490 126 424 206 430 330c4 92 30 164 74 214 34 40 66 58 96 58"/><path {L} stroke-width="3" opacity=".55" d="M588 118C470 122 410 214 420 334c6 98 34 166 78 218 30 36 62 56 96 60M604 140c-96 2-158 74-154 188 2 80 26 150 66 198"/>'
b += f'<path {L} stroke-width="6" d="M470 326c18-16 52-18 74-4M484 352c14-14 40-14 52 2-14 12-38 12-52-2zM600 330c-6 44-14 72-26 96 6 12 16 16 26 16M540 500c22-10 40-10 60-6"/><path {L} stroke-width="4" opacity=".7" d="M436 300c-6-90 30-168 110-196M448 262c10-60 44-112 104-140M470 232c20-50 60-86 124-96M548 514c18 8 34 10 52 10M446 420c6 34 18 66 36 92M462 408c6 30 16 56 32 80"/>'
pts = [(600,128),(690,150),(748,214),(770,330),(758,430),(716,520),(660,580),(600,602),(656,322),(692,310),(730,324),(692,354),(600,330),(626,426),(600,442),(600,494),(660,500),(600,524),(690,430)]
edges = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(0,12),(12,8),(8,9),(9,10),(10,11),(11,8),(12,13),(13,14),(14,15),(15,16),(16,17),(17,7),(1,9),(2,10),(3,10),(11,18),(18,4),(13,18),(18,16),(16,5),(1,12),(8,13),(17,6),(16,6),(9,2)]
b += "".join(f'<path d="M{pts[i][0]} {pts[i][1]}L{pts[j][0]} {pts[j][1]}" stroke="#E07A5F" stroke-width="2.5" opacity=".75"/>' for i, j in edges)
b += "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#E07A5F"/>' for x, y in pts)
b += f'<path {L} stroke-width="6" d="M360 160V92h68M840 160V92h-68M360 576v68h68M840 576v68h-68"/>'
art("sketch", "#2A2B31", f'<g transform="translate(600 400) scale(.84) translate(-600 -368)">{b}</g>')
# Neutral stack for new projects
b = "".join(f'<path d="M600 {y}l330 165-330 165-330-165z" fill="{c}" opacity=".94"/>' for y, c in ((330, "#A88FC9"), (240, "#CFC3E4"), (150, WHITE)))
art("layers", BEIGE, b)

(root / "templates/components/monogram.html").write_text(f'<svg class="monogram" viewBox="0 0 42 40" aria-hidden="true" focusable="false"><path d="{MONO}" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
(root / "static/img/favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{P}"/>{mono(6.5, 7, 1.18, IVORY, 4)}</svg>')


# TruePick's user flow, redrawn as vector from the published case study for the hero and process
PL = "#583C55"
W, H = 664, 1310
hg = instantiateVariableFont(TTFont(root / "static/fonts/hanken-grotesk-latin-wght-normal.woff2"), {"wght": 640})
def label(t, cx, y, size, fill):
    gs, cmap, k = hg.getGlyphSet(), hg.getBestCmap(), size / hg["head"].unitsPerEm
    x = cx - sum(gs[cmap[ord(c)]].width for c in t) * k / 2; d = ""
    for c in t:
        g = gs[cmap[ord(c)]]; pen = SVGPathPen(gs, lambda v: f"{v:.1f}"); g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); d += pen.getCommands(); x += g.width * k
    return f'<path fill="{fill}" d="{d}"/>'
nodes = [("Open app", "end"), ("Search or browse", "io"), ("Product listing", "box"), ("Product information", "box"), ("Need a size?", "ask"), ("Compare products", "box"), ("Before you buy", "box"), ("Ready to buy?", "ask"), ("Purchase decision", "end")]
body, y, cx = "", 66, 250
for i, (t, kind) in enumerate(nodes):
    h = 132 if kind == "ask" else 84
    if i: body += f'<path d="M{cx} {y-42}v36" stroke="{PL}" stroke-width="5" stroke-linecap="round"/><path d="M{cx-9} {y-14}l9 10 9-10" fill="none" stroke="{PL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "ask": body += f'<path d="M{cx} {y}l168 66-168 66-168-66z" fill="#E4D8EC" stroke="#A98BC0" stroke-width="4" stroke-linejoin="round"/>' + label(t, cx, y + 76, 28, PL)
    elif kind == "io": body += f'<path d="M{cx-130} {y}h290l-30 {h}h-290z" fill="#CBE7FB" stroke="#5DB4EA" stroke-width="4" stroke-linejoin="round"/>' + label(t, cx, y + 52, 28, PL)
    else: body += rr(cx - 160, y, 320, h, 42 if kind == "end" else 14, fill="#E3DFE6" if kind == "end" else PL) + label(t, cx, y + 52, 28, PL if kind == "end" else WHITE)
    if t == "Need a size?":
        body += f'<path d="M418 {y+66}h108v64" fill="none" stroke="{PL}" stroke-width="5" stroke-linecap="round"/>' + rr(436, y + 134, 184, 78, 14, fill="#C28B42") + label("Find your size", 528, y + 181, 25, WHITE) + f'<path d="M528 {y+214}v24a14 14 0 0 1-14 14H424" fill="none" stroke="{PL}" stroke-width="5" stroke-linecap="round"/>'
    y += h + 48
(root / "static/img/hero/flow.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg>')
