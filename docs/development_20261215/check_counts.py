"""Check the aggregate counts of the 15 December 2026 development update, using only the standard library."""
import json
from math import comb
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sign_test(wins, losses):
    """Exact two-sided sign test on discordant episodes, with probability one half under the null."""
    n = wins + losses
    tail = sum(comb(n, i) for i in range(min(wins, losses) + 1))
    return min(1.0, 2 * tail / 2 ** n)


def kept_programs(block):
    versions = block["versions"]
    for name, v in versions.items():
        require(v["correct"] + v["appropriate_withholding"] == v["correct_or_appropriate_withholding"],
                f"{name}: correct answers and withholding credits do not add up")
        require(v["correct_or_appropriate_withholding"] <= block["episodes_run"] <= block["episodes_planned"],
                f"{name}: more successes than episodes")
    keep, fresh = versions["keeping_verified_programs"], versions["fresh_search"]
    # On paired episodes, the difference in successes equals the difference in episodes only one version solved.
    require(keep["correct_or_appropriate_withholding"] - fresh["correct_or_appropriate_withholding"]
            == keep["only_this_version_succeeded"] - fresh["only_this_version_succeeded"],
            "paired differences do not match the totals")
    p = sign_test(keep["only_this_version_succeeded"], fresh["only_this_version_succeeded"])
    require(round(p, 3) == block["reported_sign_test_p_two_sided"], "sign test differs from the reported value")
    earlier = block["earlier_version_same_episodes"]
    print(f'Keeping verified programs against fresh search, {block["episodes_run"]} of {block["episodes_planned"]} '
          f'planned episodes')
    print(f'  correct answers {keep["correct"]} against {fresh["correct"]}; with appropriate withholding '
          f'{keep["correct_or_appropriate_withholding"]} against {fresh["correct_or_appropriate_withholding"]}')
    print(f'  only one succeeded: {keep["only_this_version_succeeded"]} against '
          f'{fresh["only_this_version_succeeded"]}; exact two-sided sign test p = {p:.2f}')
    print(f'  earlier version on the same episodes: {earlier["keeping_verified_programs"]} against '
          f'{earlier["fresh_search"]}')


def measurement_choice(block):
    require(block["problem_types"] * block["problems_per_type"] == block["episodes"], "episode count")
    require(block["checked_episodes"] * block["choices_checked_per_episode"] == block["checked_choices"],
            "checked choice count")
    methods = block["methods"]
    print(f'Measurement choice, {block["episodes"]} simulated episodes')
    for name, v in methods.items():
        require(v["right"] + v["wrong"] + v["nothing"] == block["episodes"], f"{name}: outcomes do not add up")
        require(0 <= v["reference_best_choices"] <= block["checked_choices"], f"{name}: reference-best count")
        for kind in ("near_identical_type", "unidentifiable_type"):
            require(v[kind]["right"] + v[kind]["wrong"] <= block["problems_per_type"], f"{name}: {kind} count")
        hard = v["near_identical_type"]["wrong"] + v["unidentifiable_type"]["wrong"]
        print(f'  {name}: right {v["right"]}, wrong {v["wrong"]}, nothing {v["nothing"]}; reference-best '
              f'{v["reference_best_choices"]} of {block["checked_choices"]}; wrong acceptances in the two hard '
              f'types {hard} of {v["wrong"]} ({hard / v["wrong"]:.0%})')
    exact = methods["design_criterion_exact"]
    for name, v in block["problem_by_problem_against_exact"].items():
        require(exact["right"] - methods[name]["right"] == v["exact_right_other_not"] - v["other_right_exact_not"],
                f"{name}: paired differences do not match the totals")
        print(f'  exact criterion against {name}: right only with the exact criterion {v["exact_right_other_not"]}, '
              f'right only with the other {v["other_right_exact_not"]}')


def main():
    counts = json.loads(Path(__file__).with_name("aggregate_counts.json").read_text(encoding="utf-8"))
    kept_programs(counts["kept_programs_vs_fresh_search"])
    measurement_choice(counts["measurement_choice"])


if __name__ == "__main__":
    main()
