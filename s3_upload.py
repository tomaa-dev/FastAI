import asyncio
import aioboto3


async def main():
    access_key = "minioadmin"
    secret_key = "minioadmin"
    endpoint_url = "http://127.0.0.1:9000"
    bucket_name = "fastai-sites"
    file_path = "index.html"
    object_name = "test_site.html"

    session = aioboto3.Session()
    async with session.client(
        "s3",
        endpoint_url=endpoint_url,
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        region_name="us-east-1",
    ) as s3:

        with open(file_path, "rb") as f:
            await s3.put_object(
                Bucket=bucket_name,
                Key=object_name,
                Body=f,
                ContentType="text/html",
                ContentDisposition="inline",
            )

        with open("index.png", "rb") as f:
            await s3.put_object(
                Bucket=bucket_name,
                Key="index.png",
                Body=f,
                ContentType="image/png",
                ContentDisposition="inline",
            )


if __name__ == "__main__":
    asyncio.run(main())
