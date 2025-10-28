from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.routers.pages import router as pages_router
from app.routers.ws import router as ws_router

app = FastAPI(title="FastAPI WebSocket Chat")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(pages_router)
app.include_router(ws_router)
