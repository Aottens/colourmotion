"""The umbrella website for colourmotion.nl (phase 7; direction B, the swatch book, owner 2026-12-19): static pages
into site/, built from the masters (run gen.py and wordmark.py first) and the brand book (book.py). site/img/ holds
the products' own screenshots, put there by hand; everything else in site/ is made here."""
import json, os, re, shutil, subprocess
from fontTools.ttLib import TTFont
import gen
from book import STEPS

ROOT, M = gen.ROOT, gen.OUT
OUT = os.path.join(ROOT, "site")
r = lambda f: open(os.path.join(M, f)).read().strip()
P, INK = gen.PAPER, gen.INK
GH = "https://github.com/Aottens/"
DL, MANUAL = GH + "CMDMX/releases/latest", "https://aottens.github.io/CMDMX/manual/"


def release():
    """CMDMX's latest release (version, MB) from GitHub at build time, so the site never names an old one."""
    try:
        j = json.loads(subprocess.run(["gh", "release", "view", "-R", "Aottens/CMDMX", "--json", "tagName,assets"],
                                      capture_output=True, text=True, timeout=30, check=True).stdout)
        dmg = next(a for a in j["assets"] if a["name"].endswith(".dmg"))
        return j["tagName"].lstrip("v"), round(dmg["size"] / 1e6)
    except Exception:  # no gh or no network: say less rather than something wrong
        return None, None


VER, MB = release()
VS = ".".join(VER.split(".")[:2]) if VER else ""
DLTXT = f"Download CMDMX {VS}".strip()
DLSTAT = f"Preview {VS} · macOS 14+" + (f" · {MB} MB" if MB else "") + " · not notarised yet"

# key, name, what it is, one sentence, status, (button text, url) first is the main one, picture alt, page text
APPS = [
    dict(k="cmdmx", n="CMDMX", w="the console", s=DLSTAT,
         t="Program a show once, then run it from a cue list, a MIDI controller, or both. Output at 40 Hz over Art-Net, sACN or USB.",
         a=[(DLTXT, DL), ("CMDMX manual", MANUAL)],
         alt="The CMDMX main screen: groups, colour palettes in LEE gels, keypad, playback faders and a cue list",
         feats=[("Output", "Art-Net, sACN and ENTTEC-Pro-compatible USB at 40 Hz. The engine runs as its own process: if the app hangs, the DMX keeps flowing."),
                ("Fixtures", "About 1800 types from the QLC+ library, GDTF import, a profile editor, and MVR plots in and out."),
                ("Programming", "A command line, wheels, palettes with LEE gels, fan and blind, and 100 steps of undo. It works the way people who learnt on a big desk expect."),
                ("Playback", "Cue lists with tracking, chases, masters, fader modes and move in dark."),
                ("Effects", "Shapes, step and pixel effects in layers, and zones that lay video, NDI and stills over the rig."),
                ("Control", "Any MIDI or OSC device by learning, motor faders, Stream Decks, a TouchOSC layout, and a phone for patching."),
                ("For the crew", "Easy mode for volunteers, a second Mac on the same console, and programming by asking Claude.")],
         get=("Under active development and not yet trusted for a full show: it has run a real 56-fixture rig, and the first Sunday service on it comes next. "
              "Needs macOS 14 or later, on Apple Silicon or Intel. It is not notarised yet: the first time, right-click the app and choose Open, or on macOS 15 and later use Open Anyway in Privacy & Security.")),
    dict(k="cmdmxviz", n="CMDMXVIZ", w="the rig in 3D", s="Preview, inside CMDMX",
         t="Every lamp lit by the DMX it gets from CMDMX. Bring the plot in as MVR; haze, gobos and trusses come with it.",
         a=[], alt="CMDMXVIZ: a stage under three trusses, its moving heads in warm white and amber, beams through haze",
         feats=[("Light from CMDMX", "Each lamp is drawn from the DMX it receives, so what you see is what the console sends."),
                ("The plot", "Fixtures, trusses and stage parts come in from an MVR file, in the places the plot gives them."),
                ("The room", "Haze, gobos and house light, so a cue can be judged before anyone is in the building.")],
         get="A preview that comes with CMDMX: there is nothing separate to download. Open CMDMX and its 3D view is there."),
    dict(k="cmverse", n="CMVERSE", w="the presentation app", s="In the making · no download yet",
         t="Songs and slides on every screen in the room, each in its own layout. One GO, and one key back from every mistake.",
         a=[("Follow CMVERSE on GitHub", GH + "CMVERSE")],
         alt="A sketch of the CMVERSE main window: a service order, the verses of a song, and what is on each screen",
         sketch=True,
         feats=[("Songs", "One database in your own OneDrive or Google Drive, found by any word."),
                ("Preparing", "At home, on a Mac or on Windows, from a Planning Center plan, with PowerPoint files."),
                ("Live", "One GO button, a clear per layer, Black and Logo, and one key back from every mistake."),
                ("Screens", "A layout per screen: a lower third for the stream, the next line for the stage, wide pictures."),
                ("Outputs", "Displays and NDI with transparency; later Blackmagic SDI with fill and key."),
                ("Light", "Every verse and chorus can send MIDI and OSC, to CMDMX or to any other desk.")],
         get="There is no program to download yet: the first song is on a screen, and the first service at its home venue comes when the three build phases are done. Mac first, Windows later."),
]
FACTS = [("0", f'DMX frames dropped when the console was killed mid-show: the engine runs on its own and holds the last good frame. <a href="{GH}CMDMX#status">Where this comes from</a>'),
         ("≈ 1800", "fixture types from the QLC+ library; GDTF and MVR plots in and out."),
         ("MIDI · OSC", "from any maker: a CMVERSE chorus can call a CMDMX cue.")]
