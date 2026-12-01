import pathlib
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

class FileCategory(str, Enum):
    IMAGE = "image"
    DOCUMENT= "document"
    SPREADSHEET = "spreadsheet"
    OTHER = "other"

@dataclass(frozen=True)
class FileClassification:
    category: FileCategory
    bucket_name : str
    content_type :str
@dataclass(frozen=True)
class FileMetadata:
    file_path: Path
    file_name : str
    extension: str
    file_size : int
    category: FileCategory
    bucket_name : str
    content_type : str
    sha256 : str