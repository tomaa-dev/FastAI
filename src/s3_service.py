from src.dependencies import state
from src.env_settings import settings


async def upload_html_to_s3(html_code: str, filename: str = "index.html"):
    await state.s3_client.put_object(
        Bucket=settings.s3.BUCKET_NAME,
        Key=filename,
        Body=html_code.encode("utf-8"),
        ContentType="text/html; charset=utf-8",
        ContentDisposition="inline",
    )
    return f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/{filename}"


async def upload_screenshot_to_s3(image_bytes: bytes, filename: str = "index.png"):
    await state.s3_client.put_object(
        Bucket=settings.s3.BUCKET_NAME,
        Key=filename,
        Body=image_bytes,
        ContentType="image/png",
        ContentDisposition="inline",
    )
    return f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/{filename}"
