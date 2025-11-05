import os
from uuid import uuid4
from typing import Tuple
from io import BytesIO
import boto3
from botocore.exceptions import BotoCoreError, ClientError

STORAGE_DIR = os.environ.get("STORAGE_DIR", "/app/storage")
USE_S3 = os.environ.get("USE_S3", "false").lower() == "true"
S3_BUCKET = os.environ.get("S3_BUCKET", "")
S3_PREFIX = os.environ.get("S3_PREFIX", "")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")

os.makedirs(STORAGE_DIR, exist_ok=True)

def save_upload_file_local(upload_file) -> Tuple[str, str]:
    ext = os.path.splitext(upload_file.filename)[1]
    filename = f"{uuid4().hex}{ext}"
    filepath = os.path.join(STORAGE_DIR, filename)
    with open(filepath, "wb") as buffer:
        buffer.write(upload_file.file.read())
    return filename, filepath

def upload_file_to_s3_bytes(bytes_data: bytes, key: str) -> None:
    s3 = boto3.client('s3', region_name=AWS_REGION)
    s3.put_object(Bucket=S3_BUCKET, Key=key, Body=bytes_data)

def save_upload_file(upload_file) -> Tuple[str, str]:
    # upload_file: starlette UploadFile
    ext = os.path.splitext(upload_file.filename)[1]
    filename = f"{uuid4().hex}{ext}"
    if USE_S3 and S3_BUCKET:
        # stream and upload to s3
        contents = upload_file.file.read()
        key = (S3_PREFIX + "/" + filename).lstrip('/')
        upload_file_to_s3_bytes(contents, key)
        # return a pseudo-path that indicates s3 location
        return filename, f"s3://{S3_BUCKET}/{key}"
    else:
        filepath = os.path.join(STORAGE_DIR, filename)
        with open(filepath, "wb") as buffer:
            buffer.write(upload_file.file.read())
        return filename, filepath

def download_s3_to_local(s3_uri: str) -> str:
    # s3_uri like s3://bucket/key
    if not s3_uri.startswith('s3://'):
        return s3_uri
    _, rest = s3_uri.split('s3://', 1)
    bucket, key = rest.split('/', 1)
    local_path = os.path.join(STORAGE_DIR, os.path.basename(key))
    s3 = boto3.client('s3', region_name=AWS_REGION)
    s3.download_file(bucket, key, local_path)
    return local_path

def presign_upload_key(key: str, expires_in: int = 3600):
    s3 = boto3.client('s3', region_name=AWS_REGION)
    try:
        url = s3.generate_presigned_url('put_object', Params={'Bucket': S3_BUCKET, 'Key': key}, ExpiresIn=expires_in)
        return url
    except (BotoCoreError, ClientError):
        return None

def presign_get_key(key: str, expires_in: int = 3600):
    s3 = boto3.client('s3', region_name=AWS_REGION)
    try:
        url = s3.generate_presigned_url('get_object', Params={'Bucket': S3_BUCKET, 'Key': key}, ExpiresIn=expires_in)
        return url
    except (BotoCoreError, ClientError):
        return None
