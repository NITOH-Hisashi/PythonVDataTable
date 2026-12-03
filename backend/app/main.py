from fastapi import FastAPI

from config import settings

app = FastAPI()


@app.get("/")
def root():

    return {"host": settings.API_HOST, "port": settings.API_PORT}
