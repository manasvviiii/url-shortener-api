from fastapi import FastAPI
from .database import Base, engine
from .routes import url

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(url.router)

@app.get("/")
def root():
    return {"message": "URL Shortener API running"}