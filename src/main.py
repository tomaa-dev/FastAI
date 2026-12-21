from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, FastAPI, Path, Request
from fastapi.responses import HTMLResponse, Response, StreamingResponse
from fastapi.staticfiles import StaticFiles

from src.dependencies import lifespan
from src.env_settings import settings
from src.generator_service import generate_html_stream
from src.schemas import GenerateRequest, SiteCreateRequest, SiteResponse, UserProfile

app = FastAPI(lifespan=lifespan)


api_router = APIRouter(prefix="/frontend-api")


@api_router.get("/users/me", response_model=UserProfile)
def get_user_me():
    return UserProfile(
        email="example@example.com",
        is_active=True,
        profile_id=1,
        registered_at=datetime.now(),
        updated_at=datetime.now(),
        username="user123",
    )


@api_router.post("/sites/create", response_model=SiteResponse)
def create_site(request: SiteCreateRequest, http_request: Request):
    title = request.title or request.name or "Без названия"
    return SiteResponse(
        id="123",
        site_id="123",
        title=title,
        prompt=request.prompt,
        created_at=datetime.now(),
        updated_at=datetime.now(),
        html_url=f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/index.html",
        screenshot_url=f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/index.png",
        html_code_url=f"{http_request.base_url}sites/123/html",
    )


@api_router.post("/sites/{site_id}/generate")
async def generate_site(
    site_id: Annotated[str, Path(description="ID сайта")],
    request: GenerateRequest,
    http_request: Request,
):
    state = http_request.app.state
    return StreamingResponse(
        generate_html_stream(request.prompt, state.s3_client, state.gotenberg_client),
        media_type="text/html; charset=utf-8",
    )


@api_router.get("/sites/my", response_model=list[SiteResponse])
def get_my_sites(http_request: Request):
    return [
        SiteResponse(
            id="123",
            site_id="123",
            title="Мой сайт",
            prompt="Промпт",
            created_at=datetime.now(),
            updated_at=datetime.now(),
            html_url=f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/index.html",
            screenshot_url=f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/index.png",
            html_code_url=f"{http_request.base_url}sites/123/html",
        ),
    ]


@api_router.get("/sites/{site_id}", response_model=SiteResponse)
def get_site(site_id: str, http_request: Request):
    return SiteResponse(
        id=site_id,
        site_id=site_id,
        title="Сайт",
        prompt="Промпт",
        created_at=datetime.now(),
        updated_at=datetime.now(),
        html_url=f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/index.html",
        screenshot_url=f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/index.png",
        html_code_url=f"{http_request.base_url}sites/{site_id}/html",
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
                f"{str(settings.s3.ENDPOINT_URL).rstrip('/')}/{settings.s3.BUCKET_NAME}/index.html",
            )
            response.raise_for_status()
            return HTMLResponse(content=response.text)
    except Exception:
        return HTMLResponse(content="<h1>Сайт еще не сгенерирован</h1>", status_code=404)


app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
