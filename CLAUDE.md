# CLAUDE.md — how to work in this repo

The Colourmotion brand: marks, type, colour, the brand book and, from phase 7, the website and other applications for
CMDMX, CMDMXVIZ and CMVERSE. Read `STATE.md` (the handoff), `docs/brief.md` and `DECISIONS.md` before anything else.
Talk to the owner in **Dutch**; write files, code and commits in **English**.

## The design process
- Phases (IDEA-88 in CMDMX): 0 record, 1 research, 2 brief, 3 territories, 4 mark sketches, 5 refinement, 6 system
  and brand book, 7 applications. Phases 0 to 6 are done; see `STATE.md`.
- **The owner picks** at the end of each phase and of each round, from a few real options shown on one page (an
  artifact). Keep decision moments short: options, a recommendation, one question.
- **Every round passes a critic** before the owner sees it: a fresh subagent that gets only `docs/critic-input.md`
  (field scan and ban list) and the options, never the reasoning. Work its findings in, and say what changed.
- **No generated images.** Every mark is geometry that can be explained on the grid; type is an open font set as paths.
- Nothing may resemble Avolites or Titan (BRD-25 in CMDMX), nor any brand in the field scan.
- Assets of others (logos, photos, text) never enter this repo; findings are in our own words.

## Files
- `scripts/` holds the numbers; `./build.sh` (macOS, Python with fontTools) makes `masters/` and `index.html` (the
  brand book). Never edit a master or the book by hand: change a script and rebuild, then check the output.
- A decision goes in `DECISIONS.md` (newest at top: date, decision, alternatives, why, reversal trigger) and, when it
  changes a rule, in `docs/brief.md`. `STATE.md` is rewritten, never appended to: what is true, what is next, what
  waits for the owner.
- The product repos take their assets from here: CMDMX (`Aottens/CMDMX`: the console and CMDMXVIZ) and CMVERSE
  (`Aottens/CMVERSE`). Work in those repos belongs to their own sessions; name it in `STATE.md` instead.

## Commits
`<area>: <imperative summary>` (areas: `brand`, `book`, `site`, `docs`). Push to `main` directly while this repo has
no CI; the owner sees each change in the brand book. Ask before anything goes live on a domain.
