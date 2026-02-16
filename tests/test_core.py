from pathlib import Path

from jsonl_sentry.core import analyze_jsonl, repair_jsonl


def test_analyze_jsonl_counts_invalid(tmp_path: Path) -> None:
    f = tmp_path / "in.jsonl"
    f.write_text('{"a":1}\n\n{"b":2}\n{"c":\n', encoding="utf-8")

    result = analyze_jsonl(f)

    assert result.total_lines == 4
    assert result.valid_lines == 2
    assert result.invalid_lines == 2
    assert result.issues[0].reason == "blank line"


def test_repair_jsonl_drops_invalid_and_minifies(tmp_path: Path) -> None:
    src = tmp_path / "in.jsonl"
    dst = tmp_path / "out.jsonl"
    src.write_text('{"a": 1, "b": [1, 2]}\nnot-json\n{"ok": true}\n', encoding="utf-8")

    repair_jsonl(src, dst)

    assert dst.read_text(encoding="utf-8") == '{"a":1,"b":[1,2]}\n{"ok":true}\n'
