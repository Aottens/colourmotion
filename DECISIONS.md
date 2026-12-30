# Colourmotion brand — decision log

Newest at top. Each entry: date, decision, alternatives, why, reversal trigger. The decisions of phases 0 to 6
(2026-12-18 and 19: one endorsed family, the gel book, the card, its cuts, the system and this repo) are in CMDMX's
`DECISIONS.md` (`Aottens/CMDMX`); the brief records what they settled.

---

## 2026-12-30 — A coffee link: Ko-fi on the repos and the site (owner)

**Decision:** People can tip the maker at ko-fi.com/colourmotion. GitHub's own Sponsor button points there on the family's
repos (CMDMX, CMVERSE, CMGRIP, colourmotion), and the footer of the site and the holding page says "Buy me a coffee":
a plain link, no widget or script of Ko-fi. One-off tips only are asked for: no membership, no shop.
**Alternatives:** GitHub Sponsors (a giver needs a GitHub account); Buy Me a Coffee; both platforms side by side.
**Why:** people who run light often have no GitHub account. The link says nothing about price or licence, which are open.
**Reversal trigger:** the apps get a price; or Ko-fi starts to take a share of tips.

---

## 2026-12-30 — CMGRIP: the motion system joins the family with one card (owner)

**Decision:** The motorised camera head, its desk panel and the coming slider are one member of the family, CMGRIP, with
one card: a quarter disc in L101 (#aa7403). The devices are CMGRIP Head, CMGRIP Panel and CMGRIP Slider, without marks of their
own. The maker mark grows from three cards to four. "One app, one gel" becomes "one product, one gel".
**Alternatives:** B, CMPTZ, one card with a small and a large frame; C, CMHEAD, CMPANEL and CMRAIL, a card each in one gel.
Page: https://claude.ai/artifact/PGKb2pjxDyanmML1DWtNyp. Names dropped before it: CMMOTION and CMMOVE (next to cmotion, a lens and
camera control brand), CMTRACK (promises tracking), CMRIG (CM is Columbus McKinnon's hoist brand in rigging), CMCAM, CMAXIS.
**Why:** grip is the trade that carries and moves the camera, so the name holds for all three devices, while a slider
does not pan, tilt or zoom. Six cards made the maker mark wider than its name and pushed the one shipping product aside.
**Checked:** web, GitHub and domain searches on 2026-12-30 found no product called CMGRIP; no trademark search was done.
**Reversal trigger:** a trademark conflict; or people read "grip" as a handle or a battery grip in spite of the line under it.

---

## 2026-12-20 — colourmotion.nl on the owner's Hetzner server (owner)

**Decision:** The site is served by the Caddy of the owner's existing Hetzner server (the Sovrio stack), from its
own read-only folder and its own site block in that repo's Caddyfile. The holding page goes there now, copied by
hand; a deploy from this repo comes with the full site. Only the apex and www move: mail, slider and ftp keep their
old host through their own A records, and the MX points at `mail`. The owner allowed the mail to go; keeping it cost
one record. Server details stay out of this public repo.
**Alternatives:** GitHub Pages; a second small server for Colourmotion alone; moving the mail to its own host name first.
**Why:** the server is already there and runs Caddy with automatic TLS; a static site costs it nothing. The owner
will solve mail differently later.
**Reversal trigger:** the shared Caddy causes trouble for either site; or mail on colourmotion.nl is needed again.

---

## 2026-12-20 — A holding page for colourmotion.nl, and no install chores on the site (owner)

**Decision:** Until the site is ready, colourmotion.nl shows one holding page (`placeholder/`, built by `site.py`):
"Stand by.", new software for lighting and presentation is being built in the open, follow the build on GitHub,
CMDMX ships first, with the download. The site says nothing about notarisation or how to open the app ("onzinnige info", owner), and does not
label the apps a preview: the version number says enough (owner).
**Alternatives:** wait with the domain until the full site is done; keep the install help on the CMDMX page.
**Why:** the owner wants the domain to show something now, and the copy waits on the owner's own words (interview,
2026-12-22). Install help is for the release notes and the manual, not for a reader who is deciding.
**Reversal trigger:** the full site goes up; or support questions show people cannot open the app.

---

## 2026-12-19 — Any stage, Mac first and Windows later (owner)

**Decision:** Colourmotion names no market. It is for anyone who runs light, on any stage, and aims in time at large
shows, beside the big makers of the field. The apps are on the Mac now and come to Windows later (CMDMX too, not only
CMVERSE). The professional LD becomes the first reader the brand must pass; churches, schools and small venues are no
longer named on the site or in the brief.

**Alternatives considered:** the audience of brief section 3 as it was (the volunteer at a church or small venue first,
from the inside out); keep the site's line "for churches, schools and small venues".

**Reasoning:** the owner does not want the apps placed in a niche; naming churches tells a professional the tool is
not for them, while Easy mode still serves whoever takes the desk.

**Reversal trigger:** the owner chooses a market to lead with.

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
