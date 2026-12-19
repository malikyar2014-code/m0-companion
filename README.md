# M0 Companion

An Android-first personal AI companion with a configurable identity, private memory, voice, and permission-gated phone actions.

## Initial milestone
- Kotlin + Jetpack Compose Android client
- FastAPI backend
- Companion identity and conversation API
- Explicit approval workflow for proposed device actions
- Model-provider adapter (mock provider initially; no API key required to run)

## Safety model
The assistant can propose actions, but device actions are not executed by the backend.
The Android client must show an approval screen and invoke an explicitly supported
Android integration only after the user approves. Sensitive actions require confirmation.

## Backend quick start
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs

## Android
Open `android/` in Android Studio (recent stable version with Kotlin and Compose support).
The first screen is a UI scaffold; connect it to the backend in the next milestone.
