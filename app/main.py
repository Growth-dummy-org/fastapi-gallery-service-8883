from fastapi import FastAPI

from . import store
from .models import Gallery

# build variant 3
app = FastAPI(title="Gallery service", version="0.1.3")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/gallerys")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/gallerys")
def create(item: Gallery):
    store.add(item.name)
    return item
