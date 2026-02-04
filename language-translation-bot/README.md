# Language Translation Bot

## Project Overview
A full-stack language translation bot that uses a Flask REST API and the LibreTranslate service to translate English text into Spanish, French, German, Hindi, or English. The frontend is built with HTML, CSS, and vanilla JavaScript and communicates with the backend via `fetch()` without page reloads.

## Setup Instructions
1. Ensure Python 3 is installed.
2. Install backend dependencies:
   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Configure environment variables:
   ```bash
   cp .env.example .env
   ```
   Update `LIBRETRANSLATE_URL` and `LIBRETRANSLATE_API_KEY` if needed.

## Run Instructions
1. Start the Flask API:
   ```bash
   cd backend
   source .venv/bin/activate
   python app.py
   ```
2. Open the frontend:
   - Serve the `frontend` folder with any static server, for example:
     ```bash
     cd frontend
     python3 -m http.server 8080
     ```
   - Visit `http://localhost:8080` in your browser.

## API Usage Example
```bash
curl -X POST http://localhost:5000/api/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"Hello world","source":"en","target":"es"}'
```

Response:
```json
{
  "translatedText": "Hola mundo"
}
```
