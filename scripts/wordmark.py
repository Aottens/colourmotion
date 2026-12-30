"""Wordmarks and lockups as paths (IDEA-88, phase 5): Schibsted Grotesk set at a fixed weight, kerned from GPOS.
Run with a Python that has fontTools: python3 scripts/wordmark.py fonts/SchibstedGrotesk.ttf"""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import gen  # the marks: card_path, GEL, PAPER, INK, OUT

TRACK = 0.02  # em; a bold grotesk in caps wants a little air at small sizes


def load(path, wght):
    return instantiateVariableFont(TTFont(path), {"wght": wght})


def kern_table(font):
    """First-glyph -> {second-glyph or class: advance} from GPOS pair lookups (formats 1 and 2)."""
    pairs = {}
    for lk in font["GPOS"].table.LookupList.Lookup:
        subs = [s.ExtSubTable if lk.LookupType == 9 else s for s in lk.SubTable]
        for st in subs:
            if getattr(st, "LookupType", lk.LookupType) != 2:
                continue
            cov = st.Coverage.glyphs
            if st.Format == 1:
                for g, ps in zip(cov, st.PairSet):
                    for r in ps.PairValueRecord:
                        v = getattr(r.Value1, "XAdvance", 0) if r.Value1 else 0
                        pairs.setdefault((g, r.SecondGlyph), v)
            else:
                c1, c2 = st.ClassDef1.classDefs, st.ClassDef2.classDefs
                for g in cov:
                    rec = st.Class1Record[c1.get(g, 0)]
                    for g2, k in c2.items():
                        v = rec.Class2Record[k].Value1
                        v = getattr(v, "XAdvance", 0) if v else 0
                        if v:
                            pairs.setdefault((g, g2), v)
    return pairs


def setline(font, text, cap, x, baseline, track=TRACK):
    """Return (svg path d, width) for text at the given cap height, left edge x, baseline y (y down)."""
    cmap, gs, hmtx = font.getBestCmap(), font.getGlyphSet(), font["hmtx"]
    s = cap / font["OS/2"].sCapHeight
    kern = kern_table(font)
    names = [cmap[ord(c)] for c in text]
    pen, cx = SVGPathPen(gs, ntos=lambda v: f"{v:.3f}".rstrip("0").rstrip(".")), 0.0
    em = font["head"].unitsPerEm
    for i, n in enumerate(names):
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, x + cx * s, baseline)))
        cx += hmtx[n][0] + (kern.get((n, names[i + 1]), 0) if i + 1 < len(names) else 0) + track * em
    return pen.getCommands(), (cx - track * em) * s


def lockup(name, mark_body, bold, light, word, ink, byline=True):
    """Mark (card 16 x 24 at 8,4) left, a gap of 6, then the name (cap 9, baseline 16.5), a gap of 3.5 and
    'by Colourmotion' (cap 4.5, baseline 24.5): the block runs 7.5 to 24.5, centred on the card (4 to 28).
    Without the byline (below 32 px high) the name centres on the card."""
    d1, w1 = setline(bold, word, 9, 30, 16.5 if byline else 20.5)
    d2, w2 = setline(light, "by Colourmotion", 4.5, 30, 24.5, 0.01) if byline else ("", 0)
    w = 30 + max(w1, w2) + 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="4 0 {w-4:.2f} 32">{mark_body}'
            f'<path fill="{ink}" d="{d1}"/>' + (f'<path fill="{ink}" d="{d2}"/>' if byline else "") + '</svg>\n')


