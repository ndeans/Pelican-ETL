from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Resource:
    data: bytes
    mime_type: str
    filename: Optional[str] = None
    hash: Optional[str] = None

@dataclass
class Note:
    title: str
    content: str
    created: str = ""
    updated: str = ""
    resources: List[Resource] = field(default_factory=list)
    # tags: list[str] = None
    # attachments: list[str] = None
    # Add other fields as necessary