H1 = "Three Mac apps for the light and the screens in a room."
LEDE = "A lighting console, a 3D view of the rig and a presentation app. Each does its whole job alone; together they know each other."
# ponytail: sample text until the owner writes their own (STATE.md)
MAKER = ("Made where it is used", "Colourmotion is built by someone who runs the light on Sunday mornings, tested on a real rig before it is called done. "
         f'The code is on <a href="{GH}CMDMX">GitHub</a>; every change starts as a written spec with numbered checks.')

FONTS = [("SchibstedGrotesk", "Schibsted Grotesk", "400 900", "OFL.txt"), ("FragmentMono-Regular", "Fragment Mono", "400", "FragmentMono-OFL.txt")]
FACE = "".join(f'@font-face{{font-family:"{n}";src:url(fonts/{f}.woff2) format("woff2");font-weight:{w};font-display:swap}}' for f, n, w, _ in FONTS)
CSS = FACE + f"""
:root{{color-scheme:light}}*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:{P};color:{INK};font:17px/1.55 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}}
a{{color:inherit}}a:focus-visible{{outline:3px solid {INK};outline-offset:3px;border-radius:2px}}
.w{{padding-inline:max(5vw,16px)}}.in{{max-width:1200px;margin:0 auto}}
nav .in{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 24px;padding-block:20px;font-size:15px;font-weight:600}}
nav .home svg{{height:32px;width:auto;display:block}}nav .sp{{flex:1}}nav a{{text-decoration:none}}nav a[aria-current]{{text-decoration:underline 2px;text-underline-offset:6px}}
h1{{font-weight:800;font-size:clamp(40px,6vw,64px);line-height:1.02;letter-spacing:-.01em;margin:0 0 20px}}
h2{{font-weight:800;font-size:clamp(28px,4vw,40px);line-height:1.05;margin:0 0 14px}}
h3{{font-weight:800;font-size:26px;margin:0 0 4px;letter-spacing:.02em}}h3 a{{text-decoration:none}}h3 a:hover{{text-decoration:underline}}
p{{margin:0 0 14px;max-width:62ch}}.lede{{font-size:20px;color:#55585b}}.mono{{font-family:"Fragment Mono",monospace;font-size:15px}}
.btn{{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:6px;border:1px solid {INK};font-weight:600;font-size:15px;margin:6px 10px 0 0;text-decoration:none}}
.btn.f{{background:{INK};color:{P}}}.btn:hover{{background:{INK};color:{P}}}
figure{{margin:0}}figure img{{display:block;width:100%;height:auto;border-radius:8px}}figcaption{{font:13px "Fragment Mono",monospace;margin-top:8px;color:#55585b}}
.hero .in{{display:grid;grid-template-columns:7fr 5fr;gap:48px;align-items:end;padding-top:32px}}.hero .t{{padding-bottom:48px}}
.hero .cards svg{{display:block;width:100%;height:auto;margin-bottom:-1px}}
.cues{{padding-block:16px 48px}}table{{width:100%;border-collapse:collapse;font-size:15px}}
th{{font:13px "Fragment Mono",monospace;color:#55585b;text-align:left;padding:8px 12px 8px 0;border-bottom:1px solid #d9d8d1;font-weight:400}}
td{{padding:16px 12px 16px 0;border-bottom:1px solid #d9d8d1;vertical-align:middle}}td.n{{font-family:"Fragment Mono",monospace;font-size:20px}}
td svg{{width:44px;height:44px;display:block}}td b{{font-size:20px;letter-spacing:.02em}}td .q{{color:#55585b}}td .btn{{margin:0;white-space:nowrap}}
.band .in{{display:grid;grid-template-columns:5fr 7fr;gap:48px;align-items:center;padding-block:64px}}
.gel{{font-family:"Fragment Mono",monospace;font-size:clamp(64px,9vw,96px);line-height:1;margin-bottom:18px}}.band .ic svg{{width:56px;height:56px;display:block;margin:0 0 8px -7px}}
.facts .in{{display:grid;grid-template-columns:7fr 5fr;gap:24px 48px;padding-block:64px 32px}}.facts .in>div{{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:baseline}}
.facts .in>div:first-child{{grid-row:span 2;display:block}}.facts b{{font:26px "Fragment Mono",monospace;white-space:nowrap}}.facts p{{margin:0}}
.facts .in>div:first-child b{{font-size:clamp(80px,12vw,120px);line-height:1;display:block;margin-bottom:12px}}.facts .in>div:first-child p{{font-size:20px}}
.maker .in{{display:grid;grid-template-columns:5fr 7fr;gap:48px;padding-block:32px 72px}}
.feats .in{{padding-block:64px}}dl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:28px 48px;margin:0}}dt{{font-weight:800;font-size:20px}}dd{{margin:4px 0 0;max-width:52ch}}
.get .in{{padding-block:8px 72px;display:grid;grid-template-columns:5fr 7fr;gap:48px}}
footer{{background:{INK};color:{P}}}footer .in{{display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;padding-block:36px;font-size:15px}}
footer svg{{width:40px;height:40px;display:block}}footer .sp{{flex:1}}footer nav{{display:flex;flex-wrap:wrap;gap:8px 20px}}footer a{{text-decoration:none}}footer a:hover{{text-decoration:underline}}
footer a:focus-visible{{outline-color:{P}}}
@media(max-width:760px){{nav .sp{{flex-basis:100%}}
 .hero .in,.band .in,.maker .in,.get .in,.facts .in{{grid-template-columns:1fr;gap:28px}}.hero .t{{padding-bottom:0}}.hero .cards{{max-width:340px}}
 .facts .in>div:first-child{{grid-row:auto}}.band .in{{padding-block:48px}}
 thead{{display:none}}tr{{display:grid;grid-template-columns:auto auto 1fr;gap:6px 14px;padding-block:16px;border-bottom:1px solid #d9d8d1;align-items:center}}
 td{{padding:0;border:0}}td:nth-child(n+4){{grid-column:1/-1}}td .btn{{white-space:normal}}}}
"""

