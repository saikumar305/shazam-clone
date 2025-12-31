import os
from app.db.init_db import init_db
from fastapi import FastAPI
from app.routers.ingest import router as ingest_router
from app.routers.identify import router as identify_router
from dotenv import load_dotenv
load_dotenv()


app = FastAPI(
    title="shazam-clone",
    description="A music recognition API similar to Shazam.",
    version="1.0.0",
)
app.include_router(ingest_router)
app.include_router(identify_router)


@app.on_event("startup")
async def startup_event():
    # Only initialize database if DATABASE_URL is set
    if os.getenv("DATABASE_URL"):
        init_db()
    else:
        print("Warning: DATABASE_URL not set. Database initialization skipped.")


@app.get("/")
def root():
    return {"message": "Welcome to the shazam-clone API!"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="localhost", port=8000)
