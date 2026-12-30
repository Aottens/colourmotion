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
COFFEE = '<a href="https://ko-fi.com/colourmotion">Buy me a coffee</a>'  # a plain link: no Ko-fi widget or script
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
DLSTAT = f"Preview {VS} · macOS 14+" + (f" · {MB} MB" if MB else "")

# key, name, what it is, home sentence (plain words), page sentence, status, (button text, url) first is the main one,
# picture alt, page text; "needs" is the what-you-need block, "cap" the caption of a picture that is not the real thing,
# "more" extra pictures on the page (file, alt, caption), "repo" the GitHub repository
APPS = [
    dict(k="cmdmx", n="CMDMX", w="the light console", s=DLSTAT,
         p="Set up the lights once, then run the evening from a list of looks or a few big buttons.",
         t="Program a show once, then run it from a cue list, a MIDI controller, or both. Output at 40 Hz over Art-Net, sACN or USB.",
         a=[(DLTXT, DL), ("CMDMX manual", MANUAL)],
         alt="The CMDMX main screen: groups, colour palettes in LEE gels, keypad, playback faders and a cue list",
         lead=("Easy mode, for whoever is on the desk",
               "Not everyone who runs the lights is a lighting operator. Whoever knows the rig prepares a screen of a few large buttons: "
               "the looks of the evening, Go for the cue list, perhaps a master and blackout. Whoever takes over sees only those buttons, "
               f'with nothing to break, on the Mac or in a browser on an iPad. <a href="{MANUAL}easy.html">Easy mode in the manual</a>'),
         feats=[("Output", "Art-Net, sACN and ENTTEC-Pro-compatible USB at 40 Hz. The engine runs as its own process: if the app hangs, the DMX keeps flowing and the lamps stay as they were."),
                ("Fixtures", "About 1800 types from the QLC+ library, GDTF import, a profile editor, and MVR plots in and out."),
                ("Programming", "A command line, wheels, palettes with LEE gels, fan and blind, and 100 steps of undo. It works the way people who learnt on a big desk expect."),
                ("Playback", "Cue lists with tracking, chases, masters, fader modes and move in dark."),
                ("Effects", "Shapes, step and pixel effects in layers, and zones that lay video, NDI and stills over the rig."),
                ("Control", "Any MIDI or OSC device by learning, motor faders, Stream Decks, a TouchOSC layout, and a phone for patching."),
                ("For the crew", "A second Mac on the same console, and, if you want it, programming by asking an assistant (see below).")],
         needs=[("A Mac", "macOS 14 or later, Apple Silicon or Intel. Windows follows later."),
                ("A way to the lamps", "An ENTTEC-Pro-compatible USB interface, or an Art-Net or sACN node on the network. "
                 "Every universe you patch goes out on Art-Net and sACN; a USB interface carries one universe each."),
                ("Nothing else", "No account and no internet connection for the console itself."),
                ("Asking an assistant (optional)", "Claude Desktop or Claude Code on the same Mac, and so a Claude account. It sends the same commands "
                 "the console does, and Undo takes back what you do not want.")],
         get=("A preview, built in the open. It has run a real rig of 56 lamps, and a full show on it is next: until then, keep the desk you have at hand.")),
    dict(k="cmdmxviz", n="CMDMXVIZ", w="the rig in 3D", s="Preview, inside CMDMX",
         p="See the light on a 3D model of the stage before anyone is in the building.",
         t="Every lamp lit by the DMX it gets from CMDMX. Bring the plot in as MVR; haze, gobos and trusses come with it.",
         a=[], alt="CMDMXVIZ: a stage under three trusses, its moving heads in warm white and amber, beams through haze",
         feats=[("Light from CMDMX", "Each lamp is drawn from the DMX it receives, so what you see is what the console sends."),
                ("The plot", "Fixtures, trusses and stage parts come in from an MVR file, in the places the plot gives them."),
                ("The room", "Haze, gobos and house light, so a cue can be judged before anyone is in the building.")],
         get="A preview that comes with CMDMX: there is nothing separate to download. Open CMDMX and its 3D view is there."),
    dict(k="cmverse", n="CMVERSE", w="the presentation app", s="Coming · no download yet",
         p="Coming: songs and slides on every screen in the room.",
         t="Songs and slides on every screen in the room, each in its own layout. One GO, and one key back from every mistake.",
         a=[("Follow CMVERSE on GitHub", GH + "CMVERSE")],
         alt="A sketch of the CMVERSE main window: a service order, the verses of a song, and what is on each screen",
         cap="A sketch: there is no program to download yet.", repo="CMVERSE",
         feats=[("Songs", "One database in your own OneDrive or Google Drive, found by any word."),
                ("Preparing", "At home, from a Planning Center plan, with PowerPoint files."),
                ("Live", "One GO button, a clear per layer, Black and Logo, and one key back from every mistake."),
                ("Screens", "A layout per screen: a lower third for the stream, the next line for the stage, wide pictures."),
                ("Outputs", "Displays and NDI with transparency; later Blackmagic SDI with fill and key."),
                ("Light", "Every verse and chorus can send MIDI and OSC, to CMDMX or to any other desk.")],
         get="There is no program to download yet. It already puts a first song on a screen; the first real use follows when it is finished. "
             "It comes for the Mac first; a Windows version follows later."),
    dict(k="cmgrip", n="CMGRIP", w="the camera motion system", s="Being built",
         p="A motorised head for the camera you already have, and a panel to drive it. A slider comes later.",
         t="A motorised head turns and tilts the camera you already have. A desk panel drives it, by joystick or from presets. A slider comes later.",
         a=[("Follow CMGRIP on GitHub", GH + "CMGRIP")],
         alt="The CMGRIP Head: a round black base with a white line, an arm, and a camera on a tilting disc at its side",
         cap="CMGRIP Head, drawn from its 3D design. Not a photo.", repo="CMGRIP",
         more=[("cmgrip-panel", "The CMGRIP Panel: a screen with the names of four heads, four white head keys, eight preset keys, a joystick and a red STOP key",
                "CMGRIP Panel, drawn from its 3D design. Not a photo.")],
         feats=[("CMGRIP Head", "Pan and tilt by motor, on a round base with the camera on an arm. A zoom motor follows. "
                 "Each head keeps its own sixteen presets, so every panel finds the same ones."),
                ("CMGRIP Panel", "Pan, tilt and zoom on one joystick, a key for each camera, up to eight heads. STOP stops them all."),
                ("CMGRIP Slider", "Will carry the head along a rail. Its design starts after the head and the panel."),
                ("On the network", "Head and panel will talk OSC over a cable or WiFi. Bitfocus Companion can send the same messages.")],
         get="The head is being printed and assembled, and has not moved yet. First comes its firmware, then the zoom motor, "
             "the panel and the slider. There is nothing to order yet."),
]
FACTS = [("Stays on", f'If the app hangs or crashes, the light stays as it was: the part that talks to the lamps runs on its own. '
                      f'In a test, quitting the app by force mid-show, not one signal to the lamps was lost. <a href="{GH}CMDMX#status">How that was tested</a>'),
         ("≈ 1800", "kinds of lamp it already knows, from the free QLC+ library; more can be added."),
         ("Together", "Coming with CMVERSE: a song that starts a light cue in CMDMX. Each will also work with other makers' gear.")]
