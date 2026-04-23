from fastapi import FastAPI

from app.api.routers.embeddings import router as embeddings_router
from app.services.startup import load_models

app = FastAPI()


app.include_router(embeddings_router, tags=["embeddings"])


@app.on_event("startup")
async def startup_event():
    print("Starting")
    load_models()
