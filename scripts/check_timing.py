"""Check an exported decision timeline for future inputs and training label leakage."""

import argparse
import csv

from check_windows import parse_timestamp


def check_rows(stream):
    rows = csv.DictReader(stream)
    required = {"available_at", "decision_at"}
    optional = {"outcome_at", "evaluation_start"}
    fields = set(rows.fieldnames or [])
    if not required <= fields or len(fields) != len(rows.fieldnames or []):
        raise ValueError("expected unique columns including available_at and decision_at")
    check_labels = bool(fields & optional)
    if check_labels and not optional <= fields:
        raise ValueError("training rows require both outcome_at and evaluation_start")
    count = 0
    for row in rows:
        if None in row or None in row.values():
            raise ValueError(f"line {rows.line_num}: inconsistent column count")
        try:
            available = parse_timestamp(row["available_at"])
            decision = parse_timestamp(row["decision_at"])
            if available > decision:
                raise ValueError("an input became available after the decision")
            if check_labels:
                outcome = parse_timestamp(row["outcome_at"])
                evaluation = parse_timestamp(row["evaluation_start"])
                if outcome <= decision:
                    raise ValueError("the forecast outcome must follow the decision")
                if outcome >= evaluation:
                    raise ValueError("the training outcome reaches the evaluation window")
        except (ValueError, OverflowError) as error:
            raise ValueError(f"line {rows.line_num}: {error}") from error
        count += 1
    if not count:
        raise ValueError("no decisions supplied")
    return count, check_labels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", help="CSV with available_at and decision_at. "
                        "Add outcome_at and evaluation_start for training rows.")
    args = parser.parse_args()
    try:
        with open(args.timeline, encoding="utf-8-sig", newline="") as stream:
            count, labels = check_rows(stream)
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    print(f"Checked input timing for {count} decisions. Training labels checked: {labels}.")


if __name__ == "__main__":
    main()
