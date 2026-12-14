import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()

app = FastAPI()
client = genai.Client()

BASE_DIR = Path(__file__).resolve().parent

# Serve all files inside the static/ folder (such as icon.png) at /static/...
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

class MessageItem(BaseModel):
    role: str
    text: str

class ChatRequest(BaseModel):
    message: str
    history: list[MessageItem] = []

@app.get("/")
def serve_ui():
    return FileResponse(BASE_DIR / "static" / "index.html")

@app.post("/chat")
def handle_chat(req: ChatRequest):
    try:
        contents = [
            types.Content(
                role=item.role,
                parts=[types.Part.from_text(text=item.text)]
            )
            for item in req.history
        ]
        contents.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=req.message)]
            )
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction="You are a helpful, concise assistant."
            )
        )
        return {"reply": response.text}
    except Exception as e:
        return {"error": str(e)}