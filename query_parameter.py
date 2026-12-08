from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")
def hello(val: int = 0, limit: int = 10):
    return {"val": val, "limit": limit}


from fastapi import FastAPI

app = FastAPI()


@app.get("/items/{item_id}")
def read_item(item_id: str, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}
