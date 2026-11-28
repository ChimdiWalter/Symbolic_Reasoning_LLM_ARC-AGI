# Two more whole training puzzles

A follow-up to the 127-puzzle development checkpoint asked whether CORA could use more of the answers available to its search. The rule specified before scoring solved **129 of 1,000 whole training puzzles** and **135 of 1,076 requested output grids**. It gained two correct outputs, kept every previously correct output and added one wrong answer. Both new correct grids were already available somewhere in the earlier search. The change affected which answers the system could use.

| Public development configuration | Whole training puzzles / 1,000 | Exact training outputs / 1,076 |
| --- | ---: | ---: |
| Starting symbolic system | 127 | 133 |
| Prespecified symbolic system | 129 | 135 |
| Simpler shared-rule control | 129 | 135 |
| Alternative fixed-order control | 130 | 136 |
| Starting neural-assisted system | 233 | 243 |
| Prespecified neural-assisted system | 234 | 244 |

A correct output must match in dimension and in every cell with either allowed answer. A whole puzzle requires every requested grid to be correct. The best control is shown separately because choosing a configuration after reading these results overstates how well it would generalize. On the previously used 120-puzzle evaluation set the assisted system again solved **28 whole puzzles and 44 of 172 grids**. The official public Kaggle scores for the original entries are 24.03% for H and 0.83% for O+ v2.

[Earlier development comparison](../research_comparison_20261128/README.md) · [Machine-readable aggregate counts](aggregate_counts.json) · [Competition entries and submission IDs](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/arc2026-paper-20261109/kaggle_entries)
