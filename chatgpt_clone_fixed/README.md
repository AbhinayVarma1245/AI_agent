# ChatGPT-like Agent (Fixed) - Ready for Render

This project contains a FastAPI backend and a simple frontend. Backend should be deployed to Render.
Frontend is a static HTML/JS file that calls the backend API.

## Files
- `backend/` - FastAPI app (main.py)
- `frontend/` - static site (index.html, script.js)
- `run_all.bat` - local helper to run backend and open frontend
- `README.md` - this file

## Local testing
1. Set your GROQ_API_KEY in CMD or PowerShell (same terminal):
   - CMD: `set GROQ_API_KEY=your_key_here`
   - PowerShell: `$env:GROQ_API_KEY='your_key_here'`
2. From project root:
   - Create venv and install deps (optional):
     ```bash
     python -m venv .venv
     .venv\\Scripts\\activate
     pip install -r backend/requirements.txt
     ```
   - Start backend:
     ```bash
     python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
     ```
   - Open `frontend/index.html` in browser or use `run_all.bat` (Windows).

## Deploying backend to Render (quick steps)
1. Create a new Web Service on Render using your GitHub repo (or connect via manual deploy).
2. Set the **Build Command** to (optional):
   ```bash
   pip install -r backend/requirements.txt
   ```
3. Set the **Start Command** to:
   ```bash
   uvicorn backend.main:app --host 0.0.0.0 --port $PORT
   ```
4. Add an environment variable in Render dashboard:
   - `GROQ_API_KEY` = your_groq_key_here
5. Deploy. The backend will be available at `https://<your-service>.onrender.com`.
6. Update `frontend/backendUrl` input with your backend URL and use the app.

## Notes
- Keep your `GROQ_API_KEY` secret. Use Render environment variables.
- If you see model decommission errors, change the model in frontend to a supported one.
- For production, consider adding rate-limiting, authentication, and request validation.
