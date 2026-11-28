# CORA development results, 28 November 2026

CORA studies whether a reasoner can use failure on one problem to improve how it solves another. The published symbolic system writes small candidate programs, checks them against worked examples, and can decline to answer. In the competition hybrid, a neural model supplied the first answer and CORA could contribute a second. The current development comparison asks how many additional puzzles the November system solved using the same public data. [Public system description](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-paper-20261109/README.md) · [NVARC, by Ivan Sorokin and Jean-François Puget](https://github.com/1ytic/NVARC)

## Local ARC-AGI-2 results

| Public dataset | Configuration | Whole puzzles, previous → current | Exact output grids, previous → current |
|---|---|---:|---:|
| Training, 1,000 puzzles and 1,076 grids | CORA without neural predictions | 96 → **107** | 102 → **113** |
| Same training set | CORA with NVARC predictions | 220 → **226** | 230 → **236** |
| Evaluation, 120 puzzles and 172 grids | CORA with NVARC predictions | 28 → **28** | 44 → **44** |

Each puzzle gives worked examples and one or more new input grids. An output counts when an allowed answer matches the expected grid exactly, including its size and every cell. A whole puzzle counts only when every requested output has an exact answer. Both configurations kept every previously correct training answer in this comparison.

The symbolic configuration gained eleven whole training puzzles and the assisted configuration gained six. They had different starting answers, so their gains cannot be added. The public evaluation set was already used in development. It showed no increase. A gain on an independently held puzzle family remains an open research question. The August v23 result of 185 certified training puzzles used a different configuration and certification procedure. Only the paired November checkpoints are compared here.

## Competition entries

| Submitted system | Kaggle submission ID | Public leaderboard score |
|---|---:|---:|
| CORA-only (O+ v2) | 57902131 | 0.83% |
| Neural-assisted (H) | 57867631 | 24.03% |

These scores belong to the competition versions submitted earlier in November. Kaggle scored them on hidden puzzles. The hybrid score alone cannot tell us how many answers the symbolic component contributed. [Tagged competition entries and reproduction instructions](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-paper-20261109/kaggle_entries/README.md)

## Check the update

From the root of this release, use Python 3 to print the reported counts.

```sh
python3 -IB docs/development_20261128/compare_counts.py
```

The script reads the published aggregate counts and prints the paired changes. Replaying the competition solver is a separate operation documented in the tagged entry above. [Aggregate counts](aggregate_counts.json) · [Comparison script](compare_counts.py)

## Run the published symbolic solver on a small puzzle

This example uses the CORA-only competition package at tag `arc2026-paper-20261109`. Two worked examples show a square with one missing corner and its completed output. A third square is the query. The example uses invented grids and requires Python 3 with NumPy.

From a checkout of this release, create a separate working directory at the competition tag and run:

```sh
git fetch origin tag arc2026-paper-20261109
git worktree add --detach ../cora-competition-example arc2026-paper-20261109
cd ../cora-competition-example/kaggle_entries/O_plus_v2_cora-cast-r29-v2-arc-agi-2_v1/embedded
python3 - <<'PY'
from cast_v1 import cast_candidates

def square(size, color):
    full = [[color] * size for _ in range(size)]
    gap = [row[:] for row in full]
    gap[0][0] = 0
    return {"input": gap, "output": full}

query = square(3, 4)
task = {"train": [square(3, 2), square(4, 3)], "test": [{"input": query["input"]}]}
answer = cast_candidates(task)
assert answer == [query["output"]]
print(answer[0])
PY
```

The published solver returns `[[4, 4, 4], [4, 4, 4], [4, 4, 4]]`. This checks the competition package on a single example. The November development totals above are provided as aggregates.
