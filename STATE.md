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
1. Before the site goes live: Fragment Mono's font file into `fonts/` (SIL OFL) and served from `site/fonts/`, so no
   page loads from Google Fonts; then the hosting (below) and the owner's word on the moment.
2. Social and og images, a one-pager, a slide template, the desk badge.
3. A dark version of the site, if the owner wants one (the pages are light only now).

## Waiting on the owner
- The text of "Made where it is used" on the home page, in their own words (sample text now, marked in `site.py`).
- Downloading Fragment Mono from its source (the Google Fonts repository on GitHub) into `fonts/`.
- Where the site is served: the owner's own Hetzner server (as their other site, deployed from GitHub) or GitHub
  Pages. Either way the mail must keep working: move the MX to its own host name first.
- A licence for the marks and scripts (all rights reserved until then; CMDMX IDEA-21 is the same question).
- Comments on brand book draft 1 and on the site.

## Good to know
- `build.sh` needs a Python with fontTools and brotli (`pip install fonttools brotli`); `gh` gives the site CMDMX's
  latest version and size, and without it the site leaves them out.
- The layered macOS `.icon` needs Icon Composer (Xcode), which is not installed; the `.icns` is built with `iconutil`.
- Product work stays in its repo: CMDMX (VS8-02, BRD-20..25: app icon, favicons, README lockup), CMVERSE.
