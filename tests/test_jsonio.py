from pathlib import Path

from changeorder.jsonio import write_json


def test_write_json_replaces_destination_with_complete_utf8_payload(tmp_path):
    destination = tmp_path / "results" / "extraction.json"
    write_json(destination, {"status": "success", "label": "café"})

    assert destination.read_text(encoding="utf-8") == '{\n  "status": "success",\n  "label": "café"\n}\n'
    assert not list(destination.parent.glob("tmp*"))
