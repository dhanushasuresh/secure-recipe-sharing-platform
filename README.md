# Secure Recipe Sharing Platform

This project is a beginner-friendly full-stack app: Flask backend + React (Vite) frontend.

Backend (in `backend/`):
- Flask REST API
- MongoDB via PyMongo
- JWT authentication via Flask-JWT-Extended
- Passwords hashed with Passlib (bcrypt)
- Validation with Pydantic

Frontend (in `frontend/`):
- React + Vite
- Axios for HTTP client
- React Router DOM for routing

Quick start

1. Backend

```bash
cd backend
python -m pip install -r requirements.txt
python app.py
```

By default the backend expects MongoDB at `mongodb://localhost:27017/recipe_app`.

2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

Notes
- API base URL can be changed via `VITE_API_URL` environment variable for the frontend.
- JWT tokens are stored in `localStorage` under `access_token`.
