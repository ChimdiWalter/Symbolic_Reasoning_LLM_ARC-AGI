# Which change helped CORA solve more training puzzles?

On 1,000 published ARC-AGI-2 training puzzles, the expanded symbolic system solved **127 whole puzzles**, up from 115 in the immediately preceding configuration. It kept every previously correct output. Searching the same set of transformations in a fixed order to completion also solved 127. The additional transformations explain the measured improvement on this set. The comparison leaves open whether learning can discover useful transformations on new puzzle families.

| Local development comparison | Whole puzzles | Exact output grids |
| --- | ---: | ---: |
| Symbolic system before expansion | 115 / 1,000 | 121 / 1,076 |
| Expanded symbolic system | 127 / 1,000 | 133 / 1,076 |
| Fixed search over the same transformations to completion | 127 / 1,000 | 133 / 1,076 |
| Neural-assisted system before expansion | 228 / 1,000 | 238 / 1,076 |
| Neural-assisted system after expansion | 233 / 1,000 | 243 / 1,076 |
| Neural-assisted system on the exposed evaluation puzzles, before and after | 28 / 120 | 44 / 172 |

A puzzle can ask for several output grids. An output counts when either of the two permitted answers matches its size and every cell. A whole puzzle counts only when all its output grids are correct. On training, the expanded symbolic system supplied answers for 136 grids, got 133 correct, and abstained on 940. Of the newly answered grids, twelve were correct and two were wrong. The assisted system starts from a different set of answers, so the improvements in the two rows cannot be added.

The earlier 28 November release reported 107 whole training puzzles for the symbolic system and 226 with neural assistance. The immediate comparison above starts from subsequent development checkpoints. The official public Kaggle scores remain 0.83% for O+ v2 (submission 57902131) and 24.03% for H (57867631). Those scores belong to the competition versions. [Earlier development release](../development_20261128/README.md) · [Tagged competition packages](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/arc2026-paper-20261109/kaggle_entries) · [NVARC](https://github.com/1ytic/NVARC)

## Comparing a public baseline

Tufa Labs' published evaluation archive contains the same 120 puzzle identifiers as our local evaluation. It contains 167 output requests, and ours contains 172. Matching the puzzle identifier, new input grid and ordered worked examples leaves 164 requests in common. For a future head-to-head comparison, use that intersection, the same model and a matched inference budget. No Tufa leaderboard performance was reproduced here. [Tufa Labs' published benchmark](https://github.com/Tufalabs/arc-prize-2026/tree/19a186b0b2cb285e653ab7c8167aa7ec2a993644/arc2/packages/taaf) · [ARC-AGI-2](https://github.com/arcprize/ARC-AGI-2)

The accompanying file records counts for these configurations. Its checker verifies their internal arithmetic. Run `python3 -IB docs/research_comparison_20261128/check_counts.py` from this branch. [Aggregate counts](aggregate_counts.json) · [Checker](check_counts.py)
