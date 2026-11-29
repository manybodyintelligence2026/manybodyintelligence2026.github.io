# From a day's work to a two-page note: writing guide

Contents: 1 The repository is not a note · 2 The claim map · 3 Budget · 4 The eight sections ·
5 Prose · 6 Honesty · 7 Credit and citations · 8 The figure · 9 Fitting two pages · 10 Final checks

## 1. The repository is not a note

The repository records a day in the order it happened: personal folders, attempts, log entries, a
fix that a later script depends on. The note makes one argument, in the order a reader needs it.
Most of the record stays out: the dead ends, the debugging, the order things were found. The note
uses their conclusions ("the boundary matches the analytic result to one grid step") with one
number that makes each one concrete. The details stay in the repository, which the joint paper's
authors can open.

Logs, folders and AI replies also have a voice that does not belong in a letter: compressed lines,
private labels ("Kim's script", "the v2 run"), lists of numbers, results without interpretation, and
the story of the day ("agreed in Scope", "after the Check"). A draft written from them keeps that
voice unless it is rewritten on purpose (§5). A reader will say "this reads like an AI summary, not a
PRL" even when every result in it is right.

The eight headings are the event's frame. Inside them the note is a letter: the abstract and
sections 3, 4 and 7 carry the physics in a letter's voice; sections 1, 2, 5, 6 and 8 are the short
record of the day.

## 2. The claim map (before writing a sentence)

1. **Main result**: one sentence a referee could disagree with. Example: "On a laptop, the
   Chern-number phase diagram of the Haldane model is reproduced within one grid step of the
   analytic boundary, which makes it a usable benchmark for adding third-neighbour hopping."
2. **Support** (two or three points), each with its source script or paper, one number, and
   whether it is new or a reproduction (credit it).
3. **Checked and not checked**: match each claim to its rows in `checks/checks.md`.
4. **What stays out**: list it, so leaving it out is a decision.

The main result decides the title, the figure and the first sentence of section 4. A result that
does not support it goes to "what stays out", however much work it was.

## 3. Budget

Two pages of a revtex4-2 letter (`reprint,aps,prl`, two columns) hold the title block and abstract,
one column-width figure, the full-width checks table, a few references and about 1,100–1,300 words
of body text. The page count from `scripts/note_check.py --build` decides, not the word count. A
working split:

| Part | Words |
|-|-|
| Abstract | 60–90 (at most 600 characters) |
| 1. Title, team ID, members | one line |
| 2. Question history | copied |
| 3. Approach and methods | 150–250 |
| 4. Main result | 200–300, plus the figure and a two- or three-line caption |
| 5. Checks table | one sentence, plus Table I copied |
| 6. How AI was used | 80–150 (three to five bullets) |
| 7. What would come next | 50–100 |
| 8. Requested treatment | one line, copied |

The copied parts take real space: the question history is about a third of a column, and a checks
table of four to six rows about a quarter of a page.

## 4. The eight sections as a letter

In the letter they are run-in heads (`\textit{3. Approach and methods.}---`), with the template's
wording, after the title block and the abstract. Read the first page of two or three PRL letters
before writing (the PDFs in `our-idea/papers/` if there are any) and match their moves.

- **Title.** The result as a claim ("The Haldane Phase Diagram as a Laptop Benchmark"), not the
  topic ("On the Haldane Model"). One line, in title case.
- **Abstract.** Four moves: (1) the question or puzzle in physics terms; (2) "We show that ..." with
  the main result; (3) the mechanism; (4) the scope or consequence. Qualify every claim exactly as
  the body does. Nothing about the day: no stages, no fixes, no "a second code confirms".

1. **Title, team ID, members.** "Alex, Sam, and Kim (team T00)." Nothing else.
2. **Question history.** The README's lines, copied unchanged: they are the record of how the
   question changed during the day, and the organisers compare them across teams. Lines that are
   still "..." stay that way until the team fills them.
