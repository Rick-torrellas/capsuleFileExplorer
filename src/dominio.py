from dataclasses import dataclass, field
from typing import List

@dataclass
class FileSystemElement:
    name: str
    path: str
    relative_path: str 
    is_dir: bool
    children: List['FileSystemElement'] = field(default_factory=list)
