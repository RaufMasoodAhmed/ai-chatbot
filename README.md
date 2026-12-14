# FastAPI Gemini Chatbot

A FastAPI web chatbot that uses Google's Gemini API. The browser interface is served from `static/index.html` and supports chat messages and conversation reset.

## Requirements

- Python 3.10 or newer
- A Google Gemini API key

## Setup

1. Create and activate a virtual environment:

   **Windows PowerShell**

   ```powershell
   py -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

## Run the web app

```bash
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000` in a browser.

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## Optional CLI chatbot

```bash
python chatbot.py
```

Type `exit` to stop the CLI chatbot.
