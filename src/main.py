import asyncio
from fastapi import FastAPI, Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
from fastapi.responses import HTMLResponse, Response
from datetime import datetime
from src.schemas import UserProfile, SiteCreateRequest, SiteResponse
from pydantic import BaseModel
from src.generator_service import generate_html_stream
from src.s3_service import upload_html_to_s3
from src.env_settings import settings


app = FastAPI()


class GenerateRequest(BaseModel):
    prompt: str = "Создай красивый сайт"


@app.get("/users/me", response_model=UserProfile)
@app.get("/frontend-api/users/me", response_model=UserProfile)
def get_user_me():
    return UserProfile(
        email="example@example.com", 
        isActive=True, profileId="1",
        registeredAt=datetime.now(), 
        updatedAt=datetime.now(), 
        username="user123"
    )


@app.post("/sites/create", response_model=SiteResponse)
@app.post("/frontend-api/sites/create", response_model=SiteResponse)
def create_site(request: SiteCreateRequest):
    title = request.title or request.name or "Без названия"
    prompt = request.prompt or request.description or "Без промпта"

    return SiteResponse(
        id="123", 
        site_id="123", 
        title=title, 
        prompt=prompt,
        created_at=datetime.now(), 
        updated_at=datetime.now(),
        html_url=f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/index.html",
        screenshot_url=f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/index.png",
        htmlCodeUrl="/sites/123/html",
    )


@app.post("/sites/{site_id}/generate")
@app.post("/frontend-api/sites/{site_id}/generate")
async def generate_site(
    site_id: str = Path(..., description="ID сайта"),
    request: GenerateRequest | None = None,
):
    prompt = request.prompt if request else "Создай красивый сайт"
    return StreamingResponse(
        generate_html_stream(prompt),
        media_type="text/html; charset=utf-8",
    )


@app.get("/sites/my", response_model=list[SiteResponse])
@app.get("/frontend-api/sites/my", response_model=list[SiteResponse])
def get_my_sites():
    return [
        SiteResponse(
            id="123", 
            site_id="123", 
            title="Мой сайт", 
            prompt="Промпт",
            created_at=datetime.now(), 
            updated_at=datetime.now(),
            html_url=f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/index.html",
            screenshot_url=f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/index.png",
            htmlCodeUrl="/sites/123/html",
        )
    ]


@app.get("/sites/{site_id}", response_model=SiteResponse)
@app.get("/frontend-api/sites/{site_id}", response_model=SiteResponse)
def get_site(site_id: str):
    return SiteResponse(
        id=site_id, 
        site_id=site_id, 
        title="Сайт", 
        prompt="Промпт",
        created_at=datetime.now(), 
        updated_at=datetime.now(),
        html_url=f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/index.html",
        screenshot_url=f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/index.png",
        htmlCodeUrl=f"/sites/{site_id}/html",
    )


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


@app.get("/sites/{site_id}/html", response_class=HTMLResponse)
@app.get("/frontend-api/sites/{site_id}/html", response_class=HTMLResponse)
async def get_site_html(site_id: str):
    try:
        with open("index.html", "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Сайт еще не сгенерирован</h1>", status_code=404)


app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
