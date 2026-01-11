from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from database import db

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    db.client = AsyncIOMotorClient(MONGO_URI)
    print("Connected to MongoDB")
    yield
    # Shutdown
    db.client.close()
    print("Disconnected from MongoDB")

app = FastAPI(lifespan=lifespan, title="LiveKit SaaS API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow Next.js frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from routes import auth_routes, livekit_routes
app.include_router(auth_routes.router)
app.include_router(livekit_routes.router)

@app.get("/")
def read_root():
    return {"message": "LiveKit SaaS API is running"}
