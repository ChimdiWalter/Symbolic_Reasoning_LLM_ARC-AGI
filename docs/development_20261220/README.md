# Development update, 20 December 2026: how precise are released answers on puzzles kept apart from the development roster?

All figures are development evidence on the public ARC-AGI-2 training set of 1,000 puzzles. No evaluation data was
used, and nothing here is a competition score.

## How the check works

Each puzzle comes with a few worked examples, called demonstrations. In one fold, one demonstration is held back and
the solver sees the others. The solver may then release one answer for the held-back input, or withhold. A release is
right only if it equals the held-back output exactly. Work is counted in the solver's own deterministic work units. An
answer counts at a budget only if the solver reached it within that budget.

## Development roster: 685 puzzles, 2,224 folds

The solver's rules for when to release were developed on these puzzles. Three successive versions of one stage of the
solver were run at two fixed budgets:

| Budget (work units) | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| 3.2 million | 293 right, 8 wrong | 327 right, 8 wrong | 327 right, 8 wrong |
| 6.4 million | 345 right, 8 wrong | 379 right, 8 wrong | 383 right, 8 wrong |

- All three versions make the same 8 wrong releases, on 7 puzzles.
- Version 2 adds 34 right answers on 10 puzzles at either budget, and loses none.
- Version 3 adds 4 more right answers, all on one puzzle, at the larger budget only.

## Puzzles kept apart: 271 puzzles, 893 folds

These puzzles are disjoint from the 685-puzzle development roster. An earlier exploratory census included all 1,000
public training puzzles, these among them, so this comparison is development evidence, not a held-out test. Of the 315
training puzzles outside the roster, 44 have only two demonstrations. They were left out, so that every fold keeps at least two visible demonstrations. Two versions of
the solver gave the same decision on all 893 folds:

| Outcome | Folds |
|---|---|
| Right release | 21 |
| Wrong release | 4 |
| Withheld, because answers that fit the demonstrations disagree | 8 |
| No answer: no fitting program, no defined output, or a puzzle form outside the solver's current language | 860 |

## What it shows

- **Precision**, meaning right answers among releases: 383 of 391 (98%) on the development roster, against 21 of 25
  (84%) on the puzzles kept apart. This is a descriptive comparison of two named runs: version 3 at 6.4 million work
  units on the roster, and the two versions that made identical decisions on the 893 folds kept apart. An unadjusted
  two-sided Fisher exact test on the fold counts gives p = 0.0036. Folds from the same puzzle can be dependent, so
  this p-value is only a rough guide.
- **Coverage**, meaning folds with a release: 17.6% on the development roster, against 2.8% on the puzzles kept apart.
- The release rules were tuned on the roster, so the precision measured there is optimistic. The estimate on the
  puzzles kept apart rests on only 25 releases, and those puzzles were not fully untouched. A claim about precision
  needs puzzles that development never saw. Coverage also falls sharply: on most of the puzzles kept apart the solver
  releases nothing.

## What it does not show

- No result on the ARC-AGI-2 evaluation set.
- No confirmation: these are self-run development checks.

## Check the counts

Run `python3 check_counts.py`. It reads `aggregate_counts.json`, checks every total, and recomputes the percentages and
the Fisher exact test with the Python standard library.
