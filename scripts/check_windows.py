"""Check half-open research windows without reading prices or strategy results."""

import argparse
import re
from datetime import datetime, timezone
from itertools import combinations


def parse_timestamp(value):
    """Parse a timestamp with an explicit UTC offset. Never infer the local zone."""
    if not re.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}"
        r"(?::[0-9]{2}(?:\.[0-9]{1,6})?)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])",
        value,
    ):
        raise ValueError("expected an ISO timestamp with Z or an explicit offset")
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    # Python 3.9 accepts only three or six fractional digits.
    if "." in value:
        head, fraction = value.split(".")
        value = head + "." + fraction[:-6].ljust(6, "0") + fraction[-6:]
    return datetime.fromisoformat(value).astimezone(timezone.utc)


def parse_window(value):
    try:
        if re.fullmatch(r"[0-9]{8}-[0-9]{8}", value):
            start, end = (
                datetime.strptime(day, "%Y%m%d").replace(tzinfo=timezone.utc)
                for day in value.split("-")
            )
        elif value.count("/") == 1:
            start, end = (parse_timestamp(part) for part in value.split("/"))
        else:
            raise ValueError("expected YYYYMMDD-YYYYMMDD or timestamp/timestamp")
    except (ValueError, OverflowError) as error:
        raise argparse.ArgumentTypeError(f"{value!r}: {error}") from error
    if start >= end:
        raise argparse.ArgumentTypeError("the start must precede the exclusive end")
    return start, end


def overlaps(first, second):
    return first[0] < second[1] and second[0] < first[1]


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Use YYYYMMDD-YYYYMMDD at UTC midnight or offset timestamps "
        "like 2025-01-02T09:30-05:00/2025-01-02T16:00-05:00. Ends are exclusive.",
    )
    parser.add_argument("--development", type=parse_window, required=True)
    parser.add_argument("--holdout", type=parse_window, required=True)
    parser.add_argument("--reconciliation", type=parse_window,
                        help="Optional paper trading and replay comparison window")
    parser.add_argument("--used", action="append", type=parse_window, default=[],
                        help="Repeat for each previously exposed interval")
    args = parser.parse_args()

    windows = {"development": args.development, "holdout": args.holdout}
    if args.reconciliation:
        windows["reconciliation"] = args.reconciliation
    for (name, first), (other, second) in combinations(windows.items(), 2):
        if overlaps(first, second):
            parser.error(f"{name} overlaps {other}")
    if args.development[1] > args.holdout[0]:
        parser.error("development must precede the holdout")
    for start, end in args.used:
        if overlaps(args.holdout, (start, end)):
            parser.error(f"holdout overlaps prior use {start.isoformat()}/{end.isoformat()}")
    print(f"No overlap found. Checked {len(args.used)} supplied prior-use intervals.")
    print("This check cannot establish completeness of the history or authorize access.")


if __name__ == "__main__":
    main()