3. **Approach and methods: the opening, then the method.**
   - *Context*: the concept and why it matters, in one or two sentences with a citation.
   - *What is known*: the prior results the note builds on, with the authors named ("Takahashi
     derived the next order"), ending with the open question as a sentence ("How accurate 4t²/U is
     at the intermediate U of real materials, and on the small clusters used to estimate it, has
     not been quantified.").
   - *This note*: "Here we ... We show that (i) ...; (ii) ...", one clause per supporting result.
   - *Method*: the model in a full sentence, then the method and codes, the parameters with their
     sources, the conventions in one sentence.
4. **Main result.** One paragraph per supporting result. Each opens with the sentence that states
   its point, points to the figure, gives one number per claim and says in words what the number
   means physically. One sentence says how the results were checked, pointing to Table I. An
   unchecked part is said where its claim is made, as a qualification ("we have not verified ...").
5. **Checks table.** One sentence, then Table I copied unchanged from `checks/checks.md`. A failed
   check stays in the table; "fails, then holds" with what changed is one of the most useful rows in
   the joint paper.
6. **How AI was used.** Three to five bullets, each a full sentence, from the log entries only:
   - what the AI did (by task type: code, derivation, literature, figures);
   - what it got wrong and who caught it;
   - what people did that the AI did not;
   - counts where they help ("14 entries from three people; 3 outputs wrong, all caught by a
     person"). If the logs are thin, say so rather than filling the gap.
7. **What would come next.** "In summary, ...": the main result in new words, what it implies or
   predicts, then the next step a longer project would take, with the scope last.
8. **Requested treatment.** The team's answer from `CONTRIBUTIONS.md`.

## 5. Prose: from log style to letter style

Rewrite every sentence with one of these habits, in the abstract and sections 3, 4 and 7 first:

| Log habit | Letter style |
|-|-|
| The story of the day: "(agreed in Scope)", "after the Check", "a second code confirms it after exposing a sign error" | The physics sections state results. The day is in Table I, section 6 and the provenance file |
| Colon and semicolon chains: "Boundary: matches; mesh: fine; sign: flipped" | Separate sentences with connectives: *because, whereas, therefore, by contrast, consequently* |
| Clauses without a verb: "Not checked: what the cited papers say" | A sentence with a subject and a verb, or out to the provenance file |
| Numbers in parentheses and series: "(0.665, 1.018, 0.917, 0.943)" | One number per claim; the series is in the figure; a range when the trend is the point |
| Bookkeeping details: "between the grid points 16t and 20t", "interpolated linearly" | In the provenance file, unless the claim depends on them |
| Private labels: "Kim's script", "the v2 run", "P02's numbers" | Say what it is: "an independent code", "the 24 × 24 calculation" |
| A result with no interpretation | One sentence of physics after each key equation or number |
| A paragraph that starts mid-argument | The first sentence says what the paragraph establishes |
| The same punchline in three places | Once in the opening's list, once where it is shown, once in "In summary", in new words |

Also:

- **Tense and person**: present tense for results and physics, past tense for what others did,
  "we" for the team.
- **Symbols**: one meaning per symbol, defined at first use.
- **No hype**: no "novel", "first ever", "remarkably". State what is new and let the reader judge.
- **The argument in the first sentences**: a referee should follow it from the first sentence of
  each paragraph alone.

A before/after from a real first draft (team T00, the Hubbard example on the event's slides):

> *Log style (abstract):* How well does the superexchange 4t²/U (hopping t, repulsion U) give the
> spin gap of the half-filled Hubbard model at intermediate U? It is within 10% from U ≈ 6.5t for
> the infinite chain and by 7.5t for the dimer and 6- to 10-site rings (exact diagonalisation), but
> the four-site ring needs 17t. Finite rings alternate around the chain. A second code confirms it
> after exposing a sign error.
>
> *Letter style:* Superexchange maps a Mott insulator onto a Heisenberg model with J = 4t²/U, but
> real materials sit at intermediate U, where the accuracy of this mapping is unclear. We show that
> 4t²/U gives the spin gap of the half-filled Hubbard chain to within 10% from U ≈ 6.5t, whereas the
> four-site ring needs U ≈ 17t. The difference is a shell effect of finite rings, which approach the
> chain from both sides.

> *Log style (section 4):* The dimer enters the band at 5.7t (exact), the rings of 6 and 8 sites at
> 4.9t (from above) and 7.5t, and the 10-site ring is inside it over the whole range.
>
> *Letter style:* Small rings approach this limit from both sides [Fig. 1]. At U = 0 a ring of 4n
> sites has a partly filled degenerate level, which suppresses its spin gap, whereas a ring of
> 4n + 2 sites has a closed shell and overshoots. At U = 8t the four-site ring reaches only 0.67 of
> 4t²/U, while from six sites on every ring lies within 0.09 of the infinite chain.

## 6. Honesty

- Separate what was checked from what was not: in section 4 as a qualification of the claim it
  concerns, and in full in the provenance file. "Unchecked" is a legitimate state at the end of a
  day; presenting an unchecked result as checked is not.
- A negative or partial result, clearly stated and checked, is worth as much to the joint paper as a
  positive one.
- Section 6 reports the logs as they are. The AI's mistakes go in, and so do the people's.

## 7. Credit and citations

- Read what the key prior papers say (their first page and the text around their main equations)
  before claiming anything is new; claim only the increment.
- A reproduced published result is a benchmark, credited in the sentence that uses it
  ("reproducing the boundary of Haldane, doi:10.1103/PhysRevLett.61.2015").
- Cite only what you can identify by DOI or arXiv number, taken from the PDFs in `our-idea/papers/`
  where possible. Never invent a reference; if a claim needs one you cannot find, shorten the claim.

## 8. The figure

- One figure that shows the main result, regenerated by a script in `code/` from saved data or a
  quick calculation, written to `figures/` as a PDF.
- At the width of one column: `\includegraphics[width=\columnwidth]{...}`, made at 8.6 cm (3.4 in)
  so that the fonts print at their real size. Labels at least 7 pt. A full-width `figure*` (17.8 cm)
  costs twice the space; use it only if the result needs it.
- One visual vocabulary across panels, explained once in the caption. The caption is short: what is
  plotted, then the parameters.
- The script prints every number the caption or the text quotes.

## 9. Fitting two pages

Run `scripts/note_check.py` after each round. When the note is too long, cut in this order:

1. Method details a reader can take on trust (they stay in the repository).
2. Sentences that restate the main result.
3. Validation remarks that the checks table already shows.
4. Secondary numbers and series.
5. Long captions: what is plotted once, one phrase per panel.
6. References that only decorate a statement already supported.
7. Figure height.

Never cut the copied sections (2, 5, 8), the opening's moves in section 3 (context, what is known,
the open question, "Here we"), the sentence of section 4 that points to Table I, "In summary" in
section 7, or the AI bullets about errors. When it is too short, add back in reverse order.

Layout mechanics that decide whether a nearly fitting letter fits:

- **Full-width elements cost double**: a title that wraps, an abstract whose last line holds one
  word, a long caption of a `table*`. Trim them first.
- **Short last lines of paragraphs** are cheap to remove: trim three to five words in that
  paragraph.
- **Place the `table*` early in the source**, before the text that ends page 1: a full-width float
  can only appear at the top of a later page, and placed too late it moves to page 3.
- **Use `[t]`** for the figure and the table; bottom placement often leaves a white gap.
- **Do not shrink fonts or margins**: the joint paper needs all notes in the same layout.
- After every cut round, re-read the rendered pages for accuracy.

## 10. Final checks

- `note_check.py --build` reports the eight run-in heads in order, sections 2, 5 and 8 matching
  their sources, figures, references, two pages, an abstract within 600 characters and no LaTeX
  warnings; and you have looked at the rendered pages.
- Every number in the note is in `note/provenance.md`, with its source and how it was checked.
- The main result is stated once, qualified exactly as far as the checks go.
- Style pass on the abstract and sections 3, 4 and 7: the abstract has its four moves and nothing
  about the day; section 3 opens with context, what is known and the open question, and states
  "Here we ... We show that ..."; each paragraph of section 4 opens with its point; section 7
  begins "In summary"; `note_check.py` reports no style warnings you have not chosen to keep.
- No private labels, no undefined symbols, no hype.
- The reply tells the team what they still have to supply.
