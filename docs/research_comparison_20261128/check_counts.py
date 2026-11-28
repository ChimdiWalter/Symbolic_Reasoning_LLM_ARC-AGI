"""Check the published aggregates using only the Python standard library."""
import json
from pathlib import Path

data = json.loads(Path(__file__).with_name("aggregate_counts.json").read_text())
training = data["training"]
before = training["previous_symbolic"]
after = training["expanded_symbolic"]
assert after == training["complete_fixed_search"]
for setting in [*training.values(), data["exposed_evaluation"]]:
    assert setting["pass2"] + setting["wrong"] + setting["abstain"] == setting["outputs"]
    assert setting["whole"] <= min(setting["tasks"], setting["pass2"])
delta = data["paired_symbolic"]
assert after["pass2"] - before["pass2"] == delta["gained"] - delta["lost"]
assert after["wrong"] - before["wrong"] == delta["wrong_additions"]
print(f"Training: {before['whole']} to {after['whole']} whole puzzles; fixed search {training['complete_fixed_search']['whole']}.")
ev = data["exposed_evaluation"]
print(f"Exposed evaluation: {ev['whole']}/{ev['tasks']} whole puzzles, {ev['pass2']}/{ev['outputs']} exact grids.")
