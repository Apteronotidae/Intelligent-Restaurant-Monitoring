# Intelligent Restaurant Service Monitoring

Frontend React application exported from Google Stitch and packaged with Vite. The Stitch export already contains a bundled React single-page application with the application routes and UI.

## Requirements
- Node.js 20.19+ or 22.12+ (Node.js 22 LTS recommended)
- npm

## Run on Windows
1. Extract this ZIP.
2. Open the extracted `Intelligent-Restaurant-Monitoring` folder in VS Code.
3. Open Terminal → New Terminal.
4. Run `npm install`.
5. Run `npm run dev`.
6. Open the URL printed in the terminal, normally http://localhost:5173.

## Production build
- `npm run build` creates the production files in `dist/`.
- `npm run preview` previews that build locally.

## Included application areas
Splash/loading, Login, Register, Overview, Live Monitoring, Table Management, Customer Queue, Service Performance, Staff Management, Analytics & Reports, Camera & Video, Notifications, Activity Logs, User Profile, and Settings.

## Important implementation notes
- The source supplied by Stitch is a bundled React application. This package preserves that compiled application rather than pretending it is a hand-refactored component-by-component source project.
- The UI includes demo/synthetic data and local browser state. It is not connected to a production FastAPI/PostgreSQL backend unless you configure and implement that integration.
- Computer-vision overlays and wait-time predictions must be treated as demo/simulation unless a real backend/model is connected.
- Camera access requires browser permission and works on localhost or a secure HTTPS origin.
- The optional backend URL is documented in `.env.example`; no backend is included in this frontend ZIP.

## Export source
The original Stitch HTML screens are not deleted or modified in your uploaded ZIP. Keep `PKM AI.zip` as the original design export.