H1 = "A lighting console, with the stage in 3D."
LEDE = "For anyone who runs light, on any stage. On the Mac now, on Windows later. A presentation app and a camera motion system are on the way."
READY = "A preview: it has run a real rig, not yet a full show, so keep the desk you have at hand for now."
EASY = ("Easy for whoever is on the desk",
        "The person who knows the rig prepares a screen of a few large buttons in CMDMX. Whoever takes the desk sees only those, "
        f'and nothing else of the console, on the Mac or on an iPad. <a href="cmdmx.html">Easy mode in CMDMX</a>')
# ponytail: sample text until the owner writes their own (STATE.md)
MAKER = ("Made where it is used", "Colourmotion is built by someone who runs light, tested on a real rig. "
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
td svg{{width:44px;height:44px;display:block}}td b{{font-size:20px;letter-spacing:.02em}}.q{{color:#55585b}}td .btn{{margin:0;white-space:nowrap}}
.band .in{{display:grid;grid-template-columns:5fr 7fr;gap:48px;align-items:center;padding-block:64px}}
.gel{{font:13px "Fragment Mono",monospace;color:#55585b;margin-bottom:10px}}.band .ic svg{{width:56px;height:56px;display:block;margin:0 0 8px -7px}}
.facts .in{{display:grid;grid-template-columns:7fr 5fr;gap:24px 48px;padding-block:64px 32px}}.facts .in>div{{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:baseline}}
.facts .in>div:first-child{{grid-row:span 2;display:block}}.facts b{{font:26px "Fragment Mono",monospace;white-space:nowrap}}.facts p{{margin:0}}
.facts .in>div:first-child b{{font-size:clamp(48px,8vw,88px);line-height:1;display:block;margin-bottom:12px}}.facts .in>div:first-child p{{font-size:20px}}
.maker .in{{display:grid;grid-template-columns:5fr 7fr;gap:48px;padding-block:32px 72px}}
.feats .in{{padding-block:64px}}dl{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:28px 48px;margin:0}}dt{{font-weight:800;font-size:20px}}dd{{margin:4px 0 0;max-width:52ch}}
.more{{display:grid;grid-template-columns:7fr 5fr;gap:28px 48px;align-items:start}}.more dl{{grid-template-columns:1fr;gap:20px}}.more figure+figure{{margin-top:28px}}
.get .in{{padding-block:8px 72px;display:grid;grid-template-columns:5fr 7fr;gap:48px}}
footer{{background:{INK};color:{P}}}footer .in{{display:flex;flex-wrap:wrap;gap:16px 28px;align-items:center;padding-block:36px;font-size:15px}}
footer svg{{width:40px;height:40px;display:block}}footer .sp{{flex:1}}footer nav{{display:flex;flex-wrap:wrap;gap:8px 20px}}footer a{{text-decoration:none}}footer a:hover{{text-decoration:underline}}
footer a:focus-visible{{outline-color:{P}}}
@media(max-width:760px){{nav .sp{{flex-basis:100%}}nav .in{{column-gap:14px;font-size:14px}}
 nav .home{{order:-2}}nav .home~a:last-child{{order:-1;margin-left:auto}}
 .hero .in,.band .in,.maker .in,.get .in,.facts .in,.more{{grid-template-columns:1fr;gap:28px}}.hero .t{{padding-bottom:0}}.hero .cards{{max-width:340px}}
 .facts .in>div:first-child{{grid-row:auto}}.band .in{{padding-block:48px}}
 thead{{display:none}}tr{{display:grid;grid-template-columns:auto auto 1fr;gap:6px 14px;padding-block:16px;border-bottom:1px solid #d9d8d1;align-items:center}}
 td{{padding:0;border:0}}td:nth-child(n+4){{grid-column:1/-1}}td .btn{{white-space:normal}}}}
"""

FIG = lambda f, alt, cap: (f'<figure><a href="img/{f}.jpg"><img src="img/{f}.jpg" alt="{alt}" loading="lazy"></a>'
                           + (f"<figcaption>{cap}</figcaption>" if cap else "") + "</figure>")
IMG = lambda a: FIG(a["k"], a["alt"], a.get("cap"))
CARDS = "The four cards: CMDMX in green, CMDMXVIZ in blue, CMVERSE in pink, CMGRIP in ochre"
GO = lambda a: f'<a class="btn" href="{a["a"][0][1]}">{a["a"][0][0]}</a>' if a["a"] else '<span class="mono">with CMDMX</span>'
BTNS = lambda a: ("".join(f'<a class="btn{" f" if i == 0 else ""}" href="{u}">{t}</a>' for i, (t, u) in enumerate(a["a"]))
                  or '<p class="mono">Comes with CMDMX: no separate download.</p>')


def page(fn, title, desc, body, cur=None):
    nav = "".join(f'<a href="{a["k"]}.html"{" aria-current=page" if a["k"] == cur else ""}>{a["n"]}</a>' for a in APPS)
    foot = "".join(f'<a href="{a["k"]}.html">{a["n"]}</a>' for a in APPS) + f'<a href="brand.html">Brand book</a><a href="{GH}">GitHub</a>{COFFEE}'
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
        f'<tr><td class="n">{i}</td><td>{r(a["k"] + ".svg")}</td><td><b><a href="{a["k"]}.html">{a["n"]}</a></b><br><span class="mono q">{a["w"]}</span></td>'
        f'<td>{a["p"]}</td><td class="mono">{a["s"]}</td><td>{GO(a)}</td></tr>'
        for i, a in enumerate(APPS, 1))
    bands = "".join(
        f'<section class="band w" style="background:{STEPS[a["k"]][0]}"><div class="in"><div><span class="ic">{r(a["k"] + ".svg")}</span>'
        f'<h3><a href="{a["k"]}.html">{a["n"]}</a></h3><div class="mono">{a["w"]} · {a["s"]}</div><div style="margin-top:6px">{BTNS(a)}</div>'
        f'<p style="margin-top:14px"><a href="{a["k"]}.html">More about {a["n"]}</a></p></div>{IMG(a)}</div></section>'
        for a in APPS)
    body = (f'<header class="hero w"><div class="in"><div class="t"><h1>{H1}</h1><p class="lede">{LEDE}</p>'
            f'<a class="btn f" href="{DL}">{DLTXT}</a><a class="btn" href="{GH}">The code on GitHub</a><p class="mono q" style="margin-top:12px">{DLSTAT}</p><p>{READY}</p></div>'
            f'<div class="cards" role="img" aria-label="{CARDS}">{r("colourmotion.svg")}</div></div></header>'
            f'<section class="cues w" aria-label="The products and where they stand"><div class="in"><table><thead><tr><th>Cue</th><th></th><th>Name</th><th>Does</th><th>Status</th><th></th></tr></thead><tbody>{rows}</tbody></table></div></section>'
            f'{bands}<section class="maker w" style="padding-top:64px"><div class="in"><h2>{EASY[0]}</h2><p>{EASY[1]}</p></div></section>{facts()}<section class="maker w"><div class="in"><h2>{MAKER[0]}</h2><p>{MAKER[1]}</p></div></section>')
    page("index.html", "Colourmotion: CMDMX, CMDMXVIZ, CMVERSE and CMGRIP", "Colourmotion makes CMDMX, a lighting console (Mac now, Windows later), with CMDMXVIZ, "
         "its 3D view of the stage. On the way: CMVERSE, a presentation app, and CMGRIP, a camera motion system.", body)


DL_ = lambda xs: "".join(f"<div><dt>{d}</dt><dd>{t}</dd></div>" for d, t in xs)


def app(a, gel):
    tint = STEPS[a["k"]][0]
    feats = f'<dl>{DL_(a["feats"])}</dl>'
    if "more" in a:
        feats = f'<div class="more"><div>{"".join(FIG(*m) for m in a["more"])}</div>{feats}</div>'
    body = (f'<header class="band w" style="background:{tint}"><div class="in"><div><div class="gel">Gel {gel}</div><span class="ic">{r(a["k"] + ".svg")}</span>'
            f'<h1 style="font-size:clamp(36px,5vw,52px);margin-bottom:6px">{a["n"]}</h1><div class="mono">{a["w"]} · {a["s"]}</div>'
            f'<p class="lede" style="margin-top:14px;color:{INK}">{a["t"]}</p>{BTNS(a)}</div>{IMG(a)}</div></header>'
            + f'<section class="feats w"><div class="in"><h2>What it does</h2>{feats}</div></section>'
            + (f'<section class="maker w" style="padding-top:0"><div class="in"><h2>{a["lead"][0]}</h2><p>{a["lead"][1]}</p></div></section>' if "lead" in a else "")
            + (f'<section class="feats w"><div class="in"><h2>What you need</h2><dl>{DL_(a["needs"])}</dl></div></section>' if "needs" in a else "")
            + f'<section class="get w"><div class="in"><h2>Where it stands</h2><div><p>{a["get"]}</p>{BTNS(a)}'
            f'<p style="margin-top:14px"><a href="{GH}{a.get("repo", "CMDMX")}">The code on GitHub</a></p></div></div></section>')
    page(a["k"] + ".html", f'{a["n"]}, {a["w"]} · Colourmotion', f'{a["n"]} by Colourmotion, {a["w"]}: {a["t"]}', body, a["k"])


GELS = ["L115", "L132", "L128", "L101"]

# The holding page for colourmotion.nl until the site is ready (owner, 2026-12-20): one page, few words, its own
# folder so it can be served alone.
PH = os.path.join(ROOT, "placeholder")
PH_H1 = "Stand by."
PH_P = ("New tools for light, pictures and camera moves are being built in the open. "
        "CMDMX, the lighting console for the Mac, is the first to ship.")
PH_ROWS = [("cmdmx", "lighting console"), ("cmdmxviz", "3D visualiser in CMDMX"), ("cmverse", "presentation app"),
           ("cmgrip", "camera motion system")]
PH_CSS = FACE + f"""
:root{{color-scheme:light}}*{{box-sizing:border-box;min-width:0}}
body{{margin:0;min-height:100svh;display:flex;flex-direction:column;background:{P};color:{INK};font:17px/1.55 "Schibsted Grotesk",system-ui,sans-serif}}
a{{color:inherit}}a:focus-visible{{outline:3px solid {INK};outline-offset:3px;border-radius:2px}}
.w{{padding-inline:max(5vw,16px)}}.in{{max-width:1200px;margin:0 auto}}
header .in{{padding-block:24px}}header svg{{height:32px;width:auto;display:block}}
main{{flex:1;display:flex;align-items:center}}main .in{{width:100%;display:grid;grid-template-columns:6fr 6fr;gap:48px;align-items:center;padding-block:40px 64px}}
h1{{font-weight:800;font-size:clamp(56px,10vw,128px);line-height:.95;letter-spacing:-.02em;margin:0 0 24px}}
p{{margin:0 0 14px;max-width:46ch;font-size:20px}}.mono{{font:15px "Fragment Mono",monospace;color:#55585b}}
.btn{{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:6px;border:1px solid {INK};font-weight:600;font-size:15px;margin:10px 10px 0 0;text-decoration:none}}
.btn.f{{background:{INK};color:{P}}}.btn:hover{{background:{INK};color:{P}}}
.mark svg{{display:block;width:100%;height:auto}}
.apps{{display:grid;grid-template-columns:repeat(4,1fr)}}.apps>div{{display:flex;align-items:center;gap:14px;padding:22px max(2.5vw,16px)}}
.apps b{{font-size:20px;letter-spacing:.02em;display:block}}.apps .mono{{color:{INK}}}
footer .in{{display:flex;flex-wrap:wrap;gap:8px 24px;padding-block:20px}}footer a{{text-decoration:none}}footer a:hover{{text-decoration:underline}}
@media(max-width:760px){{main .in{{grid-template-columns:1fr;gap:32px;padding-top:8px}}.mark{{order:-1;max-width:320px}}.apps{{grid-template-columns:1fr}}}}
"""


def placeholder():
    os.makedirs(os.path.join(PH, "fonts"), exist_ok=True)
    for fn, _, _, lic in FONTS:
        shutil.copy(os.path.join(OUT, "fonts", fn + ".woff2"), os.path.join(PH, "fonts"))
        shutil.copy(os.path.join(ROOT, "fonts", lic), os.path.join(PH, "fonts", lic))
    shutil.copy(os.path.join(M, "colourmotion-small.svg"), os.path.join(PH, "favicon.svg"))
    apps = "".join(f'<div style="background:{STEPS[k][0]}"><span><b>{a["n"]}</b><span class="mono">{w}</span></span></div>'
                   for (k, w), a in zip(PH_ROWS, APPS))
    open(os.path.join(PH, "index.html"), "w").write(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Colourmotion</title><meta name="description" content="Colourmotion makes the lighting console CMDMX for the Mac, its 3D visualiser CMDMXVIZ, the presentation app CMVERSE and the camera motion system CMGRIP. The full site follows.">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="preload" href="fonts/SchibstedGrotesk.woff2" as="font" type="font/woff2" crossorigin>
<style>{PH_CSS}</style></head><body>
<header class="w"><div class="in">{r("lockup-colourmotion.svg").replace("<svg ", '<svg role="img" aria-label="Colourmotion" ', 1)}</div></header>
<main class="w"><div class="in"><div><h1>{PH_H1}</h1><p>{PH_P}</p>
<a class="btn f" href="{GH}">Follow the build on GitHub</a><a class="btn" href="{DL}">Download CMDMX</a><p class="mono" style="margin-top:14px">macOS 14 or later</p></div>
<div class="mark" role="img" aria-label="{CARDS}">{r("colourmotion.svg")}</div></div></main>
<section class="apps" aria-label="The products">{apps}</section>
<footer class="w"><div class="in mono"><span>colourmotion.nl</span>{COFFEE}</div></footer>
</body></html>""")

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
    assert len(pages) == len(APPS) + 2, pages
    assert not [p for p in pages if "googleapis" in open(os.path.join(OUT, p)).read()], "a page loads a font service"
    placeholder()
    for l in re.findall(r'(?:href|src)="([^":#]+)"', open(os.path.join(PH, "index.html")).read()):
        assert os.path.exists(os.path.join(PH, l)), f"placeholder: {l}"
    print("ok site/", sorted(pages), "and placeholder/, CMDMX", VER or "release unknown")
