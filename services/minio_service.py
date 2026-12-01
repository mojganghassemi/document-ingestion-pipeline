from minio import Minio
from config.settings import settings

class MinIOService:
    def __init__(self):
        self.client = Minio(
            endpoint=settings.minio_endpoint,
            access_key=settings.minio_access_key,
            secret_key=settings.minio_secret_key,
            secure=settings.minio_secure
        )
    def bucket_exists(self, bucket_name: str) -> bool:
        return self.client.bucket_exists(bucket_name)

    def bucket_create(self,bucket_name: str) -> None:
        if not self.bucket_exists(bucket_name):
            self.client.make_bucket(bucket_name)
            print(f"Bucket created: {bucket_name}")

        else:

            print(f"Bucket already exists: {bucket_name}")

    def list_buckets(self):
        return self.client.list_buckets()

    def upload_file(self, bucket_name: str, object_name: str, file_path: str, content_type: str) :
        result = self.client.fput_object(
            bucket_name=bucket_name,
            object_name=object_name,
            file_path=file_path,
            content_type=content_type
        )

        return result

    def get_file(self, bucket_name: str, object_name: str):
        return self.client.get_object(
            bucket_name=bucket_name,
            object_name=object_name
        )
