
import tempfile

from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile
from starlette.concurrency import run_in_threadpool

from pipeline.ingestion import IngestionPipeline
from services.postgres_service import PostgresService
from uuid import UUID
from urllib.parse import quote

from fastapi.responses import StreamingResponse

from services.minio_service import MinIOService
router = APIRouter(
    prefix="/files",

)


@router.post("/upload")
async def upload_files(
    files: list[UploadFile] = File(...)
):
    if not files:
        raise HTTPException(
            status_code=400,
            detail="No files were uploaded"
        )

    try:
        with tempfile.TemporaryDirectory() as temp_dir:

            temp_path = Path(temp_dir)

            for index, uploaded_file in enumerate(files):

                if not uploaded_file.filename:
                    continue

                # Avoid using a client-supplied directory path
                safe_filename = Path(
                    uploaded_file.filename.replace("\\", "/")
                ).name

                if not safe_filename:
                    continue

                file_path = temp_path / f"{index}_{safe_filename}"

                with file_path.open("wb") as destination:
                    while chunk := await uploaded_file.read(1024 * 1024):
                        destination.write(chunk)

            uploaded_count = len(list(temp_path.iterdir()))

            if uploaded_count == 0:
                raise HTTPException(
                    status_code=400,
                    detail="No valid files were received"
                )

            pipeline = IngestionPipeline()

            await run_in_threadpool(
                pipeline.run,
                input_directory=temp_path
            )

        return {
            "message": "Files processed successfully",
            "uploaded_count": uploaded_count
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"File ingestion failed: {str(error)}"
        )

@router.get("/search")
def search_files(filename: str):
    if not filename.strip():
        raise HTTPException(
            status_code=400,
            detail="Filename cannot be empty"
        )

    try:
        postgres = PostgresService()

        results = postgres.search_files(filename)

        return {
            "count": len(results),
            "files": results
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"File search failed: {str(error)}"
        )

@router.get("/{file_id}/download")
def download_file(file_id: UUID):
    postgres = PostgresService()
    minio = MinIOService()

    file_info = postgres.get_file_by_id(file_id)

    if file_info is None:
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    if file_info["status"] != "COMPLETED":
        raise HTTPException(
            status_code=400,
            detail="File is not available for download"
        )

    try:
        file_object = minio.get_file(
            bucket_name=file_info["bucket_name"],
            object_name=file_info["object_name"]
        )

        def file_iterator():
            try:
                for chunk in file_object.stream(32 * 1024):
                    yield chunk
            finally:
                file_object.close()
                file_object.release_conn()

        filename = quote(file_info["file_name"])

        return StreamingResponse(
            file_iterator(),
            media_type=file_info["content_type"],
            headers={
                "Content-Disposition":
                    f"attachment; filename*=UTF-8''{filename}"
            }
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"File download failed: {str(error)}"
        )
