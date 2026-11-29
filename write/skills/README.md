# MBI 2026 Write Skill

One Claude Code skill for the **Write** phase (Monday 30 November 2026, 14:45–15:30): `/write-note`
writes the two-page note as a PRL-style letter (`note/note.tex`, revtex4-2) with the eight headings
as run-in heads, from the repository: the question history from `README.md`, the results checked in
the Check phase (`note/results.md` from `/check-results`), the checks table (Table I), your AI logs
and `CONTRIBUTIONS.md`. `scripts/note_check.py --build` checks the headings and that sections 2, 5
and 8 match their sources, builds `note/note.pdf` and counts the pages; every number is traced in
`note/provenance.md`. Needs LaTeX with revtex4-2, or Overleaf.

It suggests; you decide. It does not write your question history, add lines to your checks table or
answer section 8, it reports your AI logs as they are, and it does not edit or move a teammate's
files without asking. `write-note/examples/` holds a complete example note (`note.example.tex` and
its PDF) on a made-up team, with real numbers from a one-second Haldane-model calculation.

`/check-results`, which checks the results the note will claim, is on the Check page:
https://manybodyintelligence2026.github.io/check/

## Installing (30 seconds)

**Easiest way — ask Claude Code to do it for you:**
Download `mbi2026-write-skill.zip`, then paste into Claude Code:
```text
Unzip ~/Downloads/mbi2026-write-skill.zip and install the write-note skill into my personal ~/.claude/skills/ folder. Do not modify this repo's .claude/ folder.
```

**Or run the installer script yourself** (leaving your team repository's `.claude/` folder
untouched so `/log-entry` and `/log-check` keep working):
- **macOS / Linux / Git Bash:** `bash install-skill.sh`
- **Windows (PowerShell):** `.\install-skill.ps1`
- **Or copy manually** the `write-note` folder into `~/.claude/skills/` (macOS/Linux) or
  `C:\Users\<you>\.claude\skills\` (Windows).

Start a new Claude Code session after installing.

## Running it

1. Start from what you checked in the Check phase: `note/results.md` and `checks/checks.md`. For a
   result added or changed since, `/write-note` re-runs the script behind it.
2. Run `/write-note`. It writes `note/note.tex` and builds `note/note.pdf` (without LaTeX: compile
   `note.tex` and the figure on Overleaf). Edit the draft together; fill in the question-history
   lines, section 8 and `CONTRIBUTIONS.md` yourselves.
3. Everyone runs `/log-check` at the end of the Write phase.
