import re
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Notice(BaseModel):
    text: str

@app.post("/split")
def split(notice: Notice):
    parts = re.split(r"(?<=[.!?])\s+|\n+", notice.text.strip())
    return [{"id": i, "en": s} for i, s in enumerate(filter(None, parts), 1)]