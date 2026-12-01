
import hashlib
from pathlib import Path

from pipeline.classifier import classify_file

from models.file_metadata import FileMetadata


class FileService:

    def calculate_sha256(
        self,
        file_path: Path
    ) -> str:

        sha256 = hashlib.sha256()

        with file_path.open("rb") as file:

            for chunk in iter(
                lambda: file.read(1024 * 1024),
                b""
            ):

                sha256.update(chunk)

        return sha256.hexdigest()

    def inspect_file(
        self,
        file_path: Path
    ) -> FileMetadata:

        stat = file_path.stat()

        classification = classify_file(file_path)

        file_hash = self.calculate_sha256(file_path)

        return FileMetadata(

            file_path=file_path,

            file_name=file_path.name,

            extension=file_path.suffix.lower(),

            file_size=stat.st_size,

            category=classification.category,

            bucket_name=classification.bucket_name,

            content_type=classification.content_type,

            sha256=file_hash

        )
