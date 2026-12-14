import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()

app = FastAPI()
client = genai.Client()

# Create a stateful chat session
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are a helpful, concise assistant."
    )
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def serve_ui():
    return FileResponse("static/index.html")

@app.post("/chat")
def handle_chat(req: ChatRequest):
    try:
        response = chat.send_message(req.message)
        return {"reply": response.text}
    except Exception as e:
        return {"error": str(e)}

@app.post("/reset")
def reset_chat():
    global chat
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=types.GenerateContentConfig(
            system_instruction="You are a helpful, concise assistant."
        )
    )
    return {"status": "reset"}