# react-fastapi-ocr

Full-stack OCR platform (React + TypeScript frontend, FastAPI backend) with PDF multipage support and optional S3 artifact storage.

## Quick start (local using Docker)

1. Create a `.env` file with the following (if using S3):
   ```
   USE_S3=true
   S3_BUCKET=your-bucket-name
   AWS_REGION=us-east-1
   S3_PREFIX=ocr
   AWS_ACCESS_KEY_ID=...
   AWS_SECRET_ACCESS_KEY=...
   ```

2. Start the stack:
   ```bash
   docker-compose up --build
   ```

3. Frontend: http://localhost:3000
   Backend API: http://localhost:8000 (docs: /docs)
