# JSONL Sentry

JSONL Sentry is a lightweight command-line tool for validating and repairing JSONL files used in log pipelines, ETL jobs, and analytics ingestion.

## Problem

Broken JSONL files (blank lines, malformed JSON, inconsistent formatting) can crash ingestion jobs or silently drop data quality. Teams often catch this too late.

## Solution

JSONL Sentry provides:

- `validate`: fast health checks with line-specific errors
- `repair`: normalized/minified valid JSON lines into a clean output file
- predictable exit codes for CI/CD and cron automation

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Usage

Validate a file:

```bash
jsonl-sentry validate ./events.jsonl
```

Repair into a clean output file:

```bash
jsonl-sentry repair ./events.jsonl ./events.cleaned.jsonl
```

Keep invalid lines (for manual review workflows):

```bash
jsonl-sentry repair ./events.jsonl ./events.cleaned.jsonl --keep-invalid
```

## Architecture

- `src/jsonl_sentry/core.py`: analysis + repair engine
- `src/jsonl_sentry/cli.py`: argparse-based CLI interface
- `tests/`: pytest validation of parsing and repair behavior

Design choices:

- pure standard-library runtime for portability
- explicit `AnalysisResult` and `LineIssue` dataclasses for inspectable results
- minified JSON output for deterministic diffs and compact storage

## Validation & Quality

- lint: `ruff check .`
- tests: `pytest`

## Limitations

- does not stream compressed files directly (`.gz` etc.)
- does not auto-fix semantically invalid business data
- currently processes line-by-line in a single thread

## Future Improvements

- optional schema validation (JSON Schema)
- support for compressed input/output
- summary histogram of error categories
- optional strict mode for duplicate-key detection

## Attribution

No external code was copied.

Conceptual inspiration:

- JSON Lines format guidance: https://jsonlines.org/
- Operational JSON validation workflows inspired by common `jq`/`python -m json.tool` practices.

## License

MIT (see [LICENSE](./LICENSE)).

---
Created on 2026-02-16 (UTC) by Thomas20090425.
