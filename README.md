# Intelligent Restaurant Service Monitoring

Frontend React application (exported from Google Stitch and packaged with Vite) paired with a local FastAPI backend and synthetic table state-machine simulator.

## Requirements
- Node.js 20.19+ or 22.12+ (Node.js 22 LTS recommended) and npm
- Python 3.12 with `resto-api` environment (FastAPI, Uvicorn, pandas, joblib, scikit-learn 1.6.1, XGBoost)

## Run locally (3 terminals)

### 1. FastAPI Backend
`mamba activate resto-api`
`cd backend`
`uvicorn main:app --reload --port 8000`

### 2. React Frontend
`npm install`
`npm run dev`
Open the URL printed in the terminal, normally `http://localhost:5173`.

### 3. Table State Simulator
`python3 backend/simulator.py`
Steps `Meja_1`, `Meja_2`, and `Meja_3` through `KOSONG`, `TERISI-MENUNGGU`, `DILAYANI`, and `TERISI-SUDAH DILAYANI` and posts live counts to `POST /api/telemetry`.

## Production build
- `npm run build` creates the production files in `dist/`.
- `npm run preview` previews that build locally.

## API Endpoints
- `POST /api/telemetry` — Accepts table/waiter/customer counts and updates the predicted wait time using `restaurant_wait_time_model.pkl`.
- `GET /api/status` — Returns the latest state and wait-time prediction.
- `GET /api/v1/analytics/overview` — Returns the latest overview snapshot.

## Included application areas
Splash/loading, Login, Register, Overview, Live Monitoring, Table Management, Customer Queue, Service Performance, Staff Management, Analytics & Reports, Camera & Video, Notifications, Activity Logs, User Profile, and Settings.

## Important implementation notes
- The source supplied by Stitch is a bundled React application (`src/app.bundle.js`).
- The `backend/` directory provides a local FastAPI API (`main.py`) backed by `restaurant_wait_time_model.pkl` and a synthetic feeder (`simulator.py`). It is not yet connected to a production PostgreSQL database or live computer-vision camera pipeline.
- Camera access requires browser permission and works on localhost or a secure HTTPS origin.
- The optional backend URL is documented in `.env.example`.

## Export source
Keep `PKM AI.zip` as the original Stitch design export.
