from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(slots=True)
class LineIssue:
    line_no: int
    reason: str
    content: str


@dataclass(slots=True)
class AnalysisResult:
    total_lines: int
    valid_lines: int
    invalid_lines: int
    issues: list[LineIssue]


def analyze_jsonl(path: str | Path) -> AnalysisResult:
    p = Path(path)
    issues: list[LineIssue] = []
    total = 0
    valid = 0

    with p.open("r", encoding="utf-8") as f:
        for idx, raw in enumerate(f, start=1):
            total += 1
            line = raw.rstrip("\n")
            if not line.strip():
                issues.append(LineIssue(idx, "blank line", line))
                continue
            try:
                json.loads(line)
                valid += 1
            except json.JSONDecodeError as e:
                issues.append(LineIssue(idx, f"json decode error: {e.msg}", line))

    return AnalysisResult(
        total_lines=total,
        valid_lines=valid,
        invalid_lines=len(issues),
        issues=issues,
    )


def repair_jsonl(
    src_path: str | Path,
    dst_path: str | Path,
    keep_invalid: bool = False,
) -> AnalysisResult:
    src = Path(src_path)
    dst = Path(dst_path)
    result = analyze_jsonl(src)

    with src.open("r", encoding="utf-8") as rf, dst.open("w", encoding="utf-8") as wf:
        for line_no, raw in enumerate(rf, start=1):
            stripped = raw.rstrip("\n")
            if not stripped.strip():
                if keep_invalid:
                    wf.write(raw)
                continue
            try:
                obj: Any = json.loads(stripped)
            except json.JSONDecodeError:
                if keep_invalid:
                    wf.write(raw)
                continue

            wf.write(json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n")

    return result
