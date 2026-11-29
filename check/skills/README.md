# MBI 2026 Check Skill

One Claude Code skill for the **Check** phase (Monday 30 November 2026, 13:00–13:45), where the team
finds out which of its results hold up: `/check-results` checks your results the way a referee who
also re-runs the code would, and tries to break the main result.

- Re-runs the scripts behind your results on copies (never in your folders).
- Runs independent checks on the results you will claim: a limiting case, a symmetry or sum rule,
  units, convergence on a second grid, a second method, the published value.
- Compares every number you quote with the code, opens the cited papers, re-derives the key steps
  and looks for convention clashes between people's tracks.
- Classifies what it finds (error, justification, inconsistency, attribution, decision, minor),
  with the evidence.
- Writes up each check it ran as a ready-made line for your checks table (`checks/checks.md`: one
  line per check, saying what was checked, how, by whom and whether it held up), and adds the lines
  you approve. Writes `note/results.md`:
  each result with its value, source and how it was checked, which `/write-note` builds the note on
  in the Write phase.

Run it in a fresh Claude Code session, not one that produced the results, so that its checks count
as independent (`second-AI`). It does not edit a teammate's scripts or figures: problems go to their
owner, and it checks the fix again when asked.

## Installing (30 seconds)

**Easiest way — ask Claude Code to do it for you:**
Download `mbi2026-check-skill.zip`, then paste into Claude Code:
```text
Unzip ~/Downloads/mbi2026-check-skill.zip and install the check-results skill into my personal ~/.claude/skills/ folder. Do not modify this repo's .claude/ folder.
```

**Or run the installer script yourself** (leaving your team repository's `.claude/` folder
untouched so `/log-entry` and `/log-check` keep working):
- **macOS / Linux / Git Bash:** `bash install-skill.sh`
- **Windows (PowerShell):** `.\install-skill.ps1`
- **Or copy manually** the `check-results` folder into `~/.claude/skills/` (macOS/Linux) or
  `C:\Users\<you>\.claude\skills\` (Windows).

Start a new Claude Code session after installing.

## Running it

1. One person opens a fresh Claude Code session in the team repository and asks: "Use
   /check-results. Our main result is [the figure or number]; check that first, then the rest."
   Meanwhile the others do checks of their own: a limiting case on the board, a second grid.
2. Read the report and `note/results.md`. Tell it which of its checks to add to your checks table,
   and add your own checks too.
3. A problem goes to whoever owns the script. After the fix, ask for the check again: its outcome
   in the table becomes "fails, then holds".
4. When you know which results hold up, record the stage with `/stage`.
