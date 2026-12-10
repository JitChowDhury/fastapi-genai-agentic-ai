from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import create_tables
from routes.reviews import router as reviews_router

@asynccontextmanager
async def fastapi_lifespan(app:FastAPI):
    create_tables()
    print("Database tables created")
    yield
    print("Shutting down the app")


app = FastAPI(
    title="RangManch",
    description="Theatre reviews API for pune rangmanch",
    lifespan=fastapi_lifespan
)

app.include_router(reviews_router)

@app.get("/")
def root():
    return {"Hello World"}
 