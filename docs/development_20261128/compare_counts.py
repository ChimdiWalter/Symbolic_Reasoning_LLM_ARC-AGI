"""Print the paired November ARC development results from published aggregate counts."""
import json
from pathlib import Path


def compare(row, puzzles, grids):
    previous = row["previous"]
    current = row["current"]
    for counts in (previous, current):
        whole = counts["whole_puzzles"]
        exact = counts["exact_grids"]
        if not (0 <= whole <= puzzles and whole <= exact <= grids):
            raise ValueError("Invalid whole-puzzle or exact-grid count")
        if exact - whole > grids - puzzles:
            # Each puzzle outside the wholly solved set must miss at least one grid.
            raise ValueError("Too many exact grids for the reported whole-puzzle count")
    whole_gain = current["whole_puzzles"] - previous["whole_puzzles"]
    grid_gain = current["exact_grids"] - previous["exact_grids"]
    return (
        f'{current["whole_puzzles"]}/{puzzles} whole puzzles ({whole_gain:+d}), '
        f'{current["exact_grids"]}/{grids} exact grids ({grid_gain:+d})'
    )


def main():
    counts = json.loads(Path(__file__).with_name("aggregate_counts.json").read_text(encoding="utf-8"))
    train = counts["training"]
    for row in train["configurations"]:
        print(f'Training, {row["name"]}: {compare(row, train["puzzles"], train["output_grids"])}')
    evaluation = counts["public_evaluation"]
    result = compare(evaluation, evaluation["puzzles"], evaluation["output_grids"])
    print(f'Public evaluation, {evaluation["configuration"]}: {result}')
    for entry in counts["competition"]:
        print(f'Kaggle {entry["submission_id"]}, {entry["name"]}: {entry["public_score_percent"]:.2f}%')


if __name__ == "__main__":
    main()
