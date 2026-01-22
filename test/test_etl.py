import pytest
from pathlib import Path
from pelican.extract import extract_from_enex
from pelican.transform import transform_note
from pelican.models import Note

def test_extract_sample():
    sample_file = "sample.enex"
    if not Path(sample_file).exists():
        pytest.skip(f"Missing {sample_file}")

    notes = extract_from_enex(sample_file)
    assert isinstance(notes, list)
    assert len(notes) >= 1
    
    note = notes[0]
    assert isinstance(note, Note)
    assert note.title == "Hello World"
    assert "sample Evernote export note" in note.content

def test_transform_sample():
    # Create a mock note to test transformation logic directly
    note = Note(
        title="Hello World",
        content="<content>This is a sample Evernote export note.</content>",
        resources=[]
    )

    transformed_note = transform_note(note)

    assert isinstance(transformed_note, Note)
    assert transformed_note.title == "Hello World"
    # Basic check - exact output depends on markdownify behavior
    assert "sample Evernote export note" in transformed_note.content

