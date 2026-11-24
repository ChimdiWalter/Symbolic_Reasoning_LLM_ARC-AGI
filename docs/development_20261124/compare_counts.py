"""Summarize the published aggregate counts for the controlled search comparison."""
import json
from math import comb
from pathlib import Path


def compare(pair):
    counts = [pair[name] for name in ("early", "fixed")]
    for row in counts:
        if set(row) != {"exact", "wrong", "unanswered"}:
            raise ValueError("Expected three outcome counts")
        if any(type(value) is not int or value < 0 for value in row.values()):
            raise ValueError("Expected nonnegative integer counts")
    total = sum(counts[0].values())
    if total == 0 or total != sum(counts[1].values()):
        raise ValueError("Compared searches require the same nonempty population")
    return {"total": total, "extra_exact": counts[0]["exact"] - counts[1]["exact"],
            "extra_wrong": counts[0]["wrong"] - counts[1]["wrong"]}


def report(data):
    source = data["sources"]
    summary = {name: compare(data[name]) for name in ("sources", "later_recurring", "later_shifted")}
    wins, losses = source["early_only"], source["fixed_only"]
    if any(type(n) is not int or n < 0 for n in (wins, losses)):
        raise ValueError("Invalid paired counts")
    if (wins - losses != summary["sources"]["extra_exact"] or wins > source["early"]["exact"]
            or losses > source["fixed"]["exact"] or source["fixed"]["exact"] + wins > summary["sources"]["total"]):
        raise ValueError("Paired counts disagree with margins")
    n = wins + losses
    summary["source_one_sided_sign_p"] = sum(comb(n, k) for k in range(wins, n+1)) / 2**n
    summary["recurring_wrong_answer_veto_triggered"] = summary["later_recurring"]["extra_wrong"] > 0
    return summary


if __name__ == "__main__":
    path = Path(__file__).with_name("aggregate_counts.json")
    print(json.dumps(report(json.loads(path.read_text())), indent=2))

