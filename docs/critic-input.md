# Critic input

The only text an independent critic subagent sees for a design round: the field scan and the ban list from
`docs/research/brand-ecosystem.md`, never the reasoning behind a proposal. Hand it the options as pictures or SVG.

## 1. Field scan

What each brand shows on its home page today (seen, unless marked).

| Brand | Mark | Type | Colour and imagery | Family |
| --- | --- | --- | --- | --- |
| MA Lighting (grandMA3) | "MA" in white capitals on two square tiles, one red, one grey | Roboto, Roboto Condensed Light headings | White header, seasonal illustration hero; product shots further down | Monolithic: the MA prefix carries everything (read) |
| ETC (Eos) | "ETC" wordmark (not seen closely, a region dialog covered it) | Frutiger (CSS) | Orange buttons, dark blue hero with a product | Endorsed: Eos and others under ETC (read) |
| ChamSys (MagicQ) | Italic, slightly script-like "ChamSys" in navy | Exo, Heebo (CSS) | White header, dark photo hero of an operator at a desk, cyan accent words | Endorsed: each line its own blue/white mark (read) |
| Avolites (Titan) | Today an anniversary mark: red "AVO" over a gold "50" | Lato (CSS) | **Black site, red accents**, floating product renders, white outline buttons | Endorsed/monolithic hybrid; Titan, Prism, Synergy (read) |
| Obsidian (ONYX) | Wide, spaced capitals "OBSIDIAN" with geometric letters, "CONTROL SYSTEMS" small and spaced | Not checked | Dark topographic terrain, a glitch-animated numeral with RGB fringes | Monolithic: ONYX platform, NX hardware (read) |
| Lightkey | Bold capitals "LIGHTKEY" beside a pink-purple rounded app icon | Not checked | **Magenta and violet neon light-tunnel hero**, "Mac style" tagline, a MacBook screenshot | Single product |
| QLC+ | Yellow circle "Q" with a plus; a thin light "Q Light Controller +" | Not checked | Club photo with beams and an LED dot wall; buttons in blue, magenta, green, yellow | Single project |
| ProPresenter | Small orange bracket-like icon and the name in a geometric sans | Not checked | **Black site with an orange glow** rising from the bottom; "Present like a pro" | Endorsed: Renewed Vision, "Pro" + noun products (read) |
| FreeShow | Pink rounded-rectangle icon, "FreeShow" bold | Not checked | **Magenta buttons over a purple-tinted worship-band photo**; app screenshot | Single product |
| Resolume | White rounded block and a lower-case "resolume" in a rounded techno face | Not checked | **Magenta and violet concert beams with raised hands** | Endorsed pairs (Avenue, Arena, Wire; read) |
| Blackmagic Design | Wordmark with a column of small orange squares | Not checked | Dark nav, catalogue-like page, product heroes with prices, orange display type | Monolithic: product names carry it (read) |
| Teenage Engineering (form) | Lower-case name in two lines; line icons as nav; an outlined "TO" glyph | Not checked | Black header, all lower-case labels, white clay-like product renders | Flat family, part-number names (memory) |
| Braun under Rams (form) | Wordmark with a raised central "A" (1934, redrawn 1952; read from secondary sources) | Grotesques on controls (memory) | Off-white, grey, black, one small colour on the control that matters (memory) | Monolithic, one grammar across products |
| Ableton (form) | Four vertical bars beside four horizontal lines, then the name | Geometric sans (looks Futura-like; not checked) | White page, a real studio photo, one flat salmon panel, hand-drawn scribble | Monolithic: one-word products (Live, Push, Move, Note, Link) |

What this says (judgement):
- **The lighting field is dark.** Nine of the eleven field brands put their face on black or near-black. The exceptions are
  MA (white header, red tile) and ChamSys (white header, navy).
- **Magenta-violet neon is the field's default image**: Lightkey, Resolume, FreeShow and QLC+ all lead with it. It is the
  lighting world's version of the AI purple gradient.
- **Avolites is red on black now** (not orange, as older notes said). Our desk's red grand-master knob on an anthracite
  body is close to that; red must stay a single small signal, never the brand colour (BRD-25, BAN-30, BAN-44).
- **Orange is taken twice in AV** (ETC, ProPresenter, Blackmagic): an orange brand would read as one of them.
- **Nobody uses colour for function, a visible grid, or one geometric idea across a family.** Braun, Teenage Engineering
  and Ableton do, and all three sit outside the field.
- Closest peers: **Lightkey** (Mac, a lighting console from a small maker) borrows Apple's look and the neon cliché;
  **FreeShow** (open, for churches) is warm but has little craft.

### Positioning map
Axes: **x = cold and technical (−5) ↔ warm and human (+5)**; **y = closed and premium (−5) ↔ open and welcoming (+5)**.
Coordinates are judgements from the scan, not measurements.

```
                     open / welcoming (+5)
          QLC+ (-2,+5)     |           FreeShow (+3,+5)
                           |
                 ChamSys (0,+3)
        Lightkey (-1,+2)   |        Ableton (+3,+2)
  Obsidian (-3,+1)  Avolites (-2,+1)          Teenage Eng. (+5,+1)
cold -5 -------------------+--------------------------- +5 warm
  Blackmagic (-4,-1)  ProPresenter (-1,-1)   Resolume (+3,-1)
     ETC (-4,-2)           |
  MA (-5,-4)               |      Braun (+1,-4)
                     closed / premium (-5)
```

