from enum import StrEnum
from fastapi import FastAPI


class size_(StrEnum):
    small = "small"
    medium = "medium"
    large = "large"


app = FastAPI()


@app.get("/size/{size}")
def get_size(size: size_):
    if size == size_.small:
        return "You selected small size"
    elif size == size_.medium:
        return "You selected medium size"
    return "You selected large size"
