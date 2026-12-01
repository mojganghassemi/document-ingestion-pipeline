from pathlib import Path
from uuid import uuid4

from pipeline.scanner import scan_directory
from services.file_service import FileService
from services.minio_service import MinIOService
from services.postgres_service import PostgresService

from pathlib import Path
from uuid import uuid4

from pipeline.scanner import scan_directory
from services.file_service import FileService
from services.minio_service import MinIOService
from services.postgres_service import PostgresService


class IngestionPipeline:

    def __init__(self):
        self.file_service = FileService()
        self.minio_service = MinIOService()
        self.postgres_service = PostgresService()

    def run(
        self,
        input_directory: Path,
        max_files: int | None = None
    ):

        files = scan_directory(input_directory)

        if max_files is not None:
            files_to_process = files[:max_files]
        else:
            files_to_process = files

        batch_id = uuid4()

        print(f"Batch ID: {batch_id}")
        print(f"Discovered files: {len(files)}")
        print(f"Selected for processing: {len(files_to_process)}")

        required_buckets = {
            "documents",
            "images",
            "data-files",
            "others"
        }

        for bucket_name in required_buckets:
            if not self.minio_service.bucket_exists(bucket_name):
                raise RuntimeError(
                    f"Required bucket does not exist: {bucket_name}"
                )


        inspected_count = 0
        uploaded_count = 0
        completed_count = 0
        failed_count = 0
        status_error_count = 0


        for file_path in files_to_process:

            print(f"\nProcessing: {file_path.name}")


            try:
                metadata = self.file_service.inspect_file(file_path)
                inspected_count += 1

            except Exception as error:
                failed_count += 1
                print(f"Inspection failed: {error}")
                continue

            try:
                record = self.postgres_service.insert_file_metadata(
                    metadata=metadata,
                    batch_id=batch_id
                )

            except Exception as error:
                failed_count += 1
                print(f"Database insert failed: {error}")
                continue

            file_id = record["id"]
            object_name = record["object_name"]

            try:
                self.minio_service.upload_file(
                    bucket_name=metadata.bucket_name,
                    object_name=object_name,
                    file_path=str(metadata.file_path),
                    content_type=metadata.content_type
                )

                uploaded_count += 1

            except Exception as error:
                failed_count += 1
                print(f"MinIO upload failed: {error}")

                try:
                    self.postgres_service.update_file_status(
                        file_id=file_id,
                        status="FAILED",
                        error_message=str(error)
                    )
                except Exception as db_error:
                    status_error_count += 1
                    print(
                        f"Could not update FAILED status: {db_error}"
                    )

                continue


            try:
                self.postgres_service.update_file_status(
                    file_id=file_id,
                    status="COMPLETED"
                )

                completed_count += 1
                print("Completed successfully.")

            except Exception as error:
                status_error_count += 1
                print(
                    "File uploaded, but database status update failed: "
                    f"{error}"
                )


        print("\n" + "=" * 45)
        print("INGESTION SUMMARY")
        print("=" * 45)

        print(f"Batch ID: {batch_id}")
        print(f"Inspected: {inspected_count}")
        print(f"Uploaded to MinIO: {uploaded_count}")
        print(f"Completed: {completed_count}")
        print(f"Failed: {failed_count}")
        print(f"Status update errors: {status_error_count}")
