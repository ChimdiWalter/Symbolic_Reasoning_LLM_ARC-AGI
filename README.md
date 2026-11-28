# CORA: a reasoner that answers only when it can check itself

**CORA (Constructive Operator Reasoning Architecture) writes small programs that explain a puzzle, keeps a program
only if it reproduces every example and survives a leave-one-out check, and abstains when the checks fail.**

> "Can a system learn useful representations and reasoning rules from unfamiliar data, recognize when its explanation
> is inadequate, decide what needs to change, and carry that way of reasoning into a problem with different
> semantics?"
>
> Chimdi Walter Ndubuisi, the question behind this work

![CORA's pipeline: typed program search, replay on every demonstration, a leave-one-out check, then answer or abstain](docs/img/pipeline.svg)

![A real ConceptARC puzzle: two demonstrations, the query and CORA's right answer](docs/img/puzzle_conceptarc_move_to_boundary.svg)

*A real puzzle from ConceptARC, a public ARC-style benchmark that our development never used: CORA's answer is right.
ConceptARC (Moskvichev, Odouard and Mitchell, 2023), MIT licence.*

CORA is tested on ARC-AGI-2, a benchmark of grid puzzles: each puzzle
gives a few demonstration pairs (an input grid and its output grid) and asks for the output of a new input, the query.
Status: 2 November 2026.

## Headline numbers

| what | result | limit |
|---|---|---|
| the CORA-only Kaggle entry (submission 57902131), ARC Prize 2026 | **0.83%** on the public leaderboard | below the 5% that the ARC-AGI-2 authors treat as meaningful |
| the neural entry with CORA on attempt 2 (submission 57867631) | **24.03%** | the neural method's score: CORA changed none of its 172 public evaluation answers |
| the CORA-only entry on the similar-problem benchmarks: right answers among the outputs it answered | **295/308** (1D-ARC), **19/20** (Mini-ARC), **44/54** (ConceptARC) | it answers only 50%, 13% and 11% of the outputs |
| the same, given another puzzle's demonstrations | precision **0.000 to 0.026** | the checks depend on the evidence |
| the cell-image biology test (LIVECell, NuInsSeg, MoNuSAC), on held-out images | **no edits**: results equal the strong baseline | non-degrading only because it abstained; learned transfer was not shown |

Details, real puzzles and real cell images: **[the results page](docs/RESULTS.md)**.

## How it works

1. **Search.** CORA finds the objects in each grid and searches over typed operations on them: completing a
   symmetry, rewriting objects under guarded rules, and short programs of typed operators.
2. **Replay.** Every candidate program runs on every demonstration. Only exact reproductions survive.
3. **Leave-one-out check.** The search is repeated with each demonstration held out in turn; it must still recover
   the held-out output.
4. **Answer or abstain.** If the check passes, CORA answers with the top program's prediction. If not, it gives no
   answer of its own rather than a guess; the Kaggle entry then submits a copy of the query as a placeholder.

## Run it

- **On Kaggle:** the CORA-only entry is
  [chimdiwalter/cora-cast-r29-v2-arc-agi-2](https://www.kaggle.com/code/chimdiwalter/cora-cast-r29-v2-arc-agi-2)
  (CPU) and the neural entry is
  [chimdiwalter/sf-h-c4-cast-arc-agi-2](https://www.kaggle.com/code/chimdiwalter/sf-h-c4-cast-arc-agi-2) (GPU). To
  run either on the 120 public evaluation puzzles, add a first cell:
  `import os; os.environ['SF_REHEARSE_ON'] = 'evaluation'`.
- **Locally,** from the repository root. The builder calls the two entries `H` (the neural entry) and `OP2` (the
  CORA-only entry), and their rehearsals on the public evaluation puzzles `HRH` and `OP2RH`:

```sh
# score both entries' frozen predictions; bring your own copy of the competition's arc-agi_evaluation_solutions.json
python3 kaggle_entries/score_rehearsal.py --solutions PATH/TO/arc-agi_evaluation_solutions.json

# rebuild all four notebooks byte for byte into a new folder
python3 kaggle_entries/builder/kaggle/score_first_2026/configs/build_configs.py --kernels /tmp/rebuild --only H,HRH,OP2,OP2RH

# run the process-level tests of the CORA-only entry's time caps (pytest; about 3 minutes)
cd kaggle_entries/builder && python3 -m pytest -q -p no:cacheprovider kaggle/score_first_2026/configs/tests/test_op2_caps.py
```

Everything else, including a local CPU rerun of the CORA-only entry and every test:
[kaggle_entries/README.md](kaggle_entries/README.md).

## What's next (in progress)

None of these has a reviewed result yet.
- **Learned grammar transfer:** a frozen, learned operation library tested on similar ARC-style benchmarks at matched
  compute.
- **Failure-triggered grammar growth:** a public research notebook is coming.
- **Biology:** a Boolean-network test with a prior-knowledge condition: the published regulator wiring, against
  shuffled wiring and no wiring, checked against the true rules.
- **A better acceptance rule for noisy science data,** one that weighs prior knowledge.
- **The ARC Prize paper,** due 9 November.

## Where things are

| folder | what it is |
|---|---|
| `kaggle_entries/` | the two submitted Kaggle entries exactly as they ran, with their expected predictions, a scorer, the notebook builder and its tests |
| `docs/RESULTS.md`, `docs/img/` | the results page and its images |
| `geocat_arc/`, `cora_*/` | earlier CORA engines and experiments |
| `records/`, `docs/` | study plans, frozen protocols and results; design notes |
| `docs/research_checkpoint_20261030/`, `research/cora_synthetic_audit_20261030/` | an earlier research checkpoint (30 October 2026): automatic abstraction and bounded construction studies, and a standalone synthetic audit |
| `kaggle/`, `scripts/`, `tests/`, `src/` | earlier competition notebooks, study runners, tests and shared code |

## Credits and licences

- The neural entry re-implements NVARC's method and uses the public checkpoint of its authors, Ivan Sorokin and
  Jean-Francois Puget. No NVARC code is included.
- ARC-AGI-2 puzzles are the ARC Prize Foundation's public data (Apache 2.0). The benchmark and biology images keep
  their own licences: [docs/img/LICENSES.md](docs/img/LICENSES.md).
- Code is MIT-0 and our text is CC0 1.0; see [LICENSE](LICENSE).
- The research, design decisions, claims and authorship are Chimdi Walter Ndubuisi's. AI coding assistance was used
  for parts of the implementation and documentation.

## Update, 16 November 2026: four follow-up studies

Everything above this line is as submitted on 9 November 2026 (tag `arc2026-paper-20261109`). Nothing in it was
changed.

Since the submission, four studies asked a narrower question, with no neural model and no GPU: when an operation
is removed from the library and is known only through examples of its inputs and outputs, can a plain search
rebuild it, and what tells a right rebuild from one that merely fits the examples? Each study fixed its protocol
before its single run, and its saved numbers were then recomputed from the saved records in a separate internal
check (not external peer review). All four are development comparisons on invented inputs over a known library of
operations. None is a result on ARC tasks.

| study | folder | what it measured | outcome |
|---|---|---|---|
| Operations from the rest of the library (13 November) | `experiments/core_operations_20261113/` | whether an expression of at most 4 nodes over the remaining operations reproduces a hidden operation on 36 examples | 55 of 145 when the operation is hidden alone and 25 of 145 when its whole family is hidden (46 and 21 after a stress check added after the run); with three examples about half of the first expressions that fit were wrong |
| Repair at a visible failure (13 November) | `experiments/visible_failure_20261113/` | keeping a failing program and searching only for its missing call, against solving the task from scratch | 9 of 102 tasks against 6; no benefit shown |
| Evidence through several programs (14 November) | `experiments/evidence_across_failures_20261114/` | the same nine inputs read through three surrounding programs instead of one | wrong first answers 14 against 19 of 95, right ones 11 against 10; exact sign test p = 0.18; the declared criterion was not met |
| Smaller building blocks (15 November) | `experiments/below_library_20261114/` | a search that may also use 68 blocks below the library, against the library alone searched one node deeper, at the same number of candidate combinations | 10 of 80 longer operations rebuilt against 7; exact sign test p = 0.25; the declared criterion was not met |

What they show together. An expression that fits every example it was shown is often wrong. In the last study
both systems chose the same three wrong expressions; each fits all 36 examples and agrees with the true operation
on 30 further inputs from the same generator, and only inputs drawn another way expose them. More examples of the
same kind mostly turned a wrong answer into no answer, not into a right one. And many searches ended with nothing
found within their limits, which is a limit of what was searched and not evidence that the operation cannot be
expressed.

Each folder holds its protocol, code, tests, saved outputs and a results record (`RESULTS.md`). What a rerun needs
is described in [docs/FOLLOW_UP_STUDIES_20261116.md](docs/FOLLOW_UP_STUDIES_20261116.md). Work still in progress
is not part of this update.

## Development studies completed since 16 November

CORA (Constructive Operator Reasoning Architecture) asks what a solver should change when a rule fails. Can it use the failed examples to build a missing operation or find a better way to describe the input, then use that change on a fresh problem?

Each setting in a controlled study contained a group of generated puzzles about the same hidden measurement, a rule that assigns a number to a 3-by-4 grid of empty and filled squares. Each puzzle used that number to help decide between two labels. One search dropped a candidate as soon as an example contradicted it. The other examined candidates in the same order with the same work allowance. Early rejection recovered the correct measurement in **60 of 98** settings. Fixed search recovered it in **38 of 98**. Neither released a wrong measurement at this stage.

On 392 later tasks, separate puzzles presented after the initial examples that used the same measurement, early rejection gave 132 correct answers and 116 wrong ones. Fixed search gave 93 correct and 99 wrong. The extra 17 wrong answers failed the study’s advance requirement for reliability. On 196 tasks where the measurement changed, early rejection gave 74 correct and 49 wrong, compared with 3 correct and 27 wrong. These are generated tasks. The comparison took 0.79 CPU-hours and used no GPU. The accompanying [summary checker](docs/development_20261124/compare_counts.py) reproduces these comparisons from the [reported counts](docs/development_20261124/aggregate_counts.json).

A separate program-construction pilot tested 14 settings with three ways of searching. Each found one correct operation on the same setting. Eleven settings reached the search limit and two were excluded in each arm. Giving the search its own failure report produced no additional solutions. The pilot used 1.60 CPU-hours and no GPU.

On 200 previously examined ARC training puzzles, a new search over the visible examples released no answers. It took 28.54 CPU-seconds and used no GPU.

These studies are development work following the competition entry. The competition scores belong to the earlier submitted systems.

The competition entry used the checking part of this idea. It kept a rule only if it reproduced all the examples and, when refitted with each example set aside in turn, predicted that example’s answer among its first two choices. When no rule passed, it withheld its answer and the competition software filled the slot with a copy of the input. On Kaggle’s public leaderboard, which scored answers to 120 hidden puzzles, CORA alone scored 0.83%. The hybrid scored 24.03% using our implementation of NVARC, the ARC Prize 2025 solution by Ivan Sorokin and Jean-François Puget. Its neural model supplied the first answer and CORA could replace the second. We could not measure CORA’s contribution on the hidden puzzles. The [research direction](docs/development_20261124/DIRECTION.md) explains what transferred to circuits and biology and how we plan to test new rules.

## Development update, 28 November 2026

On 1,000 published ARC-AGI-2 training puzzles, the November CORA configuration solved **107 whole puzzles**, up from **96** in its preceding checkpoint. With NVARC predictions available, the corresponding count rose from **220 to 226**. On the 120 published evaluation puzzles used in development, the assisted system stayed at **28 whole puzzles and 44 of 172 output grids**. The [dated results and scoring definitions](docs/development_20261128/README.md) explain the comparison and link to the runnable competition entry.

## Further development comparison, 28 November 2026

Expanded symbolic search solved 127 of the 1,000 public training puzzles, up from 115. A fixed search through the same transformations reached the same 127. The neural-assisted system held at 28 of 120 whole puzzles and 44 of 172 grids on the exposed evaluation set. [Counts, comparison and scoring definitions](docs/research_comparison_20261128/README.md)

## Follow-up on training coverage, 28 November 2026

The prespecified symbolic system solved 129 of 1,000 public training puzzles, up from 127. A simpler control matched 129, and an alternative fixed ordering reached 130. The assisted system stayed at 28 of 120 whole puzzles and 44 of 172 output grids on the exposed evaluation. [Paired counts and controls](docs/coverage_followup_20261128/README.md)
