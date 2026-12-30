"""The brand book (IDEA-88, phase 6) as one HTML page, built from the masters in masters/ (run gen.py and wordmark.py first) into index.html."""
import os
import gen

O = gen.OUT
r = lambda f: open(os.path.join(O, f)).read()
P, INK, DK = gen.PAPER, gen.INK, "#24282b"
APPS = [("cmdmx", "CMDMX", "L115 Peacock Blue", "the console"), ("cmdmxviz", "CMDMXVIZ", "L132 Medium Blue", "the visualiser"),
        ("cmverse", "CMVERSE", "L128 Bright Pink", "the presentation app"),
        ("cmgrip", "CMGRIP", "L101 Yellow", "the camera motion system")]
# from a LEE xy: the hue in linear sRGB (negatives clipped), chroma to the edge of sRGB, at most 0.06 / 0.16 / 0.12
# tint (areas behind ink), gel (marks, fills with ink labels), deep (fills behind paper text); OKLCH L 0.93 / 0.6 / 0.35
STEPS = {"cmdmx": ("#c2f5e0", "#039773", "#014634"), "cmdmxviz": ("#d4ebff", "#0287d1", "#003e64"),
         "cmverse": ("#ffdfe2", "#cd4f68", "#6a142a"), "cmgrip": ("#ffe3bd", "#aa7403", "#503401")}
TD = {"cmdmx": (16.0, 9.5), "cmdmxviz": (15.7, 9.8), "cmverse": (15.5, 10.5), "cmgrip": (15.6, 10.0)}  # tint on ink, deep on paper
CR = {"cmdmx": (3.24, 5.21, 4.02), "cmdmxviz": (3.41, 4.95, 3.81), "cmverse": (3.74, 4.51, 3.48), "cmgrip": (3.53, 4.78, 3.69)}  # on paper, ink, dark


def svg32(body, bg=None, size=None):
    wh = f' width="{size}" height="{size}"' if size else ""
    b = f'<rect width="32" height="32" fill="{bg}"/>' if bg else ""
    return f'<svg viewBox="0 0 32 32"{wh} xmlns="http://www.w3.org/2000/svg">{b}{body}</svg>'


def grid():
    s = "".join(f'<line x1="{i}" y1="0" x2="{i}" y2="32" stroke="#9a9a94" stroke-width="{.08 if i % 4 == 0 else .03}"/>'
                f'<line x1="0" y1="{i}" x2="32" y2="{i}" stroke="#9a9a94" stroke-width="{.08 if i % 4 == 0 else .03}"/>' for i in range(33))
    clear = '<rect x="4" y="0" width="24" height="32" fill="none" stroke="#0e0e10" stroke-width=".12" stroke-dasharray=".5 .5"/>'
    return s + clear


def mark(app, fill, rivet=True):
    return f'<g fill="{fill}">{gen.card_path(app, rivet)}</g>'


def dont(title, body):
    return f'<figure class="dont">{svg32(body, P)}<figcaption><b>Not:</b> {title}</figcaption></figure>'


DONTS = [
    ("a colour that is not a LEE gel", mark("cmdmx", "#7a3cff")),
    ("stretched or squashed", f'<g transform="translate(-8 0) scale(1.5 1)">{mark("cmdmxviz", "#0287d1")}</g>'),
    ("turned", f'<g transform="rotate(15 16 16)">{mark("cmverse", "#cd4f68")}</g>'),
    ("as an outline", f'<g fill="none" stroke="{INK}" stroke-width=".6">{gen.card_path("cmdmx", True)}</g>'),
    ("with a shadow, glow or gloss", f'<rect x="9" y="5.5" width="16" height="24" rx="2" fill="#000" opacity=".25"/>{mark("cmdmxviz", "#0287d1")}'),
    ("two gels in one card", f'<clipPath id="h"><rect x="8" y="4" width="8" height="24"/></clipPath>{mark("cmverse", "#039773")}<g clip-path="url(#h)">{mark("cmverse", "#cd4f68")}</g>'),
    ("letters in the cut", f'{mark("cmdmxviz", "#0287d1")}<text x="16" y="17.5" font-size="9" font-weight="800" text-anchor="middle" fill="{INK}" font-family="Schibsted Grotesk">V</text>'),
    ("the cuts filled in white", f'<rect x="8" y="4" width="16" height="24" rx="2" fill="#039773"/><rect x="11" y="10" width="4" height="16" fill="#fff"/><rect x="17" y="10" width="4" height="16" fill="#fff"/>'),
]

