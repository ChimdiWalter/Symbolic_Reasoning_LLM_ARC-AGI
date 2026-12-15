# CORA for ARC-AGI-2

CORA, the Constructive Operator Reasoning Architecture, searches for small programs that explain examples. This release applies it to ARC-AGI-2. Each puzzle shows a few input and output grids and asks for the output on a new grid.

## Latest updates

- **December 2026 development results.** Two comparisons on invented and simulated data, both negative or inconclusive. Keeping verified programs showed no demonstrated advantage over a fresh search, and choosing measurements exactly did not make the mechanisms accepted in simulated enzyme kinetics more accurate. [Results, counts and checker](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/cora-arc2026-public-2026-12-15/docs/development_20261215)
- **CORA Scientific Discovery Studio.** An interactive page of precomputed simulated cases. It is a showcase, not the research engine. [Open the Studio](https://chimdiwalter.github.io/Symbolic_Reasoning_LLM_ARC-AGI/)
- **November 2026 development results.** Search and training-coverage comparisons on the public ARC-AGI-2 training puzzles, listed in the dated updates at the end of this page.

## How the solver works

CORA represents a grid with objects and typed operations. Candidate programs run on every example. The acceptance checks replay the examples and test whether a search with one example held aside can recover its answer. When the checks leave insufficient evidence, CORA abstains. The competition submission fills its required slot with a copy of the input when the symbolic solver abstains.

A separate study used failed demonstrations to describe a missing operation, then searched for a replacement with the required behavior. The technical report explains the construction study and its limits. The scored CORA-only entry used the checking pipeline. [Technical report](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/cora-arc2026-public-2026-11-24/paper/final_20261108/CORA_ARC_PAPER.pdf)

## Results and limitations

| Test | Result | Scope |
| --- | --- | --- |
| CORA-only ARC Prize entry | **0.83%** on the public leaderboard | Leaderboard score for the symbolic entry. |
| Neural entry with CORA on attempt 2 | **24.03%** on the public leaderboard | CORA changed none of the 172 public evaluation predictions in this comparison. Its contribution on the hidden evaluation is unknown. |
| Public ARC-style benchmarks | **295/308** correct among answered outputs on 1D-ARC, **19/20** on Mini-ARC, **44/54** on ConceptARC | Answer coverage was 50%, 13% and 11% respectively. |
| Held-out cell images | Strict CORA made no edits, so its scores equal the baseline | This test provided no evidence of learned transfer. |

The report and results page explain the evaluation sets, controls and failure cases. [Published results](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/cora-arc2026-public-2026-11-24/docs/RESULTS.md)

## Run the public demonstration

Start with the CORA-only CPU notebook and the public evaluation recipe. The pinned instructions specify the environment, how to rerun the saved notebook locally or on Kaggle, and how to check its output. The separate scorer can also check the frozen predictions against a copy of ARC's evaluation solutions. [Notebook and scorer instructions](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/cora-arc2026-public-2026-11-24/kaggle_entries/README.md#how-to-rerun)

```sh
python3 kaggle_entries/score_rehearsal.py --solutions PATH/TO/arc-agi_evaluation_solutions.json
```

Run that command from the public repository root. It checks saved predictions. To generate predictions, follow the notebook's rerun instructions.

## Release scope

The public release focuses on ARC grid reasoning and the associated studies. [CORA Scientific Discovery Studio](https://chimdiwalter.github.io/Symbolic_Reasoning_LLM_ARC-AGI/) is a separate, precomputed showcase for comparing scientific explanations and choosing informative measurements in simulations. The newer shared reasoning architecture is also separate from this public release.

## Earlier research log

The dated updates below are kept as first published. Where they differ from the summary above, the summary above is current.

# The Learner Must Re-Derive
### Certified program induction and failure-driven language extension for ARC-AGI-2 (CORA)

**Status, 18 October 2026.** The base reasoner solves **185 of the 1,000 ARC-AGI-2 training tasks** with
procedure-level certificates (v23, sealed 19 August 2026). Its official Kaggle ARC-AGI-2 public score is
**0.00**.

## Independent research update — 30 October 2026

The official native CORA and CORA-FHR public scores remain **0.00**. The separate **27.64** result is a reproduction of NVARC's neural pipeline, not a CORA grammar-learning gain. The sealed v23 **185/1,000** result above belongs to its August configuration; the later studies do not replace or extend that score.

The delivery branch now contains a [reviewed research checkpoint](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/docs/research_checkpoint_20261030/README.md) and a [standalone synthetic audit](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/arc2026-sprint/research/cora_synthetic_audit_20261030). R16 automatically learned an executable macro, but all eleven search arms scored **0/8** on development-synthetic compositions. Changing the call prior altered ordering without finding a fitting program; authentic and placebo failure policies chose the same view. No causal failure benefit was established.

The separate R17 constructor used demonstration constraints over a shared 685-program language. All four priorities solved **6/6** development-synthetic queries under raw ceilings; under the matched cost prefix, strong static scored **5/6**, learned **4/6**, and shuffled and neutral **6/6**. This is working bounded construction. It does not establish learned-priority gain, an isolated constructor-versus-flat-search effect, independent ARC confirmation or universality. Its [aggregate result](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/docs/research_checkpoint_20261030/R17_RESULT.json) discloses the missing retained-input hash artifact and query-audit limitations. R17 code is not included in the R16 export.

The synthetic export's nine hashes and Python syntax were verified without rerunning the closed study. Its opt-in portable full runner remains untested at this checkpoint. No model weights, ARC datasets or account artifacts were added. Local GPU operational checks and the planned private C4 rehearsal are separately scoped; completion counts do not establish correctness or model eligibility.

See the delivery branch's [current overview](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/README.md), [competition writeup](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/kaggle/writeup.md), and [study-specific claim ledger](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/CORA_SUMMIT_CLAIM_LEDGER_20261017.md). The [7 October project map][map], [main paper drafts](paper/), and findings below retain their historical configurations and scopes. There is no single new publication-ready manuscript implied by this update.

## Historical overview — 18 October 2026

Since 7 October the work has followed two lines:
- **Measuring** where the reasoner fails on real tasks: it memorizes demonstration-fitting programs.
- **Building the missing rule** with CORA-FHR, a typed grammar of executable growth operators, installed
  reversibly and rebuilt in every leave-one-out fold.

What that shows so far:
- CORA-FHR constructs and verifies a missing single-step operator on a synthetic task.
- **Failure-blind controls do just as well.** On 60 real training tasks it adds no certified answer.
- A separately labelled reproduction of the public NVARC neural pipeline (not CORA) scores **27.64**.
- The CORA-FHR research entry (`57354496`) submitted on 18 October has a public score of **0.00**.
- **No new independently confirmed real-ARC gain from learned or constructed grammar has been established.** A narrowly selected in-sample witness and its failed generalization follow-up are separately recorded in the sprint claim ledger.

| | result | when | evidence |
|---|---|---|---|
| base reasoner, 1,000 training tasks | 185 certified (18.5%; 19.9% with two attempts) | sealed 2026-08-19 | `paper/`, `RUN_HISTORY.md` |
| base reasoner, public evaluation | 0 of 120 locally; Kaggle public score 0.0 at the first submission (12 July) | Jul-Aug 2026 | `RUN_HISTORY.md` |
| closed loop on synthetic tasks (v1.9) | 27 of 30 complete witnesses against 12; 237 of 239 certified outputs correct | 2026-10-07 | [result record][v19] |
| failure funnel, 60 real training tasks (object branch, frozen assets) | 6 certified, all correct; 26 memorized fits (27 without assets); with the check off, 8 correct and 25 wrong | 2026-10-14 | [funnel][funnel] |
| CORA-FHR, synthetic witness | `ring(8)[part_minority]` built, 3 of 3 folds, correct, removal ablation; failure-blind controls match it; a mixed-coverage pilot failed its frozen stop rule | 2026-10-14/15 | [FHR results][fhr] |
| CORA-FHR on 60 real training tasks | 0 new certificates (failure-blind 0; frozen native 6; matched extra search 7); 0 wrong, 0 lost | 2026-10-15 | [entry log][fhrlog] |
| Kaggle official, public board | native v23 0.00; NVARC Qwen3-4B reproduction (NEURAL_TTT_BASELINE, not CORA) 27.64; CORA_FHR_V1 (57354496) 0.00 | Oct 2026 | [neural log][nlog], [entry log][fhrlog] |
| real ARC causal pilot (120 tasks) | frozen; not run | | [data audit][pilot] |
| new 1,000-task training run | not started; blocked until the pilot produces a real witness | | [project map][map] |
| Step B, durable semantic invention | running since 2026-08-25; no verdict | | `level4_stepB/` |

## The question

Ordinary learning adjusts weights; ordinary search looks for a program
inside a fixed language. CORA tests a third move:

    reason -> fail -> observe the failure -> construct a new rule e
      -> verify it -> install it for this task (K -> K + {e}) -> reason again

A rescue counts only as a complete **B/P/U/L/T/A witness**, all six at once:

- **B**: the baseline reasoner fails the task;
- **P**: a new rule is produced and selected;
- **U**: the winning program uses it;
- **L**: leave-one-out passes, with the proposal rebuilt in every fold;
- **T**: the held-out test answer is exact;
- **A**: without the rule the gain disappears, even with three times the
  search budget.

A better score, a faster search or the reconstruction of a known operator is
not enough.

## Latest findings: 8 to 18 October 2026

Everything below lives on the [`arc2026-sprint`][sprint] branch, which has its own README.

| step | question | answer | key numbers |
|---|---|---|---|
| failure funnel | where does the native reasoner fail on 60 real training tasks? | it memorizes | object branch: 6 certified, all correct, and 26 memorized fits; a correct candidate exists on 8; three times the search repairs none |
| CORA-FHR | can the reasoner build, install and verify a missing operation? | yes, on one synthetic task | single-step `ring(8)[part_minority]`, 3 of 3 folds, correct, gain removed with the operator. The planted second step was vacuous ([degeneracy audit][degen]) |
| E vs C′ | does the failure record cause the gain? | not shown | the information-matched failure-blind C′ equals E on every synthetic growth task |
| mixed-coverage pilot | does the failure record pick the right correction when native explains only some objects? | stop rule failed | size-only tasks: E proposed the right operator 3 times vs 0 for the blind controls, but native rejected it each time; colour tasks: colour clustering matched E ([pilot][mix]) |
| FHR on real tasks | does it add answers on the 60 real tasks? | no | 0 certificates; matched search +1 over frozen native |
| NVARC complementarity | does adding CORA to the NVARC baseline help? | no | CORA solves nothing NVARC misses; filling empty slots adds 0 and loses 1 ([audit][comp]) |
| guarded construction | can a rule that says *where* it applies solve a real task? | yes, once (in-sample) | ka95aa62f67d9 solved: colour-1 objects ray north-west, others south-east; 3 of 3 folds; a failure-blind constructor found the same rule; a 10-case frozen pilot gives failure record 2 vs blind 1 (+1 abstention), not a causal result |
| Kaggle research entry | does the full CORA-FHR loop run on unseen tasks? | runs; public score 0.00 | committed run 5.9 h; FHR ran on 62 of 240 stand-in tasks and committed 0; submitted as 57354496 |

**Not shown:**
- that failure evidence causes a correctness gain over an equally equipped failure-blind control;
- any independently confirmed real-ARC gain from a learned or constructed rule;
- biological transfer, which remains a proposal.

## Latest findings: the delivery sprint (23 September to 7 October 2026)

Every step was preregistered and hashed before its data existed, each freeze
got one adversarial review, and errata were recorded before any outcome. The
code, protocols and records are on the [`arc2026-sprint`][sprint] branch.

| step | question | answer | key numbers |
|---|---|---|---|
| failure-frontier audit | does the real engine record its own failures? | no, then repaired | no usable evidence on 12 of 12 tasks; after two repairs, 8 of 12 (the preregistered threshold) |
| v1.2 corpus | can a failure-to-rule training set be built? | yes | 215 episodes, 11 of 11 gates |
| scorer fit and diagnosis | does failure evidence help choose the rule? | no | beats shuffled evidence, not the demonstrations; the corpus could not answer |
| v1.3 contrastive corpus | can the failure summary separate two close targets? | no | 0.470 against an exact null of 0.429 |
| v1.4 localization | with identical inputs, where does target information live? | yes, but weaker than the demonstrations | 0.565 against 0.5; demonstrations alone 0.664 |
| v1.5 selection | does failure evidence add to the demonstrations? | no | 0.585 against 0.591, 288 groups |
| v1.6 bounded repair | does a candidate's **effect** on the failed reasoner add to them? | yes (hybrid) | 0.641 against 0.580 on 136 ambiguous groups, p 3.8e-5 |
| v1.7 compiler | can a selected rule become a production of the same engine? | yes | 6 of 6 accepted, used, exact; 3x-budget baseline 0 of 6 |
| v1.8 no-oracle proposer | can the rule come from the engine's own failure? | specific, not end to end | beats transplanted and blind failure evidence 13 to 0 and 7 to 0; complete witnesses 11 of 30 (15 required) |
| v1.9 engine stability | why did the engine reject produced rules on six-pair folds? | one cause, repaired | all 145 development rejections traced to two native heuristics re-applied inside its own leave-one-out; prospectively, witnesses 27 of 30 against 12 |

What we take from it:

1. **Failure is useful as an intervention target, not as a description.**
   Passive summaries of the failure never beat the demonstrations (v1.2 to
   v1.5). Measuring what each candidate rule does to the failed reasoner did
   (v1.6).
2. **The bottleneck moved from the proposer to the reasoner's own
   acceptance.** The proposer chose correctly from the failure (v1.8); the
   engine then rejected its choice for a mechanical reason that one generic,
   prospectively tested repair removed (v1.9).
3. **The engine does not tell right rules from wrong ones.** The repaired
   engine accepted every wrong installed rule it was given (5 of 5 with seven
   demonstrations, 28 of 28 with four). On real tasks correctness has to come
   from selection, held-out checks and abstention, so the real pilot is built
   around abstaining when the evidence is thin.

**Not shown:** any real ARC task solved by a constructed rule; any training
score above 185; any evaluation success; semantic invention or
self-improvement. Every sprint result is synthetic, and v1.9 is limited to
rules whose table keys are witnessed at least twice, which the synthetic
corpus guarantees by construction.

## The foundation: procedure-level certificates (v23 engine)

A task counts as solved only if the **entire learning procedure, re-run from
N-1 of its training examples, independently re-derives a program that solves
the held-out example, on every fold.** The certificate validates the learner,
not the artifact: a lucky program cannot pass, because luck does not re-run.

- **Certificates separate rule from coincidence.** On training tasks,
  certified programs were right on the hidden test 40 times in 42; programs
  that fit every example but failed leave-one-out were right 37 times in 201.
  Remove the gate and precision falls to 0.18; weaken it to render-only
  verification and it falls to zero. Off-distribution the calibration is
  poor (0 of 11 on an evaluation development split), and most evaluation
  tasks need rules the engine's language cannot express.
- **Graduated certificates.** A syntactic lattice over parameter expressions
  (relational > feature > induced map > constant) predicts hidden-test
  correctness monotonically (0.92 to 0.09) with no test access.
- **The system invents its own primitives.** Residual pixels its best
  programs cannot explain are mined, clustered and fit by candidate cell-set
  functions, admitted only if they reproduce held-out residuals exactly. With
  the hand-added primitives deleted, the miner **reinvented them blind and
  re-certified the same task** (experiment E10).
- **Zero-parameter derived programs** count every value off the scene at
  render time; one certified a task outside the exemplars that motivated it.
- **The gate crosses learner classes.** Applied to a per-task neural learner
  retrained per fold, it separated right from wrong answers perfectly
  (n = 37).

![Triangulation](assets/triangulation.png)

![Self-extension ladder](assets/ladder.png)

## Branches

| branch | contents |
|---|---|
| `main` | the v23 certified engine (`geocat_arc/`), the engine paper (`paper/`), the Kaggle package, the frozen Step-B substrate, and the full chronology `RUN_HISTORY.md` |
| [`cora-tti-dev`][tti] | the CORA-TTI program (31 August to 15 September): runtime emulator, typed failure graph, test-time invention attempts, transfer and abstraction studies, and the frozen Capability-Growth Gate protocol for Step B. Commit `e5ef8b5` is the snapshot under which its v2 census was reconstructed. |
| [`arc2026-sprint`][sprint] | the ARC Prize 2026 delivery workspace (23 September onward): the v1.2 to v1.9 experiment chain with every protocol, result, review and erratum, the [competition writeup](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/kaggle/writeup.md), claim ledger, real ARC pilot design, independent research checkpoint, and the [historical project map][map]. Its code imports `cora_tti` and `cora_parent` from `cora-tti-dev` at `98d71a7`. |

## Timeline

| when | what | key number |
|---|---|---|
| Dec 2025 | first prototype: program language, language-model hints, learned ranking | prototype only |
| Apr 2026 | restart as a research program on synthetic worlds | falsification nearly eliminated false rules |
| May-Jun 2026 | real ARC, solver portfolio, module audit, object engine started | 67 of 1,000; 0 false positives in 480 audit runs |
| Jul 2026 | sealed runs with certificates; first Kaggle submission | 151 to 173 of 1,000; Kaggle 0.0 |
| Aug 2026 | generated rules, primitives reinvented from residuals, v23 sealed | **185 of 1,000** |
| Aug 2026 | CORA adopted; Step B frozen and launched | no verdict yet |
| Sep 2026 | test-time invention attempts, transfer and abstraction studies | DEV-60 0.0; 0 of 1,500 targets admitted; no reach gain |
| Sep-Oct 2026 | delivery sprint v1.2 to v1.9 | 27 of 30 synthetic end-to-end witnesses |

Tried and dropped, each with its recorded diagnosis: language-model hints and
learned ranking, a world-model reranker (worse than none), a vision probe (at
chance on two of three questions), a small recursive network (memorized), a search-guide network, a
per-task compression solver (37 of 40 training fits, 2 of 40 tests), generic
test-time schemas, learned abstraction selection (did not replicate; reach
unchanged at 188 of 256), abstraction transfer, and passive failure
descriptors as a selection signal.

## Road ahead

1. Freeze and run the real ARC causal pilot once, seeking the first complete
   B/P/U/L/T/A witness on a real training task, with abstention as a scored
   outcome.
2. Only if it succeeds: bounded real-task development, a frozen 1,000-task
   characterization, the 60-task DEV split, a final freeze, then the
   protected 60-task HOLDOUT.
3. ARC Prize 2026 calendar: entry deadline 26 October, final code 2 November,
   Paper Award 8 November. Paper results will come from the leaderboard and
   the public evaluation, not the training set.

## Repository map (`main`)

| Path | Contents |
|---|---|
| `geocat_arc/object_reasoning/` | the certified induction engine (segmentation, correspondence, delta vocabulary, generative programs, derived-pattern and ray modes, generator mining) |
| `level4_blind_runtime/` | the frozen typed runtime and search used by the blind invention experiment |
| `level4_stepB/` | the frozen Step-B substrate: generic constructor inventory, learner lattice, witness generator |
| `docs/` | design documents, frozen experiment designs, roadmaps |
| `paper/` | engine paper (`DRAFT.md`) and LaTeX build (`latex/main.pdf`, 10 pp) |
| `kaggle/` | competition package: writeup, cover image, dataset build, submission checklist |
| `scripts/` | harness runners, diagnosis and trace tooling, Step-B runner, gates and audits, paper table generation |
| `tests/` | per-round regression and certification tests (engine suite 500+) |
| `RUN_HISTORY.md` | the complete experimental chronology from April 2026, including every negative result |
| top-level scripts | the December 2025 prototype and early research code, kept for the record |

## Reproducing the numbers
All headline figures for the v23 engine regenerate from disk artifacts:
```bash
python3 scripts/paper_tables.py     # -> outputs/paper_tables.json
```
Full 1000-task chain (offline, CPU):
```bash
export ARC_DIHEDRAL_FRAMES=45 ARC_GENERATIVE=1 ARC_PATTERN_DERIVE=1
python3 scripts/run_unified_harness.py --workers 16 --out-dir outputs/run --run-id repro
```
The sprint experiments are reproduced from the `arc2026-sprint` branch; each
protocol in its `docs/` names its frozen manifest, scripts and verifier.

[sprint]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/arc2026-sprint
[tti]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/cora-tti-dev
[map]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/docs/PROJECT_MAP.md
[v19]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/ITEM2_V19_PROSPECTIVE_RESULT_20261007.md
[pilot]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/REAL_ARC_PILOT_V1_DATA_AUDIT.md
[funnel]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/CORA_FAILURE_FUNNEL_20261014.md
[fhr]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/CORA_FHR_DEV_RESULTS_20261014.md
[fhrlog]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/KAGGLE_CORA_FHR_V1_LOG_20261015.md
[nlog]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/KAGGLE_NEURAL_V1_LOG_20261013.md
[degen]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/CORA_FHR_DEGENERACY_AUDIT_20261014.md
[mix]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/CORA_FHR_MIX_DESIGN_20261014.md
[comp]: https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/records/NVARC_CORA_COMPLEMENTARITY_AUDIT_20261014.md

## Update, 16 November 2026

This page describes the project as of October 2026 and is kept as written. The current public state is on the
branch [`arc2026-sprint`](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/arc2026-sprint):

- the ARC Prize 2026 submission of 9 November 2026 (paper, Kaggle entries and their code), fixed at the tag
  `arc2026-paper-20261109`;
- four follow-up studies of 13 to 15 November 2026 on rebuilding removed library operations from examples by
  plain search, with no neural model. Three of them are comparison studies, and none met its declared benefit
  criterion. All four are reported in full, with protocols, code, saved outputs and results records. The README
  of that branch gives the numbers.

## Update, 24 November 2026

CORA (Constructive Operator Reasoning Architecture) asks what a solver should change when a rule fails. Can it use the failed examples to build a missing operation or find a better way to describe the input, then use that change on a fresh problem?

The competition entry used the checking part of this idea. It kept a rule only if it reproduced all the examples and, when refitted with each example set aside in turn, predicted that example’s answer among its first two choices. When no rule passed, it withheld its answer and the competition software filled the slot with a copy of the input. On Kaggle’s public leaderboard, which scored answers to 120 hidden puzzles, CORA alone scored 0.83%. The hybrid scored 24.03% using our implementation of NVARC, the ARC Prize 2025 solution by Ivan Sorokin and Jean-François Puget. Its neural model supplied the first answer and CORA could replace the second. We could not measure CORA’s contribution on the hidden puzzles.

In a separate study of generated 3-by-4 grids, a setting grouped puzzles built around one hidden measurement, a rule that assigns a number to a grid. Rejecting a candidate as soon as an example contradicted it recovered the measurement in 60 of 98 settings, against 38 for fixed search with the same work allowance. When the solvers used what they had found on 392 further puzzles sharing those measurements, early rejection also gave 17 more wrong answers and missed the study’s reliability requirement. A program-construction pilot produced no additional solutions. A separate check on 200 previously examined ARC training puzzles released no answers. The [development results](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/arc2026-sprint#development-studies-completed-since-16-november) and [research direction](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/docs/development_20261124/DIRECTION.md) explain the comparisons and the evidence for transfer beyond puzzles.

## Development update, 28 November 2026

On 1,000 published ARC-AGI-2 training puzzles, the November CORA configuration solved **107 whole puzzles**, up from **96** in its preceding checkpoint. With NVARC predictions available, the corresponding count rose from **220 to 226**. On the 120 published evaluation puzzles used in development, the assisted system stayed at **28 whole puzzles and 44 of 172 output grids**. The [dated results and scoring definitions](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/cora-arc2026-public-2026-11-28/docs/development_20261128/README.md) explain the comparison and link to the runnable competition entry.

## Further development comparison, 28 November 2026

Expanded symbolic search solved 127 of the 1,000 public training puzzles, up from 115. A fixed search through the same transformations reached the same 127. The neural-assisted system held at 28 of 120 whole puzzles and 44 of 172 grids on the exposed evaluation set. [Counts, comparison and scoring definitions](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/docs/research_comparison_20261128/README.md)

## Follow-up on training coverage, 28 November 2026

The prespecified symbolic system solved 129 of 1,000 public training puzzles, up from 127. A simpler control matched 129, and an alternative fixed ordering reached 130. The assisted system stayed at 28 of 120 whole puzzles and 44 of 172 output grids on the exposed evaluation. [Paired counts and controls](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/blob/arc2026-sprint/docs/coverage_followup_20261128/README.md)

## Development update, 15 December 2026

Two December development comparisons used invented or simulated data generated for development. Neither used ARC evaluation puzzles, and neither is a registered or scored result. On 144 invented grid-puzzle episodes, a version that keeps the programs it has verified answered 92 correctly, against 88 for an optimized fresh search. On the measure that also credits appropriate withholding (119 against 115), the two versions differed on 42 episodes, and an exact two-sided sign test gives p = 0.64. The comparison was inconclusive: neither a difference nor equivalence is established. In 1,100 simulated enzyme-kinetics episodes, computing a measurement-choice criterion exactly did not make accepted mechanisms more accurate: 680 right and 228 wrong, against 683 and 213 for CORA's binned measure. About three quarters of the wrong acceptances came from two problem types designed to be hard, including problems where the data usually cannot identify the mechanism. [Results, aggregate counts and checker](https://github.com/ChimdiWalter/Symbolic_Reasoning_LLM_ARC-AGI/tree/cora-arc2026-public-2026-12-15/docs/development_20261215) · [CORA Scientific Discovery Studio](https://chimdiwalter.github.io/Symbolic_Reasoning_LLM_ARC-AGI/)
