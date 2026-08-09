from fastapi import FastAPI
from database import engine, Base
import models.author_model
import models.book_model
from routers.book_router import router as book_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Library Management - Day 12 1-N Relationships",
    version="1.0.0"
)

app.include_router(book_router)