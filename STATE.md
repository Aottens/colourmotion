# Colourmotion brand — state

The handoff: what is true now, what is next, what waits for the owner. Rewrite it; never append.

## Now
- Phases 0 to 6 are done: the gel book (direction), the card (mark), its cuts, the wordmarks and lockups, and brand
  book draft 2 (`index.html`; view: https://claude.ai/artifact/8QPLwAEm9QCsXasnmwHLeD). No designer's pass (owner).
- CMGRIP, the camera motion system, is the fourth member (owner, 2026-12-30; brief section 15): one card for its head,
  panel and coming slider. The marks, book, site and holding page in this repo carry it.
- Phase 7 has begun. The website is built as B, the swatch book (owner, 2026-12-19; brief section 14; preview:
  https://claude.ai/artifact/K9BL7VP7vYRQHdd1QjpgNU): six static
  pages in `site/`, made by `scripts/site.py` through `./build.sh`. Not live yet.
- colourmotion.nl shows the holding page (`placeholder/`, built by `site.py`) from 2026-12-20, and
  the version with CMGRIP from 2026-12-30. It is served by the
  Caddy of the owner's Hetzner server (the Sovrio stack: its own block in that repo's Caddyfile, its own read-only
  folder), copied there by hand with rsync. The mail and the other host names (slider, ftp) stay on the old host, by
  their own A records; the MX points at `mail`. Server details are not written in this repo.
- Tips go to ko-fi.com/colourmotion (owner, 2026-12-30). The link is in the footer of the site and the holding page in
  this repo; the live holding page does not have it yet. This repo has GitHub's Sponsor button (`.github/FUNDING.yml`);
  CMDMX, CMVERSE and CMGRIP do not yet. The profile picture is `masters/colourmotion-avatar-1024.png`, by `gen.py`.
- CMGRIP's GitHub social preview is live (owner, 2026-12-30): `masters/cmgrip-social-preview.png`.
- CMVERSE's GitHub social preview is live (owner, 2026-12-22): `masters/cmverse-social-preview.png` (1280 × 640), by `scripts/social.py`
  in the layout of CMDMX's own (lockup at 60 % of the width, on paper).

## Next
1. Before the full site goes live: the owner's word on the moment, and a deploy from this repo (a GitHub Action with
   its own key, limited to the site's folder) instead of rsync by hand. Both fonts are served from the
   site itself now; no page loads a font service.
2. The other social and og images (CMVERSE's og image waits for its website), a one-pager, a slide template, the desk badge.
3. CMGRIP: how the card sits on the head and the panel (one colour, print or engraving).
4. A dark version of the site, if the owner wants one (the pages are light only now).

## Waiting on the owner
- The holding page with the coffee link: the word to put it live. The Sponsor button for the three product repos: one
  shared `Aottens/.github` repository, or a PR in each.
- The owner's own words for the copy: an interview by voice on Tuesday 2026-12-22, in the car, with the prompt in
  `docs/interview.md` (copy page: https://claude.ai/artifact/QoxMXXicGaE5E7cVzKLQj6). The owner brings back the
  "oogst"; the copywriter turns it into English. Why: the site read as "too AI"
  (research: https://claude.ai/artifact/FD5N2vDtrDKzc1ynr32Njn).
- The voice of the site (copy round 1: https://claude.ai/artifact/H3ACGAhTuCUipcrnTfeRk8). The `copywriter` skill
  (`.claude/skills/copywriter/`) leads this; `docs/voice.md` holds the intake. The site text is rewritten after the pick.
- The text of "Made where it is used" on the home page, in their own words (sample text now, marked in `site.py`).
- What the site may say about who makes it and how to reach them: a name, and a mail address (the old mail still runs on the
  old host; the owner will solve mail differently later).
  All four readers asked for it, and for a way to follow CMVERSE that is not GitHub.
- Price and licence of the apps (CMDMX IDEA-21): the site says neither until it is decided.
- A Dutch version of the site, or English only.
- A licence for the marks and scripts (all rights reserved until then; CMDMX IDEA-21 is the same question).
- Comments on brand book draft 2 and on the site.

## Good to know
- `build.sh` needs a Python with fontTools and brotli (`pip install fonttools brotli`); `gh` gives the site CMDMX's
  latest version and size, and without it the site leaves them out.
- The layered macOS `.icon` needs Icon Composer (Xcode), which is not installed; the `.icns` is built with `iconutil`.
- For a CMVERSE session: the last list of `specs/modules/brand.md` there still says a social preview comes with a
  website; that line needs an update (favicons and an og image do still wait).
- CMGRIP's repo is `Aottens/CMGRIP` (`PTZ-DriverBoard` until 2026-12-30; the old address forwards). `site/img/cmgrip.jpg` and
  `cmgrip-panel.jpg` come from its `docs/images/head.png` and `controller.png` (2026-12-30); copy them again when those change.
- Product work stays in its repo: CMDMX (VS8-02, BRD-20..25: app icon, favicons, README lockup), CMVERSE. The site
  wants from CMDMX's session: a screenshot of Easy mode, and a console and 3D view of the same cue side by side.
