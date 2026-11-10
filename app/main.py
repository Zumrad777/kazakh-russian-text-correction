from fastapi import FastAPI

from app.api.routes import router
from app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    description=(
        "API for spelling correction of Kazakh-Russian "
        "mixed texts and translation into Kazakh and English."
    ),
)

app.include_router(router)