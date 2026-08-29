from fastapi import FastAPI

from app.config import APP_TITLE, APP_DESCRIPTION
from app.routers import contacts


app = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
)


app.include_router(contacts.router)


@app.get("/")
def root():
    return {"message": "Welcome to the Contact API"}