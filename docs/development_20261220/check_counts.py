"""Check the aggregate counts of the 20 December 2026 development update. Standard library only.
Usage: python3 check_counts.py   (reads aggregate_counts.json beside this file)"""
import json, math, os

c = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "aggregate_counts.json")))
d, h, k = c["development"], c["held_apart"], c["comparison"]

def fisher_two_sided(a, b, x, y):
    """Two-sided Fisher exact test for the table [[a, b], [x, y]]: sum of tables no more likely than the observed."""
    row, col, n = a + b, a + x, a + b + x + y
    def p(i): return math.comb(col, i) * math.comb(n - col, row - i) / math.comb(n, row)
    lo, hi, obs = max(0, row + col - n), min(row, col), p(a)
    return sum(p(i) for i in range(lo, hi + 1) if p(i) <= obs * (1 + 1e-9))

r = d["right_and_wrong_releases"]
assert r["3.2 million work units"]["version_2"]["right"] - r["3.2 million work units"]["version_1"]["right"] == d["version_2_over_version_1"]["right_gained"]
assert r["6.4 million work units"]["version_2"]["right"] - r["6.4 million work units"]["version_1"]["right"] == d["version_2_over_version_1"]["right_gained"]
assert r["6.4 million work units"]["version_3"]["right"] - r["6.4 million work units"]["version_2"]["right"] == d["version_3_over_version_2"]["6.4 million work units"]["right_gained"]
assert r["3.2 million work units"]["version_3"]["right"] - r["3.2 million work units"]["version_2"]["right"] == d["version_3_over_version_2"]["3.2 million work units"]["right_gained"]
assert all(v["wrong"] == d["shared_wrong_releases"]["releases"] for b in r.values() for v in b.values())
assert h["puzzles_outside_the_development_roster"] - h["excluded_with_only_two_demonstrations"] == h["puzzles"]
assert sum(h["outcomes_as_labelled_by_the_solver"].values()) == h["folds"]
dev, held = k["development_version_3_at_6.4_million"], k["held_apart"]
assert dev == r["6.4 million work units"]["version_3"]
assert held == {x: h["outcomes_as_labelled_by_the_solver"][x] for x in ("right", "wrong")}
p = fisher_two_sided(dev["right"], dev["wrong"], held["right"], held["wrong"])
assert round(p, 4) == k["fisher_exact_two_sided_p_rounded"], p
dev_rel, held_rel = dev["right"] + dev["wrong"], held["right"] + held["wrong"]
print(f"precision among releases: development {dev['right']}/{dev_rel} = {dev['right'] / dev_rel:.1%}, "
      f"held apart {held['right']}/{held_rel} = {held['right'] / held_rel:.1%}")
print(f"coverage: development {dev_rel}/{d['folds']} = {dev_rel / d['folds']:.1%}, held apart {held_rel}/{h['folds']} = {held_rel / h['folds']:.1%}")
print(f"two-sided Fisher exact p = {p:.5f}")
print("all counts check")
