import xml.etree.ElementTree as ET
from pathlib import Path
import base64
import hashlib
import logging
from typing import List, Dict, Optional
from .models import Note, Resource  # your dataclass module

logger = logging.getLogger(__name__)

def extract_from_enex(enex_path: str) -> List[Note]:
    
    file_path = Path(enex_path)
    if not file_path.exists():
        raise FileNotFoundError(f"ENEX file not found: {enex_path}")
    
    tree = ET.parse(file_path)
    root = tree.getroot()
    notes = []
    for note_elem in root.findall("note"):
        title = note_elem.findtext("title", default="Untitled")
        content = note_elem.findtext("content", default="")
        created = note_elem.findtext("created", default="")
        updated = note_elem.findtext("updated", default="")
        
        resources = []
        for res_elem in note_elem.findall("resource"):
            data_elem = res_elem.find("data")
            if data_elem is None or not data_elem.text:
                continue
                
            try:
                # Evernote data is base64 encoded
                data_b64 = data_elem.text.strip()
                data = base64.b64decode(data_b64)
            except Exception as e:
                logger.error(f"Failed to decode resource in note '{title}': {e}")
                continue

            mime_type = res_elem.findtext("mime", default="application/octet-stream")
            
            # Try to find a filename
            filename = None
            resource_attrs = res_elem.find("resource-attributes")
            if resource_attrs is not None:
                filename = resource_attrs.findtext("file-name")
            
            # If no filename, use the source-url-hash or generate one
            # We also get the MD5 hash (often in recognition data, but easier to just calc it)
            # Actually, Evernote often provides the hash in <data encoding="base64"> element check attributes?
            # Or usually it's implicit. Let's calculate it to be safe and match <en-media hash="...">
            res_hash = hashlib.md5(data).hexdigest()
            
            if not filename:
                # generate a filename based on hash and mime type
                ext = mime_type.split("/")[-1]
                filename = f"{res_hash}.{ext}"

            resources.append(Resource(
                data=data,
                mime_type=mime_type,
                filename=filename,
                hash=res_hash
            ))

        notes.append(Note(
            title=title, 
            content=content, 
            created=created, 
            updated=updated,
            resources=resources
        ))
    
    return notes

def extract_from_enml(enml_path: str) -> List[Note]:
    
    with open(enml_path, 'r', encoding='utf-8') as f:
        content = f.read()
    root = ET.fromstring(content)

    body_html = ET.tostring(root, encoding='unicode', method='html')

    return [
        Note(
            title="Untitled ENML Note", 
            content=body_html,
            created="None",
            updated="None"
        )
    ]





