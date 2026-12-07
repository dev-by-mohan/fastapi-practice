from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def welcome():
    return "Hi User"


@app.get("/welcome/{name}")
def query(name: str):
    return f"Hi {name}"
