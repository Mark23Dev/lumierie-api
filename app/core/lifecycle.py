from contextlib import asynccontextmanager
from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up...")
    # init event dispatcher
    # connect to db
    # preload cache

    yield
    print("Shutting down")