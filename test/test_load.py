import io
import sys
import tempfile
import pytest

from pathlib import Path
from pelican.load import load_note
from pelican.models import Note

def test_load_note_test_mode(capsys):
    """Verify load_note prints correctly in test mode."""
    note = Note(title="Test Note", content="This is the body.")

    load_note(note, output_dir="STDOUT")

    captured = capsys.readouterr()
    assert "# Test Note" in captured.out
    assert "This is the body." in captured.out
    assert "-" * 40 in captured.out

def test_load_note_file_output(tmp_path: Path):
    """Verify load_note writes a file when not in test mode."""
    note = Note(title="Test Dummy", content="This is a test dummy, dummy.")

    load_note(note, output_dir=str(tmp_path))

    # Expect sanitized filename
    expected_file = tmp_path / "Test_Dummy.md"
    assert expected_file.exists()

    content = expected_file.read_text(encoding="utf-8")
    assert "# Test Dummy" in content
    assert "This is a test dummy, dummy." in content
