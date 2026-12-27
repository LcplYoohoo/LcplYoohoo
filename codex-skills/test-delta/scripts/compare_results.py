"""Compare two nonempty JSON maps of test IDs to final outcomes."""
import argparse
import json
from pathlib import Path


def unique_map(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate test ID")
        result[key] = value
    return result


def load_results(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_map)
    if not isinstance(data, dict) or not data:
        raise ValueError("Expected a nonempty test map")
    for key, status in data.items():
        if not key.strip() or status not in ("pass", "fail", "skip", "error"):
            raise ValueError("Invalid test ID or status")
    return data


def classify(before, after):
    if after is None:
        return "missing"
    if after in ("fail", "error"):
        return "persistent_failure" if before in ("fail", "error") else "new_failure"
    if after == "skip":
        return "still_skipped" if before == "skip" else "new_skip"
    if before in ("fail", "error"):
        return "recovered"
    if before == "skip":
        return "coverage_restored"
    return "added_pass" if before is None else "stable_pass"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        baseline = load_results(args.baseline)
        candidate = load_results(args.candidate)
    except (OSError, ValueError):
        parser.error("Expected two readable, nonempty JSON test maps with unique IDs and valid outcomes.")

    groups = {}
    for key in sorted(baseline.keys() | candidate.keys()):
        before, after = baseline.get(key), candidate.get(key)
        category = classify(before, after)
        groups.setdefault(category, []).append([key, before, after])
    print(json.dumps(groups, indent=2, sort_keys=True))
    return int(bool(groups.keys() & {"missing", "new_skip", "new_failure", "persistent_failure"}))


if __name__ == "__main__":
    raise SystemExit(main())
