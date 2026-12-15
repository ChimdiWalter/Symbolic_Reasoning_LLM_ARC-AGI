# CORA development results, 15 December 2026

CORA (Constructive Operator Reasoning Architecture) writes small programs, keeps one only when it passes its checks, and declines to answer otherwise. Its current research question is whether it can learn from its own failures: notice what is missing, change its approach, check the change, and reuse what it learned. This update reports two development comparisons from December. Both use invented or simulated data generated for development. Neither uses ARC evaluation puzzles, and neither is a registered or scored result. Both findings are negative or inconclusive, and they are published for that reason.

## Keeping verified programs had no demonstrated advantage over fresh search

One version of CORA keeps the programs it has verified on earlier invented grid puzzles and tries them on later ones. The other searches afresh on every puzzle with an optimized search, starting from the same primitive operations. Both run under the same work limits.

| Invented grid puzzles, 144 development episodes | Keeping verified programs | Fresh search |
|---|---:|---:|
| Correct answers | 92 | 88 |
| Correct answers or appropriate withholding | 119 | 115 |
| Episodes in which only this version succeeded | 23 | 19 |

Appropriate withholding means declining to answer when no correct answer was available. Each version received 27 such credits. On the 42 episodes in which only one version succeeded, an exact two-sided sign test gives p = 0.64. The comparison establishes neither a difference nor equivalence. The plan had 240 episodes. A compute limit stopped it after 144, and the other 96 have not been run.

An earlier version scored 89 against fresh search's 115 on the second measure, on the same 144 episodes. The later round re-measured the work limit per puzzle under corrected cost accounting, raising it from 400 to 1,000 units under the study's work accounting. It changed other settings at the same time, so the improvement cannot be assigned to any single change.

## Choosing measurements exactly did not make accepted mechanisms more accurate

In simulated enzyme-kinetics problems, CORA chooses the next measurement and then either accepts a mechanism class for the rate law or accepts nothing. Three ways of choosing the next measurement were compared on the same 1,100 simulated episodes (100 problems in each of 11 problem types), from the same starting readings.

| 1,100 simulated episodes | CORA's binned information measure | Design criterion, sampled estimate | Same criterion, computed exactly |
|---|---:|---:|---:|
| Accepted the right mechanism class | 683 | 688 | 680 |
| Accepted a wrong mechanism class | 213 | 233 | 228 |
| Accepted nothing | 204 | 179 | 192 |
| Chose the reference-best measurement, of 880 checked choices | 807 | 695 | 880 |

The design criterion is an expected-information measure for telling mechanism classes apart. The sampled version estimates it by nested Monte Carlo sampling, and the exact version computes it by numerical integration. A reference-best choice is the measurement that a fine-grid calculation of the same criterion ranks first. It was checked for the first four choices in 220 episodes, and it favors the exact version by construction. An independent recount found 806 instead of 807 for CORA's binned measure, a one-choice difference from the threshold for ties.

The exact version matched the fine reference at every checked choice, but accuracy did not improve. Compared problem by problem, the exact version was right where the binned measure was not on 8 problems, and the reverse held on 11. Against the sampled estimate the counts were 15 and 23.

About three quarters of the wrong acceptances came from two problem types designed to be hard: pairs of nearly identical mechanisms, and problems built so that the data usually cannot identify the mechanism. In 87 of the 100 problems of the second type, at least one other class fits within the study's one-noise-level tolerance at all 19 available measurement points, even when the values themselves contain no noise. On that type all three methods accepted a mechanism in 99 or 100 of the 100 problems, and none was right. Better measurement choice does not address this. The open problem is recognizing when the evidence cannot separate the candidates, and then accepting nothing.

## Check the update

From the root of this release, use Python 3 to check the reported counts.

```sh
python3 -IB docs/development_20261215/check_counts.py
```

The script reads the published aggregate counts, checks that they add up, and recomputes the sign test, the problem-by-problem differences and the share of wrong acceptances in the two hard problem types. The development runs themselves are not part of this release. [Aggregate counts](aggregate_counts.json) · [Checker](check_counts.py)

Explore the [CORA Scientific Discovery Studio](https://chimdiwalter.github.io/Symbolic_Reasoning_LLM_ARC-AGI/) for separate, precomputed simulated examples.
