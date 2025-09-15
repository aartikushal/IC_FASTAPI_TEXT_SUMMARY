from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

GEMINI_API_KEY = "AIzaSyAK4gprY04BltMbfknoFipwb9EX58Ad17M"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"

class SummarizationRequest(BaseModel):
    prompt: str
    max_tokens: int = 500

@app.post("/generate-story")
def generate_story(request: SummarizationRequest):
    headers = {
        "Content-Type": "application/json"
    }
    params = {
        "key": GEMINI_API_KEY
    }
    payload = {
        "contents": [
            {"parts": [{"text": f"Summarize the following text in a concise and clear way:\n\n{request.prompt}"}]}
        ],
        "generationConfig": {
            "maxOutputTokens": request.max_tokens
        }
    }

    response = requests.post(GEMINI_API_URL, headers=headers, params=params, json=payload)


    

    if response.status_code != 200:
        return {"error": response.text}

    data = response.json()
    story_text = data.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "")

    return {"story": story_text}
