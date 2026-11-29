from contextlib import asynccontextmanager
from sqlalchemy.exc import IntegrityError
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from .database import BACKEND
from .seed import initialize
from .routers import auth, me, editor

@asynccontextmanager
async def lifespan(app):
    initialize()
    yield

app=FastAPI(title="Новости университета", version="2.1", lifespan=lifespan)

@app.exception_handler(IntegrityError)
async def invalid_relation(request, exc):
    return JSONResponse({"detail":"Проверьте ссылки и уникальность данных"},status_code=400)

@app.middleware("http")
async def protect(request: Request, call_next):
    origin=request.headers.get("origin")
    if request.method=="POST" and origin and origin!=str(request.base_url).rstrip("/"):
        return JSONResponse({"detail":"Недопустимый источник запроса"},status_code=403)
    response=await call_next(request)
    if request.url.path.startswith("/api/"):
        response.headers["Cache-Control"]="no-store"
    return response

for router in (auth.router,me.router,editor.router):
    app.include_router(router,prefix="/api")
app.mount("/", StaticFiles(directory=BACKEND.parent/"frontend",html=True), name="frontend")
