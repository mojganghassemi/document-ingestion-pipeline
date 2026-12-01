
import mimetypes
from pathlib import Path

from models.file_metadata import (
    FileCategory,
    FileClassification
)


FILE_RULES = {

    ".pdf": (
        FileCategory.DOCUMENT,
        "documents",
        "application/pdf"
    ),

    ".doc": (
        FileCategory.DOCUMENT,
        "documents",
        "application/msword"
    ),

    ".docx": (
        FileCategory.DOCUMENT,
        "documents",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ),

    ".xls": (
        FileCategory.SPREADSHEET,
        "data-files",
        "application/vnd.ms-excel"
    ),

    ".xlsx": (
        FileCategory.SPREADSHEET,
        "data-files",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    ),

    ".png": (
        FileCategory.IMAGE,
        "images",
        "image/png"
    ),

    ".jpg": (
        FileCategory.IMAGE,
        "images",
        "image/jpeg"
    ),

    ".jpeg": (
        FileCategory.IMAGE,
        "images",
        "image/jpeg"
    )
}


def classify_file(file_path: Path) -> FileClassification:

    extension = file_path.suffix.lower()

    rule = FILE_RULES.get(extension)

    if rule:

        category, bucket_name, content_type = rule

    else:

        category = FileCategory.OTHER
        bucket_name = "others"

        content_type = (
            mimetypes.guess_type(file_path.name)[0]
            or "application/octet-stream"
        )

    return FileClassification(
        category=category,
        bucket_name=bucket_name,
        content_type=content_type
    )