CSS = f"""
:root{{color-scheme:light}}*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:{P};color:{INK};font:17px/1.6 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}}
header,section{{padding:clamp(28px,5vw,64px) max(5vw,16px)}}section{{border-top:1px solid #d9d8d1}}
.in{{max-width:1080px;margin:0 auto}}h1{{font-weight:800;font-size:clamp(40px,7vw,76px);line-height:1;margin:0 0 16px;letter-spacing:-.01em}}
h2{{font-weight:800;font-size:clamp(28px,4vw,40px);line-height:1.05;margin:0 0 12px}}h3{{font-weight:600;font-size:20px;margin:26px 0 8px}}
p,li{{max-width:68ch}}.lede{{font-size:20px;color:#55585b}}.mono,code,td.n{{font-family:"Fragment Mono",monospace;font-size:.92em}}
.num{{font-family:"Fragment Mono",monospace;color:#55585b;font-size:15px;margin-bottom:6px}}
.row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:14px}}
.tile{{border-radius:6px;padding:16px}}.tile svg{{display:block;width:100%;height:auto}}
.lk{{border-radius:6px;padding:20px 22px;margin-bottom:10px}}.lk svg{{display:block;height:clamp(60px,9vw,104px);width:auto;max-width:100%}}
.two{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(20px,4vw,48px);align-items:start}}@media(max-width:760px){{.two{{grid-template-columns:1fr}}}}
table{{border-collapse:collapse;width:100%;font-size:15px}}th,td{{text-align:left;padding:9px 12px 9px 0;border-bottom:1px solid #d9d8d1;vertical-align:top}}
.scroll{{overflow-x:auto}}.chip{{display:inline-block;width:2.6em;height:1.6em;border-radius:3px;vertical-align:middle;border:1px solid rgba(0,0,0,.08)}}
.sizes{{display:flex;flex-wrap:wrap;gap:18px;align-items:flex-end;padding:16px;border-radius:6px;border:1px solid #d9d8d1}}.sizes small{{display:block;font-size:13px;color:#55585b}}
.dont{{margin:0}}.dont svg{{display:block;width:100%;height:auto;border-radius:4px;border:1px solid #d9d8d1}}.dont figcaption{{font-size:14px;margin-top:6px}}
.icon{{border-radius:22%;display:block;width:100%;border:1px solid #d9d8d1}}.dg{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:14px}}
.spec{{border-left:3px solid #d9d8d1;padding-left:16px;margin:14px 0}}
.say{{display:grid;grid-template-columns:1fr 1fr;gap:10px;font-size:15px}}.say div{{padding:12px 14px;border-radius:6px}}.say div{{background:#e6e4dc}}.say b{{display:block;font-size:13px}}
@media(max-width:600px){{.say{{grid-template-columns:1fr}}}}
button{{font:inherit;font-size:15px;min-height:44px;padding:0 16px;border-radius:6px;border:1px solid {INK};background:transparent;color:{INK};cursor:pointer}}
button:focus-visible{{outline:3px solid {INK};outline-offset:3px}}
.stage{{position:relative;height:200px;max-width:420px;border-radius:6px;background:{P};border:1px solid #d9d8d1;overflow:hidden}}
.stage div{{position:absolute;top:30px;width:96px;height:144px;border-radius:12px;mix-blend-mode:multiply}}
"""


