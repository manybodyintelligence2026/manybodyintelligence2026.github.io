---
name: check-results
description: "Check the team's results in the Check stage of the Many-Body Intelligence 2026 hackathon: in the team's hackathon repository, re-run the scripts behind each result on copies, run independent checks on the results the team will claim (limiting cases, symmetries, units, convergence, a second method, the published values), compare every number the team quotes with what the code gives, check the cited papers, re-derive the key steps and look for convention clashes between people's tracks; propose the rows for checks/checks.md and collect what holds up in note/results.md for /write-note. Use it in the Check stage, again before writing if results changed, and whenever someone asks to check, verify or audit the team's results, numbers, figures or references, or asks \"is this right?\", \"does this hold up?\", \"can we trust this?\" or \"what do we actually have?\", even if they do not name the skill."
---

# Check results

In the Check stage the team finds out which of its results hold up. By then the results come from
several people and several AI sessions, each in their own folder. This skill checks them the way a
careful referee would who also re-runs the code and tries to break the main result. It proposes the
rows for the team's checks table, `checks/checks.md`, and collects what holds up in
`note/results.md`, which `/write-note` builds the note on in the Write stage.

The value is in finding real problems and in being trustworthy about them. A report that calls
correct things wrong, or misses a sign error in the main formula, wastes the team's time either
way.

This skill is for a team repository of the hackathon: one with `event.json`, `checks/checks.md`
and `note/note.md`. If the current folder has none of these, say in one line that this skill checks
a hackathon team's results in its repository, and ask whether to go on anyway.

## Three readers, and the time

- **People** read your reply in the chat: at most about 250 words, problems first, then what holds,
  then what the team must decide.
- **The checks table** `checks/checks.md` belongs to the team and is copied unchanged into section 5
  of the note. You propose its rows; the team decides which go in.
- **The note and the AI sessions** read `note/results.md`: every result with its value, its source
  and how it was checked, written so that `/write-note` or a fresh session can use it without
  redoing the work.

The Check stage is under an hour (the times in `event.json` are approximate; name stages, not clock
times), and the team needs part of it to fix what you find and check again. Aim to report within
about 20 minutes: check the results the note will claim first (the main result and its figure),
then the rest. A rerun that takes more than a few minutes gets a reduced grid, or is marked "not
re-run".

**Independence.** The checks table counts only independent checks. Run in a fresh session, not one
that produced the results: your checks then count as `second-AI`. If this session produced a
result, its check of that result is not independent: say so, and do not propose it as a row. A
script's own validation was designed by whoever wrote the script; running it again here reproduces
it but does not make it independent, so add a check of another kind.

## Before starting

- Read `README.md` (question history, "Done today", task split, Conventions), `plan.md` and
  `plan-ai.md` if they exist, `checks/checks.md`, and the log entries in `log/P##.md` for what each
  person says they did and checked.
