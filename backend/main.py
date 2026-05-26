from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError, SQLAlchemyError

from config import get_settings
from database import Base, engine
from routes import admin, contact, projects


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Premium portfolio, lead, and project API for SantWeb.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def on_startup() -> None:
    try:
        Base.metadata.create_all(bind=engine)
    except OperationalError as exc:
        raise RuntimeError(
            "Could not connect to PostgreSQL. Check DATABASE_URL in backend/.env. "
            "Example: postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/santweb"
        ) from exc


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(_: Request, exc: SQLAlchemyError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "A database error occurred.", "error": exc.__class__.__name__},
    )


@app.get("/health", tags=["system"])
async def health_check() -> dict[str, str]:
    return {"status": "healthy", "service": settings.app_name}


app.include_router(contact.router)
app.include_router(projects.router)
app.include_router(admin.router)