def main(ttf):
    bold, light = load(ttf, 800), load(ttf, 600)
    out = gen.OUT
    words = {"cmdmx": "CMDMX", "cmdmxviz": "CMDMXVIZ", "cmverse": "CMVERSE", "cmgrip": "CMGRIP"}
    for app, word in words.items():
        d, w = setline(bold, word, 10, 0, 10)
        for suf, ink in (("", gen.INK), ("-paper", gen.PAPER)):
            open(os.path.join(out, f"wordmark-{app}{suf}.svg"), "w").write(
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} 10"><path fill="{ink}" d="{d}"/></svg>\n')
            mark = f'<g fill="{gen.GEL[app]}">{gen.card_path(app, True)}</g>'
            open(os.path.join(out, f"lockup-{app}{suf}.svg"), "w").write(lockup(app, mark, bold, light, word, ink))
            open(os.path.join(out, f"lockup-{app}-short{suf}.svg"), "w").write(lockup(app, mark, bold, light, word, ink, False))
            mark16 = f'<g fill="{gen.GEL[app]}">{gen.card_path(app, False)}</g>'  # below 32 px high: no rivet
            open(os.path.join(out, f"lockup-{app}-short-16{suf}.svg"), "w").write(lockup(app, mark16, bold, light, word, ink, False))
    # the maker: the cards, then Colourmotion at the cards' height, 6 units from the last one
    x = 12 + 18 * len(gen.GEL)
    d, w = setline(light, "Colourmotion", 9, 0, 9)
    for suf, ink in (("", gen.INK), ("-paper", gen.PAPER)):
        open(os.path.join(out, f"wordmark-colourmotion{suf}.svg"), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -0.5 {w:.2f} 12"><path fill="{ink}" d="{d}"/></svg>\n')
        cards = "".join(f'<g fill="{gen.GEL[a]}">{gen.card_path(a, True, i*18)}</g>' for i, a in enumerate(gen.GEL))
        dd, ww = setline(light, "Colourmotion", 9, x, 20.5)
        open(os.path.join(out, f"lockup-colourmotion{suf}.svg"), "w").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="4 0 {x+ww:.2f} 32">{cards}<path fill="{ink}" d="{dd}"/></svg>\n')


if __name__ == "__main__":
    main(sys.argv[1])
    import xml.etree.ElementTree as ET
    fs = [f for f in os.listdir(gen.OUT) if f.startswith(("wordmark-", "lockup-"))]
    for f in fs:
        assert "<path" in open(os.path.join(gen.OUT, f)).read(), f
        ET.parse(os.path.join(gen.OUT, f))
    assert len(fs) == 8 * len(gen.GEL) + 4, len(fs)
    print("ok", len(fs), "wordmarks and lockups")


def page():
    """Review page: lockups and wordmarks on light and dark, large and small."""
    r = lambda f: open(os.path.join(gen.OUT, f)).read()
    apps = ["cmdmx", "cmdmxviz", "cmverse", "cmgrip", "colourmotion"]
    rows = lambda suf, bg: "".join(f'<div class="lk" style="background:{bg}">{r(f"lockup-{a}{suf}.svg")}</div>' for a in apps)
    small = lambda suf, bg: f'<div class="sm" style="background:{bg}">' + "".join(
        f'<span style="height:{h}px">{r(f"lockup-{a}{k}{suf}.svg")}</span>' for a in apps[:-1] for h, k in ((32, "-short"), (20, "-short-16"))) + "</div>"
    html = f"""<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gelboek woordmerken, ronde 2</title><style>body{{margin:0;background:{gen.PAPER};color:{gen.INK};font:16px/1.55 system-ui,sans-serif}}
main{{max-width:1000px;margin:0 auto;padding:clamp(24px,4vw,48px) max(5vw,16px)}}h1{{font-size:clamp(28px,5vw,44px);line-height:1.05;margin:0 0 12px}}
h2{{font-size:22px;margin:32px 0 8px}}p{{max-width:68ch}}.lk{{padding:18px 20px;border-radius:6px;margin-bottom:8px}}.lk svg{{height:clamp(64px,10vw,110px);width:auto;max-width:100%;display:block}}
.sm{{display:flex;flex-wrap:wrap;gap:22px;align-items:center;padding:16px;border-radius:6px;margin-bottom:8px}}.sm span{{display:block}}.sm svg{{height:100%;width:auto;display:block}}</style></head><body><main>
<h1>Woordmerken en lockups</h1><p>De app-namen in Schibsted Grotesk 800 als paden, gespatieerd met 2 % van de em en gekernd uit het lettertype zelf; "by Colourmotion" in 600. Tussen kaart en naam 6 eenheden; naam (hoofdletters 9 hoog), 3,5 ruimte en regel (4,5) staan samen precies midden naast de kaart. Colourmotion volgt dezelfde regels, in 600 en in gewone kast: de maker, geen product. Een bewuste keuze: de letters zijn het lettertype zoals het is, gezet en gekernd; het teken draagt de identiteit, de letters doen niets eigens.</p>
<h2>Licht</h2>{rows("", gen.PAPER)}<h2>Donker</h2>{rows("-paper", "#24282b")}
<h2>Kort: 32 en 20 px hoog</h2>{small("", gen.PAPER)}{small("-paper", "#24282b")}
<p>De regel is 4,5/32 van de hoogte: op 48 px 6,75 px, daaronder te klein. Onder 48 px hoog dus de korte lockup, alleen de naam; de kaart volgt de regel van het teken (klinknagel vanaf 32 px).</p></main></body></html>"""
    open(os.path.join(gen.OUT, "wordmarks.html"), "w").write(html)


page()
