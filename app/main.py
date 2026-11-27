from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from app.routers import auth, habits

app = FastAPI()

app.add_middleware(
    SessionMiddleware,
    secret_key="super-secret-habit-tracker-key-2026",
    max_age=60 * 60 * 24 * 7,
    same_site="lax",
    https_only=False,
)

app.include_router(auth.router)
app.include_router(habits.router)

app.mount("/", StaticFiles(directory="static", html=True), name="static")
