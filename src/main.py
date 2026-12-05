from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from datetime import datetime
from schemas import UserProfile


app = FastAPI()


@app.get("/users/me", response_model=UserProfile)
def get_user_me():
    return UserProfile(
        email="example@example.com",
        isActive=True,
        profileId="1",
        registeredAt=datetime.now(),
        updatedAt=datetime.now(),
        username="user123"
    )


@app.get("/frontend-api/users/me", response_model=UserProfile)
def get_user_me_frontend():
    return get_user_me()


app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
