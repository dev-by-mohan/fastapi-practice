from fastapi import FastAPI

app = FastAPI()


@app.get("/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path}


from pydantic import BaseModel


class Item(BaseModel):
    name: str = "hi"
    description: str | None = None
    price: float = 90.0
    tax: float | None = None


app = FastAPI()


@app.post("/items/")
async def create_item(item: Item):
    return item
