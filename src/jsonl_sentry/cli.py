from __future__ import annotations

import argparse
from pathlib import Path

from .core import analyze_jsonl, repair_jsonl


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="jsonl-sentry",
        description="Validate and optionally repair JSONL files for robust log pipelines.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate", help="Validate a JSONL file")
    validate.add_argument("path", type=Path, help="Path to JSONL file")
    validate.add_argument("--max-issues", type=int, default=20, help="Max issues to print")

    repair = sub.add_parser("repair", help="Repair JSONL file into clean output")
    repair.add_argument("src", type=Path, help="Source JSONL path")
    repair.add_argument("dst", type=Path, help="Destination path")
    repair.add_argument("--keep-invalid", action="store_true", help="Keep invalid lines as-is")

    return p


def main() -> int:
    args = _build_parser().parse_args()

    if args.command == "validate":
        result = analyze_jsonl(args.path)
        print(
            f"lines={result.total_lines} "
            f"valid={result.valid_lines} invalid={result.invalid_lines}"
        )
        for issue in result.issues[: args.max_issues]:
            print(f"line {issue.line_no}: {issue.reason} | {issue.content}")
        return 1 if result.invalid_lines else 0

    result = repair_jsonl(args.src, args.dst, keep_invalid=args.keep_invalid)
    print(
        f"processed={result.total_lines} valid={result.valid_lines} "
        f"invalid={result.invalid_lines} output={args.dst}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