- Run `python3 <skill-dir>/scripts/inventory.py .` from the repository root. It lists, per folder
  (each person's folder, `code/`, `figures/`), the scripts, the figures each script writes, figures
  with no script, scripts that write files (re-run those on copies), data files and the papers in
  `our-idea/papers/`.
- If it is not clear which results the team means to claim, ask in one line and start with the
  obvious main result meanwhile.
- If `note/results.md` exists from an earlier run, update it: check what changed since (a fixed
  script, a new figure) and keep the rest.

## 1. Verify

Follow `references/checklist.md`. In outline:

1. **Start the reruns first.** Copy the scripts (and what they import) to a scratch directory outside
   the repository and run them there, in the background and in parallel. Never run them in the
   repository: scripts write figures and data with fixed names and would overwrite the team's.
2. **Independent checks.** For each result the team will claim, choose at least one check of a
   different kind from how the result was made, and try to break the result rather than confirm
   it: a limiting case with a known answer, a symmetry or sum rule, units, convergence on a second
   grid, a second method (an analytic special case, a short independent code) or the published
   value. Checklist §2 has the method names and how to choose.
3. **Numbers.** Compare every number the team quotes (README, plan, log entries, figure labels, a
   note draft, slides) with the rerun output, and the parameters in the text with those in the code.
4. **Citations.** Open each cited paper (the PDFs in `our-idea/papers/`, or the arXiv text) and check
   the numbers taken from it, the equation and table numbers, and how the source is described. Every
   reference needs a DOI or an arXiv number; a reproduced published result is a benchmark, credited,
   not a finding.
5. **Derivations.** Re-derive the key steps from the line before: limits, special cases, signs,
   factors of 2, units.
6. **Conventions across tracks.** Compare units, sign and Fourier conventions, lattice and basis
   between the people's code and the Conventions section of `README.md`. Two tracks that disagree
   on a convention is the most common error of the day.
7. **Test every suspicion numerically before reporting it.** A small grid or a toy case often shows
   that the numbers are fine and only the argument is wrong, or the reverse.

Classify each finding as Error, Justification, Inconsistency, Attribution, Decision or Minor (defined
in the checklist), the most serious first.

## 2. Fixes belong to their owners

The scripts, figures and text belong to the people who made them. Do not edit them. Report the fix
with its evidence, and make it only if that person asks. A figure regenerated for the check stays in
the scratch directory.

When the owner has fixed a problem and asks you to check again, repeat the check that failed. The
row's outcome becomes "fails, then holds", with what changed, and the result's entry in
`note/results.md` is updated. A failed check stays in the table: it shows the check worked.

## 3. Record

Write `note/results.md` in this shape (`examples/results.example.md` is a filled-in example):

```markdown
# Results for the note

Checked in the <stage> stage. Scripts re-run on copies; nothing in the repository was changed.

## R1. <the result in one line>
- Value: <number with units, or the figure>
- Source: <script> → <output or figure>, by <person>
- Checked: <re-run reproduced it / checks.md row "<check>" / read from <paper> / not checked>
- Problems: <none, or the finding with its class>

## Not checked
- <result>: <why>

## Decisions for the team
- <one line each>

## Checks to add to checks/checks.md (when the team agrees)
| Result | Check | Method | Done by | Outcome | What changed |
|-|-|-|-|-|-|
```

**Rows for the checks table.** Propose one row for each independent check this session actually
carried out on a result made elsewhere: method names from `log/CODEBOOK.md`; Done by `second-AI`,
or `both` when a person did the check with you; outcome `holds`, `fails` or `unclear`. A rerun of
the same script with the same input shows the numbers are reproducible, not that the result is
right: record it under "Checked" in `note/results.md`, not as a row.

Ask the team which rows to add. Add to `checks/checks.md` only the rows the team agrees to, after
they say so, with any wording they change; never change or remove a row that is already there.
Which results go into the note is the team's choice too; do not rank them as main or minor in the
file.

## 4. Report

Reply in at most about 250 words. The team reads it together in the middle of a short stage, and
every detail is already in `note/results.md`, so use this shape and nothing more:

- **Problems**, most serious first, at most five, one line each: the class, what is wrong, the key
  number. No sub-points: the evidence is in the file.
- **Holds**: one line naming what was verified.
- **Not checked**: one line.
- **Checks table**: how many of your checks are ready as lines for their checks table (at the end
  of `note/results.md`), and which they want added. Say it in these plain words, not "proposed rows".
- **Decisions** for the team: a few words each.

Count the words before sending, and cut until it fits. Commit `note/results.md`. End with one line
saying that you can check a fix again once its owner has made it, and that the team marks the stage
with `/stage` once it knows which results hold up. Offer `/log-entry` once.

## Practical notes

- Keep reruns and their output in the scratch directory; never commit them.
- When a script needs a package that is missing, say which, and check the rest by reading.
- A number stated in a log entry or a README with no script behind it cannot be reproduced from the
  files: say so; do not call it wrong.
- People's own checks count too: a limiting case done on the board, or a "Check this!" with
  `/board-to-latex`. When someone tells you they did one, propose its row with Done by `person` or
  `both`.
