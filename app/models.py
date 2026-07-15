from pydantic import BaseModel


class Gallery(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
