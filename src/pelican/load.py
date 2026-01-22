# src/load.py

import re
from pathlib import Path
from typing import Dict
from pelican.models import Note  # your dataclass module


def _sanitize_filename(name: str) -> str:
    """
    Sanitize note title to be a safe filename.
    Replaces invalid characters with underscores.
    """
    return re.sub(r'[^a-zA-Z0-9_\-]+', "_", name)


def load_note(note: Note, output_dir: str) -> None:
    """
    Load a single transformed note to disk as Markdown, or print if test mode is on.
    Also saves any associated resources (attachments).
    """
    title = note.title or "untitled"
    body = note.content or "(empty)"

    filename = _sanitize_filename(title) + ".md"
    out_path = Path(output_dir)
    filepath = out_path / filename

    if output_dir == "STDOUT":  # Test mode: print to console
        print(f"{'-'*40}\n# {title}\n\n{body}\n")
        if note.resources:
            print(f"Attachments: {len(note.resources)}")
            for res in note.resources:
                print(f" - {res.filename} ({res.mime_type})")
        print(f"{'-'*40}")
    else:  # Normal mode: write to file
        # Write markdown file
        filepath.write_text(f"# {title}\n\n{body}", encoding="utf-8")
        
        # Save resources
        if note.resources:
            attachments_dir = out_path / "attachments"
            attachments_dir.mkdir(parents=True, exist_ok=True)
            
            for res in note.resources:
                if res.filename and res.data:
                    res_path = attachments_dir / res.filename
                    res_path.write_bytes(res.data)
        
        print(f"Saved note: {filepath}")
