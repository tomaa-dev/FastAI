from datetime import datetime

from fastapi import APIRouter, FastAPI, Path
from fastapi.responses import HTMLResponse, Response, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from src.env_settings import settings
from src.generator_service import generate_html_stream
from src.schemas import SiteCreateRequest, SiteResponse, UserProfile

app = FastAPI()

api_router = APIRouter(prefix="/frontend-api")


class GenerateRequest(BaseModel):
    prompt: str = "Создай красивый сайт"


@api_router.get("/users/me", response_model=UserProfile)
def get_user_me():
    return UserProfile(
        email="example@example.com",
        isActive=True, profileId="1",
        registeredAt=datetime.now(),
        updatedAt=datetime.now(),
        username="user123",
    )


@api_router.post("/sites/create", response_model=SiteResponse)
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


@api_router.post("/sites/{site_id}/generate")
async def generate_site(
    site_id: str = Path(..., description="ID сайта"),
    request: GenerateRequest | None = None,
):
    prompt = request.prompt if request else "Создай красивый сайт"
    return StreamingResponse(
        generate_html_stream(prompt),
        media_type="text/html; charset=utf-8",
    )


@api_router.get("/sites/my", response_model=list[SiteResponse])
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
        ),
    ]


@api_router.get("/sites/{site_id}", response_model=SiteResponse)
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


@api_router.get("/sites/{site_id}/html", response_class=HTMLResponse)
async def get_site_html(site_id: str):
    try:
        with open("index.html", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Сайт еще не сгенерирован</h1>", status_code=404)


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


app.include_router(api_router)


@app.get("/sites/{site_id}/html", response_class=HTMLResponse)
async def get_site_html_preview(site_id: str):
    import httpx
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{settings.S3_ENDPOINT_URL}/{settings.S3_BUCKET_NAME}/index.html",
            )
            response.raise_for_status()
            return HTMLResponse(content=response.text)
    except Exception:
        return HTMLResponse(content="<h1>Сайт еще не сгенерирован</h1>", status_code=404)


app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
