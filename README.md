# PetroSentinel AI (Industrial Safety Intelligence)

PetroSentinel AI is an advanced, proactive industrial safety intelligence platform designed for Oil India Limited. It moves beyond reactive safety measures by leveraging AI to detect **SIF (Serious Injury or Fatality) precursors** before accidents happen.

## Key Features
* **Real-Time Precursor Detection**: Analyzes safety reports and sensor data to predict escalating risk trajectories.
* **Temporal Knowledge Graph**: Interactive Cytoscape visualization of hazard pathways and related events.
* **HSE Escalation**: Direct one-click escalation to local safety units for high-risk (CRITICAL) events.
* **Facility Location Heatmap**: Geographical distribution of identified hazards using Leaflet.
* **Formal PDF Reporting**: Generates standardized, formal HSE reports (Times-Roman, 100% black ink) using ReportLab.
* **Official UI**: Clean, high-contrast UI tailored for official government usage (Navy Blue background, 100% white text).

## Tech Stack
* **Frontend**: React, Vite, Cytoscape.js (Graphs), React-Leaflet (Maps)
* **Backend**: Python, FastAPI, Uvicorn, ReportLab (PDF Generation)
* **Database**: SQLite (Local persistence)

## Running Locally

### 1. Start the Backend
The backend runs on Python and FastAPI. It serves the API endpoints for authentication, data processing, and PDF generation.

\\\ash
# Install Python dependencies
pip install -r requirements.txt

# Start the FastAPI server (runs on http://localhost:8000)
python -m uvicorn main:app --host 127.0.0.1 --port 8000
\\\

### 2. Start the Frontend
The frontend is a React application built with Vite.

\\\ash
# Navigate to the frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Start the Vite development server (runs on http://localhost:5173)
npm run dev
\\\

## Configuration
* **Environment Variables**: Make sure to set any required API keys (e.g., GEMINI_API_KEY for LLM features) in your environment before starting the backend.
