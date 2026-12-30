"""Masters for the gel-book marks (IDEA-88, brief 12/12.1): SVG on a 32 grid, cuts as real holes (even-odd)."""
import os, subprocess, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "masters")
PAPER, INK = "#f1f0ea", "#0e0e10"
GEL = {"cmdmx": "#039773", "cmdmxviz": "#0287d1", "cmverse": "#cd4f68", "cmgrip": "#aa7403"}
CARD = (8, 4, 16, 24, 2)
RIVET = (11, 6, 1)
HOLES = {  # rects (x, y, w, h), circles (cx, cy, r) and quarter discs (cx, cy, r), the arc up and to the right
    "cmdmx": [("r", 10, 10, 4, 6), ("r", 10, 18, 4, 8), ("r", 18, 10, 4, 10), ("r", 18, 22, 4, 4)],
    "cmdmxviz": [("c", 16, 14, 6)],
    "cmverse": [("r", 10, 8, 12, 6), ("r", 10, 16, 6, 4)],
    "cmgrip": [("q", 10, 22, 12)],
    "colourmotion-small": [("c", 12, 8, 2)],
}
# B: every cut inside one field, 12 x 12 at (10, 10), centred on the card
HOLES_B = {
    "cmdmx": [("r", 10, 10, 4, 4), ("r", 10, 16, 4, 6), ("r", 18, 10, 4, 8), ("r", 18, 20, 4, 2)],
    "cmdmxviz": [("c", 16, 16, 6)],
    "cmverse": [("r", 10, 10, 12, 6), ("r", 10, 18, 6, 4)],
    "colourmotion-small": HOLES["colourmotion-small"],
}


def rrect(x, y, w, h, r):
    return (f"M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}"
            f"H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z")


def hole(s):
    if s[0] == "c":
        _, cx, cy, r = s
        return f"M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
    if s[0] == "q":
        _, cx, cy, r = s
        return f"M{cx} {cy}V{cy-r}A{r} {r} 0 0 1 {cx+r} {cy}Z"
    _, x, y, w, h = s
    return f"M{x} {y}h{w}v{h}h{-w}Z"


def card_path(name, rivet, dx=0, holes_set=None):
    holes = (holes_set or HOLES)[name] + ([("c",) + RIVET] if rivet and name != "colourmotion-small" else [])
    d = rrect(*CARD) + "".join(hole(h) for h in holes)
    return f'<path transform="translate({dx} 0)" fill-rule="evenodd" d="{d}"/>' if dx else f'<path fill-rule="evenodd" d="{d}"/>'


def svg(body, fill, vb="0 0 32 32", bg=None):
    b = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{b}<g fill="{fill}">{body}</g></svg>\n'


def write(name, text):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(text)


def avatar(cards):
    """The maker's profile picture (Ko-fi): the cards on paper, small enough to survive a round crop."""
    w, side = 18 * len(GEL) - 2, 96
    assert (w**2 + 24**2) ** 0.5 + 8 <= side, "the cards and their clear space must fit the circle"
    body = f'<g transform="translate({(side-w)/2-8:g} {side/2-16:g})">{cards}</g>'
    src = os.path.join(OUT, "colourmotion-avatar.svg")
    write("colourmotion-avatar.svg", svg(body, "none", f"0 0 {side} {side}", PAPER))
    subprocess.run(["qlmanage", "-t", "-s", "1024", "-o", OUT, src], check=True, capture_output=True)
    os.rename(src + ".png", os.path.join(OUT, "colourmotion-avatar-1024.png"))


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    for app, col in GEL.items():
        for rivet, suf in ((True, ""), (False, "-16")):  # the rivet drops below 32 px
            write(f"{app}{suf}.svg", svg(card_path(app, rivet), col))
            write(f"{app}{suf}-ink.svg", svg(card_path(app, rivet), INK))
            write(f"{app}{suf}-paper.svg", svg(card_path(app, rivet), PAPER))
        write(f"{app}-icon.svg", svg(card_path(app, True), col, bg=PAPER))  # flat: background plus one shape
    write("colourmotion-small.svg", svg(card_path("colourmotion-small", False), INK))
    write("colourmotion-small-paper.svg", svg(card_path("colourmotion-small", False), PAPER))
    # the maker mark from 48 px: the cards side by side, 2 units apart
    vb = f"8 4 {18*len(GEL)-2} 24"
    row = lambda fills: "".join(f'<g fill="{f}">{card_path(a, True, i*18)}</g>' for i, (a, f) in enumerate(fills))
    write("colourmotion.svg", svg(row([(a, GEL[a]) for a in GEL]), "none", vb))
    write("colourmotion-ink.svg", svg(row([(a, INK) for a in GEL]), "none", vb))
    write("colourmotion-paper.svg", svg(row([(a, PAPER) for a in GEL]), "none", vb))
    avatar(row([(a, GEL[a]) for a in GEL]))
    # .icns from the icon SVG: Quick Look renders 1024, sips scales, iconutil packs
    for app in GEL:
        src = os.path.join(OUT, f"{app}-icon.svg")
        subprocess.run(["qlmanage", "-t", "-s", "1024", "-o", OUT, src], check=True, capture_output=True)
        png = src + ".png"
        iset = os.path.join(OUT, f"{app}.iconset")
        os.makedirs(iset)
        for s in (16, 32, 128, 256, 512):
            for k, px in ((1, s), (2, s * 2)):
                n = f"icon_{s}x{s}{'@2x' if k == 2 else ''}.png"
                subprocess.run(["sips", "-z", str(px), str(px), png, "--out", os.path.join(iset, n)], check=True, capture_output=True)
        subprocess.run(["iconutil", "-c", "icns", iset, "-o", os.path.join(OUT, f"{app}.icns")], check=True)
        shutil.rmtree(iset)
        os.rename(png, os.path.join(OUT, f"{app}-icon-1024.png"))