IMG = lambda a, cls="": (f'<figure{cls}><img src="img/{a["k"]}.jpg" alt="{a["alt"]}" loading="lazy">'
                         + ("<figcaption>A sketch: there is no program to download yet.</figcaption>" if a.get("sketch") else "") + "</figure>")
GO = lambda a: f'<a class="btn" href="{a["a"][0][1]}">{a["a"][0][0]}</a>' if a["a"] else '<span class="mono">with CMDMX</span>'
BTNS = lambda a: ("".join(f'<a class="btn{" f" if i == 0 else ""}" href="{u}">{t}</a>' for i, (t, u) in enumerate(a["a"]))
                  or '<p class="mono">Comes with CMDMX: no separate download.</p>')


def page(fn, title, desc, body, cur=None):
    nav = "".join(f'<a href="{a["k"]}.html"{" aria-current=page" if a["k"] == cur else ""}>{a["n"]}</a>' for a in APPS)
    foot = "".join(f'<a href="{a["k"]}.html">{a["n"]}</a>' for a in APPS) + f'<a href="brand.html">Brand book</a><a href="{GH}">GitHub</a>'
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/SchibstedGrotesk.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style></head><body>
<nav class="w" aria-label="Main"><div class="in"><a class="home" href="index.html" aria-label="Colourmotion, home">{r("lockup-colourmotion.svg")}</a><span class="sp"></span>{nav}<a href="{GH}">GitHub</a></div></nav>
<main>{body}</main>
<footer class="w"><div class="in">{r("colourmotion-small-paper.svg")}<span><b>Colourmotion</b> · colourmotion.nl</span><span class="sp"></span><nav aria-label="Footer">{foot}</nav></div></footer>
</body></html>"""
    open(os.path.join(OUT, fn), "w").write(html)


def facts():
    return '<section class="facts w"><div class="in">' + "".join(f'<div><b>{n}</b><p>{t}</p></div>' for n, t in FACTS) + "</div></section>"


def home():
    rows = "".join(
        f'<tr><td class="n">{i}</td><td>{r(a["k"] + ".svg")}</td><td><b><a href="{a["k"]}.html">{a["n"]}</a></b><br><span class="mono q">{gel} · {a["w"]}</span></td>'
        f'<td>{a["t"]}</td><td class="mono">{a["s"]}</td><td>{GO(a)}</td></tr>'
        for i, (a, gel) in enumerate(zip(APPS, GELS), 1))
    bands = "".join(
        f'<section class="band w" style="background:{STEPS[a["k"]][0]}"><div class="in"><div><div class="gel">{gel}</div><span class="ic">{r(a["k"] + ".svg")}</span>'
        f'<h3><a href="{a["k"]}.html">{a["n"]}</a></h3><div class="mono">{a["w"]} · {a["s"]}</div><p style="margin-top:12px">{a["t"]}</p>{BTNS(a)}'
        f'<p style="margin-top:14px"><a href="{a["k"]}.html">More about {a["n"]}</a></p></div>{IMG(a)}</div></section>'
        for a, gel in zip(APPS, GELS))
    body = (f'<header class="hero w"><div class="in"><div class="t"><h1>{H1}</h1><p class="lede">{LEDE}</p>'
            f'<a class="btn f" href="{DL}">Download CMDMX</a><a class="btn" href="{GH}">The code on GitHub</a></div>'
            f'<div class="cards" role="img" aria-label="The three cards: CMDMX in L115, CMDMXVIZ in L132, CMVERSE in L128">{r("colourmotion.svg")}</div></div></header>'
            f'<section class="cues w" aria-label="The apps and where they stand"><div class="in"><table><thead><tr><th>Cue</th><th></th><th>App</th><th>Does</th><th>Status</th><th></th></tr></thead><tbody>{rows}</tbody></table></div></section>'
            f'{bands}{facts()}<section class="maker w"><div class="in"><h2>{MAKER[0]}</h2><p>{MAKER[1]}</p></div></section>')
    page("index.html", "Colourmotion: CMDMX, CMDMXVIZ and CMVERSE", "Colourmotion makes three Mac apps for light and pictures in a room: "
         "CMDMX, a lighting console; CMDMXVIZ, its 3D view of the rig; CMVERSE, a presentation app.", body)


def app(a, gel):
    tint = STEPS[a["k"]][0]
    feats = "".join(f"<div><dt>{d}</dt><dd>{t}</dd></div>" for d, t in a["feats"])
    body = (f'<header class="band w" style="background:{tint}"><div class="in"><div><div class="gel">{gel}</div><span class="ic">{r(a["k"] + ".svg")}</span>'
            f'<h1 style="font-size:clamp(36px,5vw,52px);margin-bottom:6px">{a["n"]}</h1><div class="mono">{a["w"]} · {a["s"]}</div>'
            f'<p class="lede" style="margin-top:14px;color:{INK}">{a["t"]}</p>{BTNS(a)}</div>{IMG(a)}</div></header>'
            f'<section class="feats w"><div class="in"><h2>What it does</h2><dl>{feats}</dl></div></section>'
            f'<section class="get w"><div class="in"><h2>Where it stands</h2><div><p>{a["get"]}</p>{BTNS(a)}'
            f'<p style="margin-top:14px"><a href="{GH}{"CMDMX" if a["k"] != "cmverse" else "CMVERSE"}">The code on GitHub</a></p></div></div></section>')
    page(a["k"] + ".html", f'{a["n"]}, {a["w"]} · Colourmotion', f'{a["n"]} by Colourmotion, {a["w"]}: {a["t"]}', body, a["k"])


GELS = ["L115", "L132", "L128"]

if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "fonts"), exist_ok=True)
    for fn, _, _, lic in FONTS:  # served from the site itself: no page loads a font service
        f = TTFont(os.path.join(ROOT, "fonts", fn + ".ttf"), recalcTimestamp=False)
        f.flavor = "woff2"  # needs brotli
        f.save(os.path.join(OUT, "fonts", fn + ".woff2"))
        shutil.copy(os.path.join(ROOT, "fonts", lic), os.path.join(OUT, "fonts", lic))
    shutil.copy(os.path.join(M, "colourmotion-small.svg"), os.path.join(OUT, "favicon.svg"))
    book, n = re.subn(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?rel="stylesheet">', f"<style>{FACE}</style>",
                      open(os.path.join(ROOT, "index.html")).read(), flags=re.S)
    assert n == 1, "the book's font link changed"
    open(os.path.join(OUT, "brand.html"), "w").write(book)
    home()
    for a, gel in zip(APPS, GELS):
        app(a, gel)
    pages = [p for p in os.listdir(OUT) if p.endswith(".html")]
    for p in pages:  # every local link points at a file that exists
        for l in re.findall(r'(?:href|src)="([^":#]+)"', open(os.path.join(OUT, p)).read()):
            assert os.path.exists(os.path.join(OUT, l)), f"{p}: {l}"
    assert len(pages) == 5, pages
    assert not [p for p in pages if "googleapis" in open(os.path.join(OUT, p)).read()], "a page loads a font service"
    print("ok site/", sorted(pages), "CMDMX", VER or "release unknown")
