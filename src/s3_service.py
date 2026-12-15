import aioboto3

from src.env_settings import settings


async def upload_html_to_s3(html_code: str, filename: str = "index.html"):
    session = aioboto3.Session()

    async with session.client(
        "s3",
        endpoint_url=str(settings.s3.ENDPOINT_URL),
        aws_access_key_id=settings.s3.ACCESS_KEY.get_secret_value(),
        aws_secret_access_key=settings.s3.SECRET_KEY.get_secret_value(),
        region_name="us-east-1",
    ) as s3:
        await s3.put_object(
            Bucket=settings.s3.BUCKET_NAME,
            Key=filename,
            Body=html_code.encode("utf-8"),
            ContentType="text/html; charset=utf-8",
            ContentDisposition="inline",
        )

        return f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/{filename}"


async def upload_screenshot_to_s3(image_bytes: bytes, filename: str = "index.png"):
    session = aioboto3.Session()
    async with session.client(
        "s3",
        endpoint_url=str(settings.s3.ENDPOINT_URL),
        aws_access_key_id=settings.s3.ACCESS_KEY.get_secret_value(),
        aws_secret_access_key=settings.s3.SECRET_KEY.get_secret_value(),
        region_name="us-east-1",
    ) as s3:
        await s3.put_object(
            Bucket=settings.s3.BUCKET_NAME,
            Key=filename,
            Body=image_bytes,
            ContentType="image/png",
            ContentDisposition="inline",
        )
        return f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/{filename}"
