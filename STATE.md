# Colourmotion brand — state

The handoff: what is true now, what is next, what waits for the owner. Rewrite it; never append.

## Now
- Phases 0 to 6 are done: the gel book (direction), the card (mark), its cuts, the wordmarks and lockups, and brand
  book draft 1 (`index.html`; view: https://claude.ai/artifact/8QPLwAEm9QCsXasnmwHLeD). No designer's pass (owner).
- The domain is colourmotion.nl (the owner's). It still serves the old site from the current host, which also
  carries the domain's mail.

## Next: phase 7, the applications
1. The umbrella website for colourmotion.nl, built from this repo (`site/`). Round 1 (content, five pages, layout
   directions, critic worked in): https://claude.ai/artifact/CKMogNjiRHArS31iCvjvuH. Recommended: B, the swatch book
   (tint bands per gel, a cue-list status table); A, the light table, is the alternative; C, dark, cut by the critic.
2. Social and og images, a one-pager, a slide template, the desk badge.
3. Fragment Mono's font file into `fonts/` before anything ships with it.

## Waiting on the owner
- The site's layout direction (round 1, recommendation B) and the "Made where it is used" text in their own words.
- Where the site is served: the owner's own Hetzner server (as their other site, deployed from GitHub) or GitHub
  Pages. Either way the mail must keep working: move the MX to its own host name first.
- A licence for the marks and scripts (all rights reserved until then; CMDMX IDEA-21 is the same question).
- Comments on brand book draft 1.

## Good to know
- The layered macOS `.icon` needs Icon Composer (Xcode), which is not installed; the `.icns` is built with `iconutil`.
- Product work stays in its repo: CMDMX (VS8-02, BRD-20..25: app icon, favicons, README lockup), CMVERSE.