def page():
    """A review page with both cut sets inline, light and dark, large, 32 and 16 px."""
    apps = [a for a in GEL if a in HOLES_B]  # the round of December 19, before CMGRIP
    def fam(hs, ground, mono, size=None):
        wh = f' width="{size}" height="{size}"' if size else ''
        return "".join(f'<svg viewBox="0 0 32 32"{wh}><rect width="32" height="32" fill="{ground}"/>'
                       f'<g fill="{(PAPER if ground != PAPER else INK) if mono else GEL[a]}">{card_path(a, size is None or size >= 32, 0, hs)}</g></svg>' for a in apps)
    def block(title, hs, note):
        return (f'<section><h2>{title}</h2><p>{note}</p><div class="big">{fam(hs, PAPER, False)}</div>'
                f'<div class="big">{fam(hs, "#24282b", True)}</div>'
                f'<div class="plate">{fam(hs, PAPER, False, 32)}{fam(hs, PAPER, False, 16)}{fam(hs, PAPER, True, 32)}{fam(hs, PAPER, True, 16)}</div></section>')
    maker = open(os.path.join(OUT, "colourmotion.svg")).read()
    small = open(os.path.join(OUT, "colourmotion-small.svg")).read()
    html = f"""<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gelboek masters, ronde 2</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;800&display=swap" rel="stylesheet">
<style>body{{margin:0;background:{PAPER};color:{INK};font:16px/1.55 "Schibsted Grotesk",system-ui,sans-serif}}
main{{max-width:1000px;margin:0 auto;padding:clamp(24px,4vw,48px) max(5vw,16px)}}h1{{font-size:clamp(30px,5vw,46px);line-height:1.05;margin:0 0 12px}}
h2{{font-size:26px;margin:36px 0 6px}}p{{max-width:68ch}}.big{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}}
.big svg{{width:100%;height:auto;display:block;border-radius:4px}}.plate{{display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap;margin-top:10px;padding:12px;border:1px solid #d9d8d1;border-radius:6px}}
.maker{{display:grid;grid-template-columns:3fr 1fr;gap:16px;align-items:center;max-width:640px}}.maker svg{{width:100%;height:auto}}</style></head><body><main>
<h1>De masters, ronde 2</h1><p>De gekozen uitsneden als echte bestanden: gaten in de kaart (geen witte vlakken erop), op een raster van 32. Uit dezelfde SVG komt per app een <code>.icns</code>. Getest: of de uitsneden rustiger staan in één veld van 12 × 12 midden in de kaart (B). Dat is niet zo; A blijft.</p>
{block("A · Zoals gekozen: de masters", HOLES, "CMVERSE zit hoog in de kaart, CMDMX laag, het lensgat ertussen. Elk teken is apart in balans; naast elkaar springen de uitsneden iets op en neer.")}
{block("B · Eén veld van 12 × 12, afgewezen", HOLES_B, "De drie staan op één lijn, maar in 12 eenheden komen de faderknoppen dicht bij de uiteinden en leest CMDMX als 'i!'. Te hoge prijs.")}
<h2>Colourmotion</h2><p>Vanaf 48 px de kaarten naast elkaar; daaronder het lege staal.</p>
<div class="maker">{maker}{small}</div></main></body></html>"""
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(html)


if __name__ == "__main__":
    main()
    page()
    # self-check: every SVG parses, every icns exists and is not empty
    import xml.etree.ElementTree as ET
    for f in os.listdir(OUT):
        p = os.path.join(OUT, f)
        if f.endswith(".svg"):
            ET.parse(p)
        if f.endswith(".icns"):
            assert os.path.getsize(p) > 10000, f
    print("ok", len(os.listdir(OUT)), "files")
