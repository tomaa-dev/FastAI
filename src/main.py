import asyncio
from fastapi import FastAPI, Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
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
    return SiteResponse(
        site_id="123", 
        title=request.title, 
        prompt=request.prompt,
        created_at=datetime.now(), 
        updated_at=datetime.now(),
        html_url="http://example.com/site.html", 
        screenshot_url="http://example.com/screen.png"
    )


@app.post("/sites/{site_id}/generate")
@app.post("/frontend-api/sites/{site_id}/generate")
async def generate_site(site_id: str = Path(..., description="ID сайта")):
    async def html_streamer():
        yield "<!DOCTYPE html>\n<html>\n<head>\n<title>Generated Site</title>\n</head>\n<body>\n"
        await asyncio.sleep(0.5)
        yield f"<h1>Site ID: {site_id}</h1>\n"
        await asyncio.sleep(0.5)
        yield "<p>This is a mocked generation streaming...</p>\n"
        await asyncio.sleep(0.5)
        yield "</body>\n</html>"

    return StreamingResponse(html_streamer(), media_type="text/html")


@app.get("/sites/my", response_model=list[SiteResponse])
@app.get("/frontend-api/sites/my", response_model=list[SiteResponse])
def get_my_sites():
    return [
        SiteResponse(
            site_id="1", 
            title="My Site 1", 
            prompt="Prompt 1",
            created_at=datetime.now(), 
            updated_at=datetime.now(),
            html_url="http://example.com/1.html", 
            screenshot_url="http://example.com/1.png"
        )
    ]


@app.get("/sites/{site_id}", response_model=SiteResponse)
@app.get("/frontend-api/sites/{site_id}", response_model=SiteResponse)
def get_site(site_id: str):
    return SiteResponse(
        site_id=site_id, title="Mock Site", prompt="Mock Prompt",
        created_at=datetime.now(), updated_at=datetime.now(),
        html_url="http://example.com/site.html", screenshot_url="http://example.com/screen.png"
    )


app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
