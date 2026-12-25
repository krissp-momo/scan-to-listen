import os
import re
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()

class Notice(BaseModel):
    text: str

class TranslateRequest(BaseModel):
    sentence: str
    target_lang: str  # e.g., "Gujarati" or "Hindi"

@app.post("/split")
def split(notice: Notice):
    parts = re.split(r"(?<=[.!?])\s+|\n+", notice.text.strip())
    return [{"id": i, "en": s} for i, s in enumerate(filter(None, parts), 1)]

@app.post("/translate")
def translate(req: TranslateRequest):
    prompt = (
        f"Translate the following public notice sentence into everyday spoken {req.target_lang}. "
        f"Keep familiar English words like 'parking' if commonly used. "
        f"Return only the translated sentence.\n\n{req.sentence}"
    )
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return {"original": req.sentence, "lang": req.target_lang, "translation": response.text.strip()}