def page():
    fam = "".join(f'<div class="tile" style="background:{P}">{r(f"{a}.svg")}</div>' for a, *_ in APPS) + \
          f'<div class="tile" style="background:{P}">{r("colourmotion-small.svg")}</div>'
    famd = "".join(f'<div class="tile" style="background:{DK}">{r(f"{a}-paper.svg")}</div>' for a, *_ in APPS) + \
           f'<div class="tile" style="background:{DK}">{r("colourmotion-small-paper.svg")}</div>'
    sizes = lambda bg, suf: f'<div class="sizes" style="background:{bg}">' + "".join(
        f'<span>{svg32(mark(a, (P if suf else STEPS[a][1]) if True else "", px >= 32), None, px)}</span>' for a, *_ in APPS for px in (64, 32, 16)) + \
        f'<span>{svg32(f"<g fill=\"{P if suf else INK}\">{gen.card_path("colourmotion-small", False)}</g>", None, 16)}</span></div>'
    colour_rows = "".join(
        f'<tr><td><b>{w}</b><br><span class="mono">{n}</span></td>'
        f'<td><span class="chip" style="background:{STEPS[a][0]}"></span> <code>{STEPS[a][0]}</code></td>'
        f'<td><span class="chip" style="background:{STEPS[a][1]}"></span> <code>{STEPS[a][1]}</code></td>'
        f'<td><span class="chip" style="background:{STEPS[a][2]}"></span> <code>{STEPS[a][2]}</code></td>'
        f'<td class="n">{CR[a][0]} · {CR[a][1]} · {CR[a][2]}</td><td class="n">{TD[a][0]} · {TD[a][1]}</td></tr>' for a, w, n, _ in APPS)
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Colourmotion brand book</title>
<meta name="claude:search" content="Brand book of Colourmotion, its apps CMDMX, CMDMXVIZ and CMVERSE, and its camera motion system CMGRIP: the gel-book marks, lockups, LEE gel colours, type, app icons, motion, voice and what not to do.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;800&family=Fragment+Mono&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="in"><div class="num">Brand book · draft 2 · December 2026</div><h1>Colourmotion</h1>
<p class="lede">Tools for light, pictures and cameras in a room: a console, a visualiser and a presentation app, on the Mac first, and a motion system for cameras. Their marks come from the swatch book every lighting person keeps in a pocket: one LEE gel per product, cut where it does its work.</p>
<div class="lk" style="background:{P};padding-left:0">{r("lockup-colourmotion.svg")}</div></div></header>

<section><div class="in"><div class="num">01</div><h2>The marks</h2>
<p>Each product is one gel swatch with one cut. The cut says what it does: two faders at a level, a lens, the picture now and the next one, the angle a camera turns through. The gel is the second signal, never the only one: in one colour the four still differ.</p>
<p>CMGRIP is a system of devices with one mark. The devices are named after it in plain words: CMGRIP Head, CMGRIP Panel, CMGRIP Slider. They get no card, gel or lockup of their own.</p>
<div class="row">{fam}</div><div class="row" style="margin-top:14px">{famd}</div>
<div class="two" style="margin-top:28px"><div>{svg32(grid() + mark("cmdmx", STEPS["cmdmx"][1]), P)}<p class="mono" style="font-size:13px">32 grid · card 16 × 24 at (8, 4), r 2 · dashed: clear space</p></div>
<div><h3>Construction</h3><ul>
<li>A 32 grid in even units, so every edge lands on a whole pixel at 16, 32 and 64 px; use those sizes where you can.</li>
<li>The card is 16 × 24 at (8, 4) with corner radius 2. The rivet hole, Ø 2 at (11, 6), hangs it on its pin.</li>
<li>CMDMX: two slots 4 × 16 at (10, 10) and (18, 10), knobs 4 × 2 at (10, 16) and (18, 20).<br>CMDMXVIZ: a lens Ø 12 at (16, 14).<br>CMVERSE: the picture 12 × 6 at (10, 8), the next one 6 × 4 at (10, 16).<br>CMGRIP: a quarter disc, radius 12, centre (10, 22), the arc up and to the right.</li>
<li>Cuts are holes: whatever is behind the mark shows through.</li>
<li>Clear space: 4 units on every side of the card, a quarter of its width. Nothing enters it.</li></ul>
<h3>Sizes</h3><ul>
<li>Sizes count the 32-grid square, not the card. Its edges sit on even units: whole pixels at every multiple of 16 px. The rivet's top and bottom sit on odd units: sharp at multiples of 32 px, half a pixel soft at 48 px, which is accepted. From 32 px with the rivet; at 24 px it is 1.5 px across and drops. Smallest: 16 px.</li>
<li>Colourmotion from 48 px is the four cards in a row, 2 units apart. Below 48 px it is the blank card in ink with its own maker hole, Ø 4 at (12, 8): at 16 px each product has a cut and no hole, the maker a hole and no cut.</li></ul></div></div>
<h3>At size</h3>{sizes(P, "")}<div style="height:10px"></div>{sizes(DK, "p")}</div></section>

