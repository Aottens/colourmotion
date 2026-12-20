# Colourmotion brand — state

The handoff: what is true now, what is next, what waits for the owner. Rewrite it; never append.

## Now
- Phases 0 to 6 are done: the gel book (direction), the card (mark), its cuts, the wordmarks and lockups, and brand
  book draft 1 (`index.html`; view: https://claude.ai/artifact/8QPLwAEm9QCsXasnmwHLeD). No designer's pass (owner).
- Phase 7 has begun. The website is built as B, the swatch book (owner, 2026-12-19; brief section 14; preview:
  https://claude.ai/artifact/K9BL7VP7vYRQHdd1QjpgNU): five static
  pages in `site/`, made by `scripts/site.py` through `./build.sh`. Nothing is live.
- The domain is colourmotion.nl (the owner's). It still serves the old site from the current host, which also
  carries the domain's mail.

## Next
1. Before the site goes live: the hosting (below) and the owner's word on the moment. Both fonts are served from the
   site itself now; no page loads a font service.
2. Social and og images, a one-pager, a slide template, the desk badge.
3. A dark version of the site, if the owner wants one (the pages are light only now).

## Waiting on the owner
- The owner's own words for the copy: an interview by voice on Tuesday 2026-12-22, in the car, with the prompt in
  `docs/interview.md` (copy page: https://claude.ai/artifact/QoxMXXicGaE5E7cVzKLQj6). The owner brings back the
  "oogst"; the copywriter turns it into English. Why: the site read as "too AI"
  (research: https://claude.ai/artifact/FD5N2vDtrDKzc1ynr32Njn).
- The voice of the site (copy round 1: https://claude.ai/artifact/H3ACGAhTuCUipcrnTfeRk8). The `copywriter` skill
  (`.claude/skills/copywriter/`) leads this; `docs/voice.md` holds the intake. The site text is rewritten after the pick.
- The text of "Made where it is used" on the home page, in their own words (sample text now, marked in `site.py`).
- Where the site is served: the owner's own Hetzner server (as their other site, deployed from GitHub) or GitHub
  Pages. Either way the mail must keep working: move the MX to its own host name first. A holding page waits for
  this in `placeholder/` (built by `site.py`; view: https://claude.ai/artifact/YMkWSw3dUcMjAFU4QKtV8T): it can go up
  before the real site, on the owner's word.
- What the site may say about who makes it and how to reach them: a name, and a mail address (waits on the MX move).
  All four readers asked for it, and for a way to follow CMVERSE that is not GitHub.
- Price and licence of the apps (CMDMX IDEA-21): the site says neither until it is decided.
- A Dutch version of the site, or English only.
- A licence for the marks and scripts (all rights reserved until then; CMDMX IDEA-21 is the same question).
- Comments on brand book draft 1 and on the site.

## Good to know
- `build.sh` needs a Python with fontTools and brotli (`pip install fonttools brotli`); `gh` gives the site CMDMX's
  latest version and size, and without it the site leaves them out.
- The layered macOS `.icon` needs Icon Composer (Xcode), which is not installed; the `.icns` is built with `iconutil`.
- Product work stays in its repo: CMDMX (VS8-02, BRD-20..25: app icon, favicons, README lockup), CMVERSE. The site
  wants from CMDMX's session: a screenshot of Easy mode, and a console and 3D view of the same cue side by side.
