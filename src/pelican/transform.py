import re
from typing import List, Dict
from markdownify import markdownify as md
from pelican.models import Note, Resource

def transform_note(note: Note) -> Note:
    transformed_content = _enml_to_markdown(note.content, note.resources)
    return Note(title=note.title, content=transformed_content, resources=note.resources)

def transform_notes(notes: List[Note]) -> List[Note]:
    """Transform a list of note dictionaries into Markdown."""
    return [transform_note(note) for note in notes]

def _enml_to_markdown(enml: str, resources: List[Resource]) -> str:
    """
    Convert ENML content to Markdown format.
    Handles <en-media> tags by replacing them with HTML <img> or <a> tags 
    referencing the attachment filename, before converting to Markdown.
    """
    if not enml:
        return ""

    # Helper to find resource by hash
    def get_resource_by_hash(hash_val: str) -> Resource | None:
        for res in resources:
            if res.hash == hash_val:
                return res
        return None

    # Replace <en-media> tags
    # Example: <en-media hash="..." type="image/png" />
    
    def replace_media(match):
        attrs = match.group(1)
        # Extract hash
        hash_match = re.search(r'hash="([^"]+)"', attrs)
        if not hash_match:
            return "" # Invalid media tag
        
        media_hash = hash_match.group(1)
        res = get_resource_by_hash(media_hash)
        
        if not res:
            return f"<!-- Missing resource: {media_hash} -->"
        
        # Determine if image or other file
        # Check mime type from resource or tag
        # We use the resource's filename provided by extract or generated
        filename = res.filename or f"unknown_{media_hash}"
        file_path = f"attachments/{filename}"
        
        if res.mime_type.startswith("image/"):
             # Return img tag for markdownify to handle
             return f'<img src="{file_path}" alt="{filename}" />'
        else:
             # Return anchor tag
             return f'<a href="{file_path}">{filename}</a>'

    # Regex to capture attributes of en-media
    # <en-media ... />
    processed_enml = re.sub(r'<en-media([^>]*)>', replace_media, enml)

    # Convert to Markdown
    # strip=['a'] would strip links, we want to keep them.
    # headings_style="ATX" for # headers
    markdown = md(processed_enml, headings_style="ATX")
    
    return markdown
