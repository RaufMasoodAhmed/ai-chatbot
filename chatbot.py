import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load the GEMINI_API_KEY from your .env file
load_dotenv()

# Initialize the Gemini client
client = genai.Client()

# Create a stateful chat session
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are a helpful, concise assistant."
    )
)

print("Chatbot is live! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "exit":
        print("Goodbye!")
        break

    if not user_input.strip():
        continue

    try:
        response = chat.send_message(user_input)
        print(f"\nBot: {response.text}\n")
    except Exception as e:
        print(f"\n[Error]: {e}\n")