<section><div class="in"><div class="num">02</div><h2>Lockups</h2>
<p>The name sits 6 units from the card: capitals 9 high, then 3.5 of space, then "by Colourmotion" 4.5 high; the block runs from 7.5 to 24.5 and centres on the card. Around a lockup the clear space is 4 units, as around the mark. Names are Schibsted Grotesk 800, tracked +2 % and kerned from the font; the byline and Colourmotion are 600. The letters are the typeface as it is: the mark carries the identity.</p>
{''.join(f'<div class="lk" style="background:{P};border:1px solid #d9d8d1">{r(f"lockup-{a}.svg")}</div>' for a, *_ in APPS)}
{''.join(f'<div class="lk" style="background:{DK}">{r(f"lockup-{a}-paper.svg")}</div>' for a, *_ in APPS[:1])}
<h3>Short lockup</h3><p>The byline is 4.5/32 of the lockup's height: 6.75 px at 48 px, too small below that. Below 48 px high use the short lockup, the name alone centred on the card; the card keeps the mark's rule (rivet from 32 px).</p>
<div class="lk" style="background:{P};border:1px solid #d9d8d1;display:flex;gap:28px;flex-wrap:wrap;align-items:center">{''.join(f'<span style="height:24px;display:block">{r(f"lockup-{a}-short-16.svg").replace("<svg ", "<svg style=height:24px;width:auto;display:block ")}</span>' for a, *_ in APPS)}</div>
</div></section>

