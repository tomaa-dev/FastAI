import asyncio
from fastapi import FastAPI, Path
from fastapi import Response
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, StreamingResponse
from datetime import datetime
from src.schemas import UserProfile, SiteCreateRequest, SiteResponse


app = FastAPI()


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
        html_url="http://example.com", 
        screenshot_url="http://example.com",
        htmlCodeUrl="/sites/123/html",
    )


@app.post("/sites/{site_id}/generate")
@app.post("/frontend-api/sites/{site_id}/generate")
async def generate_site(site_id: str = Path(..., description="ID сайта")):
    async def stream():
        yield "<html><body>"
        await asyncio.sleep(0.5)
        yield f"<h1>Генерация сайта {site_id}</h1>"
        await asyncio.sleep(0.5)
        yield "</body></html>"
    return StreamingResponse(stream(), media_type="text/html")


@app.get("/sites/my", response_model=list[SiteResponse])
@app.get("/frontend-api/sites/my", response_model=list[SiteResponse])
def get_my_sites():
    return [
        SiteResponse(
            id="1", 
            site_id="1", 
            title="Мой сайт", 
            prompt="Промпт",
            created_at=datetime.now(), 
            updated_at=datetime.now(),
            html_url="http://example.com", 
            screenshot_url="http://example.com",
            htmlCodeUrl="/sites/1/html",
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
        html_url="http://example.com", 
        screenshot_url="http://example.com",
        htmlCodeUrl=f"/sites/{site_id}/html",
    )


@app.get("/sites/{site_id}/html", response_class=HTMLResponse)
def get_site_html(site_id: str):
    image = (
        "data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' "
        "width='600' height='300'><rect width='100%25' height='100%25' "
        "fill='%234f46e5'/></svg>"
    )
    sections = "".join(
        f"<section style='min-height:400px'><h2>Раздел {i}</h2>"
        f"<img src=\"{image}\" style='max-width:100%'></section>"
        for i in range(1, 6)
    )
    return f"<html><body><h1>Генерация сайта {site_id}</h1>{sections}</body></html>"


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return Response(status_code=204)


app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
