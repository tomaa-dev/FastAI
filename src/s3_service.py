import aioboto3

from src.env_settings import settings


async def upload_html_to_s3(html_code: str, filename: str = "index.html"):
    session = aioboto3.Session()

    async with session.client(
        "s3",
        endpoint_url=settings.S3_ENDPOINT_URL,
        aws_access_key_id=settings.S3_ACCESS_KEY.get_secret_value(),
        aws_secret_access_key=settings.S3_SECRET_KEY.get_secret_value(),
        region_name="us-east-1",
    ) as s3:
        await s3.put_object(
            Bucket=settings.S3_BUCKET_NAME,
            Key=filename,
            Body=html_code.encode("utf-8"),
            ContentType="text/html; charset=utf-8",
            ContentDisposition="inline",
        )

        return f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/{filename}"


async def upload_screenshot_to_s3(image_bytes: bytes, filename: str = "index.png"):
    session = aioboto3.Session()
    async with session.client(
        "s3",
        endpoint_url=settings.S3_ENDPOINT_URL,
        aws_access_key_id=settings.S3_ACCESS_KEY.get_secret_value(),
        aws_secret_access_key=settings.S3_SECRET_KEY.get_secret_value(),
        region_name="us-east-1",
    ) as s3:
        await s3.put_object(
            Bucket=settings.S3_BUCKET_NAME,
            Key=filename,
            Body=image_bytes,
            ContentType="image/png",
            ContentDisposition="inline",
        )
        return f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/{filename}"

