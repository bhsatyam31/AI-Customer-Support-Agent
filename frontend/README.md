# Customer Support AI — Frontend

A React + Vite chat interface for the existing FastAPI backend.

## Requirements
- Node.js (LTS) and npm
- The Customer Support AI FastAPI backend

## Run locally

Open a terminal in this `frontend` folder and run:

```powershell
npm install
npm run dev
```

Open the local URL printed by Vite (usually `http://localhost:5173`).

## Start the backend too

In a separate terminal, start the FastAPI app from the project root using the import path that worked in your setup, for example:

```powershell
python -m uvicorn Backend.main:app --reload
```

The frontend sends `POST` requests to:

`http://127.0.0.1:8000/chat`

## If the browser reports a CORS error

Add CORS middleware to `Backend/main.py` after creating `app`:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Restart FastAPI after saving the backend file.
