# Document Ingestion Pipeline

A Python-based document ingestion system designed to scan, classify, and store files using MinIO and PostgreSQL, with a FastAPI backend for API access.

## Overview

This project implements a document ingestion pipeline that processes files from a local directory, extracts their metadata, and stores them in appropriate storage locations.

The system separates file storage from metadata management:

- **MinIO:** Stores the actual files.
- **PostgreSQL:** Stores file metadata and processing information.
- **FastAPI:** Provides REST API endpoints for interacting with the backend.

## Architecture

```text
Local Files
    |
    v
File Scanner
    |
    v
File Classifier
    |
    v
Ingestion Pipeline
    |
    +-------------------+
    |                   |
    v                   v
   MinIO             PostgreSQL
 (File Storage)    (Metadata Storage)
    |
    v
 FastAPI Backend
```

## Features

- Scan files from local directories.
- Classify files based on their extensions.
- Extract file metadata.
- Calculate file size and SHA-256 checksum.
- Store files in MinIO buckets.
- Store metadata in PostgreSQL.
- Expose backend functionality through FastAPI.
- Interactive API documentation using Swagger UI.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| PostgreSQL | Metadata storage |
| MinIO | Object storage |
| Pydantic Settings | Configuration management |
| SQLAlchemy | Database integration |

## Project Structure

```text
document_ingestion_pipeline/
│
├── backend/
│   ├── api/
│   ├── config/
│   ├── models/
│   ├── pipeline/
│   ├── services/
│   └── main.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Configuration

Create a `.env` file based on `.env.example` and configure the required environment variables.

Example:

```env
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=your_access_key
MINIO_SECRET_KEY=your_secret_key
MINIO_SECURE=false

POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_USER=your_username
POSTGRES_PASSWORD=your_password
POSTGRES_DB=your_database
```

Do not commit your actual `.env` file or credentials to GitHub.

## Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd document_ingestion_pipeline
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Backend

Start the FastAPI application:

```bash
uvicorn backend.main:app --reload
```

Access the application:

- Health Check: http://localhost:8000/health
- Swagger Documentation: http://localhost:8000/docs

## Future Improvements

- Implement file upload and download endpoints.
- Add file search and filtering capabilities.
- Improve error handling and logging.
- Add batch processing support.
- Integrate automated testing.
- Add a web-based user interface.

## Author

Developed as a practical Data Engineering project to explore Python-based ingestion pipelines, object storage, relational databases, and API development.
