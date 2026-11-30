# Many-Body Intelligence: event website

A static site (plain HTML, CSS and a little JavaScript, with no build step) for the Materials Theory AI hackathon on 30 November 2026.

| File | Page |
|---|---|
| `index.html` | Landing page: what it is, date/time/place, a note to sign up via the emailed link  |
| `faq.html` | Questions and answers |
| `code-of-conduct.html` | Working together, AI use, logs and data, authorship, ownership |
| `resources.html` | Phase-by-phase resources hub for the day |
| `jargon.html` | Searchable cheatsheet of AI, Git, terminal, Python, TeX, visualisation, and hackathon terms + common errors |
| `scope/` | Phase 1 (09:30–10:15) Scope subpage, its slides (`scope/slides/`, with the worked example of team T00) and the downloadable `/scope-to-one-day` skill (`scope/mbi2026-scope-skill.zip`, built from `scope/skills/`) |
| `first-attempt/` | Phase 2 (10:15–12:15) First attempt & First result subpage, the deck "Board first, then Claude" with the worked example (`first-attempt/slides/`; `board.html` redirects there), and the downloadable `/board-to-latex` skill (`first-attempt/mbi2026-board-skill.zip`, built from `first-attempt/skills/`) |
| `check/` | Phase 3 (13:00–13:45) Check subpage, its slides (`check/slides/`, with the worked example) and the downloadable `/check-results` skill (`check/mbi2026-check-skill.zip`, built from `check/skills/`) |
| `write/` | Phase 5 (14:45–15:30) Write subpage, its slides (`write/slides/`, with the worked example and its note PDF) and the downloadable `/write-note` skill (`write/mbi2026-write-skill.zip`, built from `write/skills/`) |
| `review/` | Peer review (16:00–16:30) subpage and its 3-slide deck (`review/slides/`, self-contained: IBM Plex Mono embedded, pixel-decay transitions, the who-reviews-whom pairs in `PAIRS` near the end of the file) |
| `start/` | Three example `/log-entry` runs from the worked example (team T00), `start/slides/`: the fallback for the live log demo; linked from the Welcome card |
| `figures/` | Phase 4 (13:45–14:45) Figures & presentation subpage, 13-slide deck (`figures/slides/`), downloadable Claude Code skills (`figures/mbi2026-figure-skills.zip`), and live demos |
| `assets/style.css` | Paper-and-ink styles, light and dark |
| `assets/wordart.js` | Word-art engine: shapes filled with repeated words, animated at ~10 fps (pauses off screen; static for reduced motion); PNG export |
| `assets/site.js` | Torn edges on the label tape, and the animated mbi logo on the home page (plays once on load; click to replay; scales to the page width) |
| `assets/mbi-logo.js` | The Fermi-sea logo: mbi (MAGNON, PHONON, SPIN) rising out of an ELECTRON sea over a vibrating LATTICE; the i's dot is an excited electron that leaves a hole |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |


## Publishing on GitHub Pages

1. The organisation is https://github.com/manybodyintelligence2026.
2. The repository is `manybodyintelligence2026.github.io` (public); push this folder to `main`.
3. In the repository, go to **Settings → Pages** and set **Source** to "Deploy from a branch", with branch `main` and folder `/ (root)`.


Team repositories created later in the same organisation should be **private**.

