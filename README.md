# Colourmotion

The brand of Colourmotion: the apps **CMDMX** (a lighting console), **CMDMXVIZ** (its 3D visualiser) and
**CMVERSE** (slides and song lyrics), and **CMGRIP**, a camera motion system (head, panel, later a slider). One family, endorsed: "CMDMX by Colourmotion".

The idea is the gel book: a swatch card held up to the light. Each product is one card in one LEE gel, with a cut
that says what it does: two faders, a lens, now and next, the angle a camera turns through. Colourmotion itself is the row of cards.

| Product | Gel | Colour |
| --- | --- | --- |
| CMDMX | L115 | `#039773` |
| CMDMXVIZ | L132 | `#0287d1` |
| CMVERSE | L128 | `#cd4f68` |
| CMGRIP | L101 | `#aa7403` |

**The brand book** is [`index.html`](index.html): marks, lockups, colour, type, icons, motion, voice and what not to do.

## Files

- `masters/`: every mark in colour, ink (`-ink`) and white (`-paper`), a 16 px cut (`-16`), wordmarks, lockups long
  and short, an icon SVG, a 1024 px PNG and an `.icns` per product; `cmverse-social-preview.png` and `cmgrip-social-preview.png` are the GitHub social previews,
  `colourmotion-avatar-1024.png` the profile picture (Ko-fi).
- `scripts/`: the geometry (`gen.py`), the wordmarks set from the font (`wordmark.py`), the GitHub social
  previews (`social.py`), the book (`book.py`), the website (`site.py`).
- `site/`: the website for colourmotion.nl, made by `site.py`; only `site/img/` (the products' own pictures) is put there by hand.
- `fonts/`: Schibsted Grotesk and Fragment Mono, the brand type, each with its licence.
- `docs/`: the brief, the research and the critic's input; `STATE.md` and `DECISIONS.md` track the work.

Never edit a master by hand: change the numbers in `scripts/` and rebuild, on macOS:

```sh
pip install fonttools brotli
./build.sh
```

## Licence

Schibsted Grotesk and Fragment Mono are under the SIL Open Font License 1.1 (`fonts/OFL.txt`, `fonts/FragmentMono-OFL.txt`). The marks, names and scripts have no
licence yet: until one is chosen, all rights are reserved. Please do not use the marks for anything that is not one
of these products.
