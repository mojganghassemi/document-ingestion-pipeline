import psycopg
from config.settings import settings
from uuid import uuid4
class PostgresService:
    def get_connection(self):
        connection = psycopg.connect(
            host=settings.postgres_host,
            port=settings.postgres_port,
            dbname=settings.postgres_db,
            user=settings.postgres_user,
            password=settings.postgres_password
        )
        return connection

    def test_connection(self) -> bool:
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1")

                result = cursor.fetchone()
                return result == (1,)

    def insert_file_metadata(self, metadata, batch_id):

        file_id = uuid4()

        object_name = f"{batch_id}/{file_id}_{metadata.file_name}"

        query = """
            INSERT INTO files_metadata (
                id,
                batch_id,
                file_name,
                source_path,
                extension,
                file_size,
                category,
                bucket_name,
                object_name,
                content_type,
                sha256,
                status
            )
            VALUES (
                %s, %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s, %s
            )
            RETURNING id
        """

        with self.get_connection() as conn:
            with conn.cursor() as cursor:

                cursor.execute(
                    query,
                    (
                        file_id,
                        batch_id,
                        metadata.file_name,
                        str(metadata.file_path),
                        metadata.extension,
                        metadata.file_size,
                        metadata.category.value,
                        metadata.bucket_name,
                        object_name,
                        metadata.content_type,
                        metadata.sha256,
                        "PENDING"
                    )
                )

                result = cursor.fetchone()

        return {
            "id": file_id,
            "object_name": object_name
        }

    def update_file_status(
        self,
        file_id,
        status,
        error_message=None
    ):

        query = """
            UPDATE files_metadata
            SET
                status = %s,
                error_message = %s,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
        """

        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    query,
                    (status, error_message, file_id)
                )

                if cursor.rowcount == 0:
                    raise ValueError(
                        f"File not found: {file_id}"
                    )

    def search_files(self, filename: str):
        query = """
            SELECT
                id,
                file_name,
                extension,
                file_size,
                category,
                bucket_name,
                object_name,
                content_type,
                status
            FROM files_metadata
            WHERE file_name ILIKE %s
              AND status = 'COMPLETED'
            ORDER BY file_name
        """

        search_pattern = f"%{filename.strip()}%"

        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (search_pattern,))

                rows = cursor.fetchall()

                columns = [
                    column.name
                    for column in cursor.description
                ]

                results = [
                    dict(zip(columns, row))
                    for row in rows
                ]

        return results

    def get_file_by_id(self, file_id):
        query = """
            SELECT
                id,
                file_name,
                bucket_name,
                object_name,
                content_type,
                file_size,
                status
            FROM files_metadata
            WHERE id = %s
        """

        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, (file_id,))
                row = cursor.fetchone()

                if row is None:
                    return None

                columns = [
                    column.name
                    for column in cursor.description
                ]

                return dict(zip(columns, row))
