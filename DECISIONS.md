# Colourmotion brand — decision log

Newest at top. Each entry: date, decision, alternatives, why, reversal trigger. The decisions of phases 0 to 6
(2026-12-18 and 19: one endorsed family, the gel book, the card, its cuts, the system and this repo) are in CMDMX's
`DECISIONS.md` (`Aottens/CMDMX`); the brief records what they settled.

---

## 2026-12-19 — The website, round 2: plain words first (owner)

**Decision:** after a review by four readers (a volunteer, a technical lead, a professional LD, a casual visitor) the
home page speaks plain words and says it is a preview; the jargon, the "What you need" block and the notarisation steps
are on the app pages. The gel numbers become a small label on the app pages and leave the home page. The head line
becomes "A lighting console for the Mac, with the stage in 3D." CMVERSE is spoken of in the future tense.

**Alternatives considered:** keep the gel number large as the bands' headline (all four readers found it a riddle);
drop the cue list or the bands (the critic found them repeating each other; the bands now carry no sentence).

**Reasoning:** the volunteer and the casual visitor read the home page first and must not meet a spec sheet; the
professional finds the detail one click away; "three Mac apps" was not true while CMDMXVIZ lives inside CMDMX and
CMVERSE does not exist yet.

**Reversal trigger:** the owner wants the gel number large again, or CMVERSE ships and the head line can name three apps.

## 2026-12-19 — The website: B, the swatch book (owner)

**Decision:** colourmotion.nl is built as direction B of round 1 (https://claude.ai/artifact/CKMogNjiRHArS31iCvjvuH):
the three cards large in the head, a cue list with every app's status under it, then a full-width band per app in its
gel's tint step with the gel number large. Five static pages in English, made by `scripts/site.py` into `site/`: home,
one page per app in its own gel, and the brand book as `brand.html`. Downloads and the manual stay on GitHub for now.

**Alternatives considered:** A, the light table (all on paper; the critic found it close to a generic product page);
C, the cue list on the dark ground (cut by the critic: it joins the dark field, BAN-28, BAN-30; its table moved into B).

**Reasoning:** B is the only direction that shows the gel book itself; on a light ground it stands apart from a field
that is nine-tenths dark; the cue list states plainly what can be downloaded and what cannot.

**Reversal trigger:** the bands read as a rainbow next to each other on real screens, or the owner finds the large
cards read as a toy.

## 2026-12-19 — The brand's design work moves to this repo (owner)

**Decision:** From phase 7 the brand is designed in this repo, in a Claude project of its own; the brief and research
move here from CMDMX. CMDMX keeps only the work of taking the assets into its apps and website (VS8-02, BRD-20..25).

**Alternatives considered:** going on in CMDMX, where every brand change passes the console's review gate and tracking.

**Reasoning:** the website, social images and slides have nothing to do with the console; one repo for all three apps
also serves CMVERSE alike.

**Reversal trigger:** none foreseen.
