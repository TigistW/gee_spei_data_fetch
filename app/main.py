from fastapi import FastAPI
from .api.spei_api import router as spei_router
from .api.health import router as healthy
app = FastAPI(title="Woreda SPEI API")

app.include_router(spei_router)
app.include_router(healthy)