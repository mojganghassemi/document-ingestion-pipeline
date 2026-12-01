# from services.minio_service import MinIOService
# from services.postgres_service import PostgresService
# from pathlib import Path
# from collections import Counter
# from pipeline.scanner import scan_directory
# from services.file_service import FileService

from pathlib import Path

from pipeline.ingestion import IngestionPipeline


INPUT_DIRECTORY = Path(
    r"C:\Users\131238482\Pictures\Screenshots"
)


def main():

    pipeline = IngestionPipeline()

    pipeline.run(
        input_directory=INPUT_DIRECTORY
    )


if __name__ == "__main__":
    main()

# INPUT_DIRECTORY = Path(
#     r"C:\Users\131238482\Pictures\Screenshots"
# )
# def main():
#
#     minio_service = MinIOService()
#
#     buckets = [
#         "documents",
#         "images",
#         "data-files",
#         "others"
#     ]
#
#     # Create buckets
#     for bucket_name in buckets:
#
#         minio_service.bucket_create(bucket_name)
#
#     # List buckets
#     print("\nExisting Buckets:")
#
#     for bucket in minio_service.list_buckets():
#
#         print(bucket.name)
#         # PostgreSQL Test
#         postgres_service = PostgresService()
#
#         print("\nTesting PostgreSQL...")
#
#         if postgres_service.test_connection():
#             print("PostgreSQL connection successful!")
#
#     print("=" * 50)
#     print("FILE INGESTION - SCANNING PHASE")
#     print("=" * 50)
#
#     # Step 1: Scan directory
#     files = scan_directory(INPUT_DIRECTORY)
#
#     print(f"\nDiscovered files: {len(files)}")
#
#     # Step 2: Inspect files
#     file_service = FileService()
#
#     metadata_list = []
#     failed_files = []
#
#     for file_path in files:
#
#         try:
#
#             metadata = file_service.inspect_file(file_path)
#
#             metadata_list.append(metadata)
#
#         except OSError as error:
#
#             failed_files.append((file_path, str(error)))
#
#             print(f"Failed: {file_path.name} - {error}")
#
#     # Step 3: Summary
#     print("\n" + "=" * 50)
#     print("INGESTION SUMMARY")
#     print("=" * 50)
#
#     print(f"Total discovered: {len(files)}")
#     print(f"Successfully inspected: {len(metadata_list)}")
#     print(f"Failed: {len(failed_files)}")
#
#     total_size = sum(
#         item.file_size for item in metadata_list
#     )
#
#     print(f"Total size: {total_size / (1024 ** 2):.2f} MB")
#
#     # Step 4: Bucket distribution
#     bucket_counts = Counter(
#         item.bucket_name for item in metadata_list
#     )
#
#     print("\nBucket Distribution:")
#
#     for bucket_name in [
#         "documents",
#         "images",
#         "data-files",
#         "others"
#     ]:
#         print(
#             f"{bucket_name}: {bucket_counts[bucket_name]}"
#         )
#
#     # Step 5: Display sample files
#     print("\nSample Files:")
#
#     for item in metadata_list[:10]:
#         print(
#             f"\nName: {item.file_name}"
#             f"\nExtension: {item.extension}"
#             f"\nSize: {item.file_size} bytes"
#             f"\nCategory: {item.category.value}"
#             f"\nBucket: {item.bucket_name}"
#             f"\nContent Type: {item.content_type}"
#             f"\nSHA256: {item.sha256[:16]}..."
#         )
#
#     if failed_files:
#
#         print("\nFiles with errors:")
#
#         for file_path, error in failed_files:
#             print(file_path.name, error)
#
