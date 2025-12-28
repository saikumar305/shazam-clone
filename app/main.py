from fastapi import FastAPI
from .database import engine, Base
from .models import Song, Fingerprint

from .routers.upload import router as songs_router
from .routers.recognize import router as recognize_router


app = FastAPI(
    title="shazam-clone",
    description="A music recognition API similar to Shazam.",
    version="1.0.0",
)
app.include_router(songs_router)
app.include_router(recognize_router)


@app.on_event("startup")
async def startup_event():
    # Create database tables
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Welcome to the shazam-clone API!"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="localhost", port=8000)
