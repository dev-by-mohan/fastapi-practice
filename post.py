from pydantic import BaseModel
from fastapi import FastAPI


class Item(BaseModel):
    scale: float
    price: float


app = FastAPI()


@app.post("/items/")
def create_item(item: Item):
    return item