<section><div class="in"><div class="num">03</div><h2>Colour</h2>
<p>Every colour is a LEE gel: its hue is the filter's chromaticity on a 3200 K lamp (from CMDMX's own gel library), its lightness set for use. Each gel has three steps. Light-table white and ink are the ground; a dark ground is for screens that live in dark rooms.</p>
<div class="scroll"><table><thead><tr><th>Gel</th><th>Tint · areas behind ink text</th><th>Gel · marks, fills with ink labels</th><th>Deep · fills behind white text</th><th>Gel on white · ink · dark</th><th>Tint on ink · deep on white</th></tr></thead><tbody>{colour_rows}</tbody></table></div>
<div class="row" style="margin-top:18px">
<div class="tile" style="background:{P};border:1px solid #d9d8d1"><b>Light-table white</b><br><code>{P}</code> ≈ RAL 9016<br>ink on it 16.9 : 1</div>
<div class="tile" style="background:{INK};color:{P}"><b>Ink</b><br><code>{INK}</code> ≈ RAL 9005</div>
<div class="tile" style="background:{DK};color:{P}"><b>Dark ground</b><br><code>{DK}</code> ≈ RAL 7021<br>white on it 13.0 : 1</div>
<div class="tile" style="background:{P};border:1px solid #d9d8d1;color:#55585b"><b>Quiet text</b><br><code>#55585b</code> on white 6.3 : 1<br><code>#b4b0a8</code> on dark 6.9 : 1</div></div>
<h3>Rules</h3><ul>
<li>A gel is a fill with a label, never the colour of text. Labels on a gel are ink (L128 is the tightest at 4.5 : 1).</li>
<li>In a product view (an app's window, its icon, its page) at most two gels; the Colourmotion mark, its pages and this book show all four.</li>
<li>Where two gels overlap, they multiply, as stacked filters do. Never a gradient between them.</li>
<li>One product, one gel: CMDMX L115, CMDMXVIZ L132, CMVERSE L128, CMGRIP L101 for all its devices. A page about one product uses its gel and nothing else. Call a colour by its gel number; LEE's names (Peacock Blue reads green-teal on screen, Yellow reads ochre) are the filters' names, not descriptions.</li>
<li>A mark sits on light-table white, ink or the dark ground. On a photo or a colour, put it on a plate of one of those, with its clear space.</li>
<li>Warnings, errors and selection in the apps use the platform's system colours; the brand has no red of its own.</li></ul>
</div></section>

<section><div class="in"><div class="num">04</div><h2>Type</h2>
<div class="two"><div><div class="spec" style="font-weight:800;font-size:clamp(40px,6vw,64px);line-height:1">Go</div><p class="mono">Schibsted Grotesk 800 · titles and names</p>
<div class="spec" style="font-weight:600;font-size:26px">Fade the front wash</div><p class="mono">Schibsted Grotesk 600 · headings, buttons</p>
<div class="spec" style="font-size:17px">The console keeps running when a cable comes loose: it holds the last good frame and says so.</div><p class="mono">Schibsted Grotesk 400 · body, 17 px, 68 characters a line</p></div>
<div><div class="spec mono" style="font-size:22px">Cue 12.5 · 3.0 s · L115 · 85 %</div><p class="mono">Fragment Mono · numbers: cues, times, gels, levels</p>
<p>Both typefaces are under the SIL Open Font License. Sizes step 13 · 15 · 17 · 20 · 26 · 40 · 64. Words in the apps stay in the system font (SF), a chosen exception: native Mac controls follow the platform. The brand type is for the website, print and the apps' About windows; the brand repository carries both font files, as the licence allows, and the website serves them itself, so nothing depends on a font service.</p></div></div>
</div></section>

<section><div class="in"><div class="num">05</div><h2>App icons</h2>
<p>The icon is the mark on light-table white, flat: a background and one shape, so the same SVG makes today's <code>.icns</code> (<code>iconutil</code>, part of macOS) and a layered <code>.icon</code> later. macOS lays its own shape, glass and shadow over it; nothing of that is drawn in. CMGRIP has no app: its square is for a profile picture or a page icon.</p>
<div class="row">{''.join(f'<div class="tile" style="padding:0">{r(f"{a}-icon.svg").replace("<svg ", "<svg class=icon ")}</div>' for a, *_ in APPS)}</div>
</div></section>

<section><div class="in"><div class="num">06</div><h2>Motion</h2>
<p>One movement: a gel slides over another and the overlap changes with it, linear in level as a console fade is, 400 to 800 ms. No bounce, no spin, nothing that flashes more than three times a second. With reduced motion the still mark stays.</p>
<div class="stage" aria-hidden="true"><div id="g1" style="left:60px;background:#0287d1"></div><div id="g2" style="left:250px;background:#cd4f68"></div></div>
<p style="margin-top:10px"><button id="play">Play the fade</button></p></div></section>

<section><div class="in"><div class="num">07</div><h2>Voice</h2>
<p>Plain, precise, a little playful. Say what happens, with the number in it; the light is the show, not the words.</p>
<div class="say"><div><b>Say</b>Go fades cue 12 in 3 seconds.</div><div><b>Not</b>Unleash stunning lighting effects!</div>
<div><b>Say</b>The Eurolite stopped answering. Output holds the last frame.</div><div><b>Not</b>Oops! Something went wrong.</div>
<div><b>Say</b>L115 on the front wash.</div><div><b>Not</b>A vibrant teal vibe for your stage.</div>
<div><b>Say</b>Cue 7 is empty. Light it, or let it rest.</div><div><b>Not</b>Let's make some magic happen ✨</div></div></div></section>

<section><div class="in"><div class="num">08</div><h2>Not like this</h2><div class="dg">{''.join(dont(t, b) for t, b in DONTS)}</div></div></section>

<section><div class="in"><div class="num">09</div><h2>Files</h2>
<p>Each mark comes in colour, ink and white (<code>-ink</code>, <code>-paper</code>), with a 16 px cut without rivet (<code>-16</code>); lockups long and short; an icon SVG and <code>.icns</code> per product. Everything is built by <code>build.sh</code> from the numbers on this page, so a change happens in one place.</p></div></section>
<script>
document.getElementById('play').onclick=()=>{{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
document.getElementById('g2').animate([{{transform:'none'}},{{transform:'translateX(-130px)',offset:.35}},{{transform:'translateX(-130px)',offset:.65}},{{transform:'none'}}],{{duration:2400,easing:'linear'}})}};
</script></body></html>"""
    open(os.path.join(gen.ROOT, "index.html"), "w").write(html)


if __name__ == "__main__":
    page()
    import re
    t = open(os.path.join(gen.ROOT, "index.html")).read()
    assert t.count("<section") == 9 and "{" not in re.sub(r"<style>.*?</style>|<script>.*?</script>", "", t, flags=re.S), "unfilled template"
    print("ok index.html", len(t) // 1024, "KiB")