**The open place:** warm, open *and* precisely made (about +3, +3). No lighting or presentation brand stands there: the
open ones (QLC+, FreeShow) lack craft, the crafted ones (MA, ETC) are closed and cold. Ableton is the nearest model from
another field. That is where the brief aims.

## 2. Ban list (the critic's rules)

The critic of every round sees this list and section 1, nothing else. The root cause behind group A, per the designers
cited (S1, S2): defaults arriving when nobody decides. The test for every rule: **was this chosen, or did it arrive?**
Group A rests on practitioner writing from 2025–26, no study; groups B and C are house rules.

### A. Generic AI and SaaS defaults
| Id | Forbidden | How to detect it |
| --- | --- | --- |
| BAN-01 | Purple or indigo to blue or cyan gradients | A gradient with hues between about 240° and 290° |
| BAN-02 | Decorative gradients of any kind (mesh, aurora, blurred blobs) | A gradient that does not show a real thing (a gel, a lamp's fade) |
| BAN-03 | Inter, Space Grotesk, Poppins, Roboto, Arial, Open Sans or system-ui as the chosen face | Read the font stack or the file's fonts |
| BAN-04 | A hero over exactly three equal rounded feature cards | Three same-size cards, same radius and icon under a centred headline |
| BAN-05 | One radius, one padding, one card height everywhere; nothing leads | Squint test; one spacing value in the tokens |
| BAN-06 | Glassmorphism, frosted blur panels (outside the system's own Liquid Glass) | `backdrop-filter: blur`; a translucent panel over a coloured blob |
| BAN-07 | 3D or isometric blobs, floating glossy shapes | A render that is not the product or a real fixture |
| BAN-08 | Sparkles: the four-point star or ✨ | The glyph anywhere |
| BAN-09 | Swooshes, orbit rings, arcs around a dot, infinity loops | A curve in a mark with no documented construction |
| BAN-10 | Emoji as bullets or icons; stock line-icon sets unmodified | Emoji in UI or copy; an icon traceable to a public set |
| BAN-11 | "Seamless", "empower", "unleash", "supercharge", "elevate", "next-generation", "all-in-one" | Swap in a competitor's name: if the sentence still holds, it fails |
| BAN-12 | LLM prose rhythm: em dashes, rule of three, "not just X but Y" | More than one em dash a paragraph; triple adjectives in a headline |
| BAN-13 | Only the happy path: no empty, loading or warning states | Mock-ups show full data only |
| BAN-14 | One identical fade-in on scroll for every element | Every element enters with the same opacity ramp |
| BAN-15 | Neon-edged dark hero, bento grid of equal tiles | Visual match |

### B. Lighting, AV and church clichés
| Id | Forbidden | How to detect it |
| --- | --- | --- |
| BAN-20 | Rainbow or spectrum sweeps, colour wheels, prisms as decoration | Three or more hues swept in one shape (a single real gel swatch is fine) |
| BAN-21 | Neon beams, crossing searchlights, cones in haze | Diverging rays in a mark, hero or icon |
| BAN-22 | Lens flares, bokeh, bloom, starburst glints | Round or star highlights with falloff |
| BAN-23 | Moving heads, PAR cans, truss in a mark | A fixture outline |
| BAN-24 | DMX or XLR connector pins, cable coils | A circle of pin dots |
| BAN-25 | Smoke-and-crowd stock: raised hands, silhouettes, festival haze | Could it illustrate any DJ app? |
| BAN-26 | Waveforms, EQ bars, notes, speakers | An audio motif (a real cue timeline is fine) |
| BAN-27 | Crosses, doves, praying hands, stained glass, rays from a cross | A religious sign in a mark or hero (plain words "church" are fine) |
| BAN-28 | Pure black with one saturated glow as the default look | Near-black page with a glow instead of the house surfaces |
| BAN-29 | Bulb, sun with rays, lightning bolt as "light" | The mark is one of these |
| BAN-30 | Looking like a competitor: Avolites red or orange on black, the magenta-violet neon of Lightkey, Resolume and FreeShow, a grandMA-style dark HUD | Side by side with their home page, the same impression |

### C. House craft rules
| Id | Forbidden | How to detect it |
| --- | --- | --- |
| BAN-40 | A colour without a documented source (LEE gel, Kelvin, a desk material) | The palette table has a source per colour |
| BAN-41 | Traced, generated or freehand-eased logo geometry | The SVG is circles, lines and arcs with documented centres, or points on grid units |
| BAN-42 | Three apps that look unrelated, or the same mark with a colour swap | Side by side: different at 32 px, one family at 256 px |
| BAN-43 | A mark that needs a gradient, shadow or hairline to work | Rendered at 16, 32, 64 px in one colour it is still itself |
| BAN-44 | Red as decoration, or more than one red element in a view | Count red elements per view |
| BAN-45 | Words in an app icon | Letters other than one constructed glyph |
| BAN-46 | Stock illustration packs or generated imagery | Style match or reverse image check |
| BAN-47 | Fake hardware in the software: photoreal knobs, brushed metal, LED glow | Bevels, specular knobs or texture in app chrome |

