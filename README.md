# ?? PetroSentinel AI (formerly Safeguard AI)
### Smart India Hackathon (SIH 26165) — Oil India Limited

An enterprise-grade AI platform that detects escalating safety incident patterns across Oil India's Duliajan facility in Assam. Using NLP, a Temporal Knowledge Graph, and multi-factor risk scoring, it connects isolated hazard reports across time, equipment, and locations to predict Serious Injuries and Fatalities (SIF) before they happen.

---

## ?? What's New (Latest Updates)
* **Official Government UI**: Transitioned to a strict, formal Indian Government Deep Navy Blue (#003366) theme with 100% opaque white text globally, replacing "AI-made" gradients with a highly professional aesthetic.
* **Formal PDF Reporting (Compliance-Ready)**: The export engine now generates strict, official PDFs using Times-Roman font in 100% black ink, stripping all UI colors to match official filing requirements.
* **Collapsible Top Navbar**: Replaced the sidebar with a sleek, collapsible top navigation bar using Google Material Icons to maximize dashboard screen real estate.
* **HSE Escalation Workflows**: Added direct Escalate to HSE, Delay, and Mark Complete action buttons to immediately route critical precursors to local safety officers.

---

## ??? Tech Stack & Architecture Justification

### 1. Frontend (User Interface)
* **React.js & Vite**: Chosen for lightning-fast hot-module replacement during development and component-based architecture for managing complex, real-time dashboard states.
* **Cytoscape.js**: The industry standard for network visualization. Used to render the interactive Temporal Knowledge Graph to visually map precursor chains.
* **Leaflet.js**: Lightweight, mobile-friendly mapping library used for the Facility Heatmap (Duliajan, Assam) without requiring heavy Google Maps API keys.

### 2. Backend (Core Engine)
* **Python & FastAPI**: High-performance, asynchronous web framework perfectly suited for serving Machine Learning models and handling real-time API requests.
* **spaCy & Scikit-Learn**: Used for Named Entity Recognition (230 domain terms) and Logistic Regression classification (97.4% accuracy). Chosen because they are blazingly fast and run locally, avoiding the high latency of sending every raw report to a cloud LLM.
* **ReportLab**: Python's most robust PDF generation library. Used to programmatically construct strict, un-styled, enterprise-compliant PDF documents.

### 3. Artificial Intelligence (GenAI & Explainability)
* **Google Gemini (2.5/3.6 Flash)**: Chosen for its massive context window and speed. Used for dynamic "Why Now?" explanations, natural language Chatbot interactions, and Hinglish-to-English translations.
* **SHAP/LIME logic**: Implemented to provide transparent, explainable AI (XAI) feature contribution charts so human officers know exactly *why* a risk score was assigned.

### 4. Persistence & Security
* **SQLite / JSON**: Used for rapid prototyping, zero-config local persistence, and offline fallback.
* **MongoDB**: Enterprise document store for scaling raw unstructured report ingestion.
* **Spring Boot (Java)**: Handles JWT Authentication and Role-Based Access Control (RBAC) for production deployment compliance.

---

## ?? Key Features

| Feature | Description |
| :--- | :--- |
| **NLP Entity Extraction** | 230 Oil India domain terms — equipment, hazards, locations, Hindi-mixed reports |
| **ML Classification** | TF-IDF + Logistic Regression — 97.4% accuracy on unseen test data |
| **Temporal Knowledge Graph** | NetworkX graph linking incidents, equipment, locations over time |
| **14-Factor Risk Engine** | Frequency, recency, severity trend, SIF pathway, cross-equipment correlation, time decay |
| **9 AI Engine Modules** | Predictions, Anomalies, GNN, Fatigue, RAG, Explainability, Alerts, ML Metrics, vs Manual |
| **SHAP/LIME Explainability**| Horizontal bar charts showing which words and factors drove each classification |
| **Hindi/Hinglish Support** | Auto-detect + Gemini AI translation - field workers write in Hinglish, officers read in English |
| **AI Explanations** | Google Gemini generates natural-language "Why Now?" briefings (background thread for speed) |
| **Real-Time Alerts** | CRITICAL/WARNING alerts with acknowledge/dismiss/escalate workflow |
| **Interactive Chatbot** | Gemini-powered safety assistant with quick questions |
| **Facility Heatmap** | Leaflet.js map of Oil India's Duliajan facility locations |
| **Risk Trajectory Chart** | Chart.js time-series of risk score escalation |
| **PDF/Excel Upload** | Ingest safety reports from uploaded documents |
| **PDF Report Export** | Formal, compliance-ready Oil India-branded PDF with timeline and risk scores |

---

## ?? ML Performance

| Metric | Value |
| :--- | :--- |
| **Dataset** | 190 reports (5 styles: clean, messy, Hindi-mixed, escalation, edge cases) |
| **Classification Accuracy**| 97.4% on held-out test set (80/20 stratified split) |
| **Cross-Validation** | 98.9% ± 1.3% (5-fold) |
| **NLP Vocabulary** | 230 Oil India domain terms |
| **Classes** | 7 merged categories (Fall/Slip, Chemical/Gas, Electrical, Thermal, etc.) |

**Per-Class F1 Scores**
| Class | Precision | Recall | F1-Score |
| :--- | :--- | :--- | :--- |
| Chemical/Gas | 1.00 | 0.92 | 0.96 |
| Cut/Abrasion | 1.00 | 1.00 | 1.00 |
| Electrical | 1.00 | 1.00 | 1.00 |
| Fall/Slip | 0.90 | 1.00 | 0.95 |
| Weighted Avg | 0.98 | 0.97 | 0.97 |

---

## ??? Architecture

`	ext
Report Text (typed, uploaded, or from dataset)
¦
?
+-----------------------------------------------------+
¦ 1. NLP Engine (spaCy + SentenceTransformers)        ¦
¦ - Entity extraction (230 domain terms)              ¦
¦ - Semantic embeddings (all-MiniLM-L6-v2)            ¦
¦ - Hindi/English code-switch handling                ¦
+-----------------------------------------------------+
¦
?
+-----------------------------------------------------+
¦ 2. ML Classifier (TF-IDF + Logistic Regression)     ¦
¦ - 7-class incident categorization                   ¦
¦ - 97.4% accuracy on held-out test data              ¦
+-----------------------------------------------------+
¦
?
+-----------------------------------------------------+
¦ 3. Temporal Knowledge Graph (NetworkX)              ¦
¦ - Links incidents ? equipment ? locations           ¦
¦ - Time-aware relationships                          ¦
+-----------------------------------------------------+
¦
?
+-----------------------------------------------------+
¦ 4. 14-Factor Risk Engine                            ¦
¦ - Frequency, Recency, Severity Trend, SIF Pathway   ¦
¦ ? Risk Score: 0-100, trajectory: ESCALATING/STABLE  ¦
+-----------------------------------------------------+
¦
?
+-----------------------------------------------------+
¦ 5. AI Explanation (Google Gemini)                   ¦
¦ - "Why Now?" natural language briefing              ¦
¦ - Falls back to template if API unavailable         ¦
+-----------------------------------------------------+
¦
?
+-----------------------------------------------------+
¦ 6. Frontend Dashboard (React + Vite)                ¦
¦ - Official Navy Theme, Collapsible Navbar           ¦
¦ - Analytics: Charts, heatmap, equipment stats       ¦
¦ - Event Graph: Cytoscape.js knowledge graph         ¦
+-----------------------------------------------------+
`

---

## ?? How to Run Locally (Step-by-Step)

### What You Need First
* **Python (3.9+)**: python --version (Ensure it is added to PATH on Windows)
* **Node.js (18+)**: 
ode --version
* **Git**: git --version

### Step 1 - Clone the Project
`ash
git clone https://github.com/peeyush521/Sih-oil7.git
cd Sih-oil7
`

### Step 2 - Install Python Packages
`ash
pip install -r requirements.txt
`

### Step 3 - Download the spaCy Language Model
`ash
python -m spacy download en_core_web_sm
`

### Step 4 - Set the Gemini API Key (Optional but Recommended)
The system works WITHOUT an API key using template-based fallback explanations, but for the chatbot and deep AI reasoning:
* **Windows PowerShell**: $env:GEMINI_API_KEY="your_api_key_here"
* **Mac/Linux**: export GEMINI_API_KEY=your_api_key_here

### Step 5 - Build the Frontend
`ash
cd frontend
npm install
npm run build
cd ..
`

### Step 6 - Start the Backend Server
`ash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
`
Wait until you see INFO: Uvicorn running on http://127.0.0.1:8000. Keep this terminal open!

### Step 7 - Open in Your Browser
Navigate to [http://127.0.0.1:8000](http://127.0.0.1:8000/)

---

## ??? Chatbot — What to Ask
The Gemini-powered chatbot answers questions about loaded safety data:
* *"Which location is most hazardous?"*
* *"What are the danger zones?"*
* *"What should I do next?"*
* *"Which equipment is most dangerous?"*
* *"Is the risk increasing?"*

---

## ?? Troubleshooting

| Issue | Fix |
| :--- | :--- |
| ModuleNotFoundError: spacy | Run pip install -r requirements.txt |
| Can't find model en_core_web_sm | Run python -m spacy download en_core_web_sm |
| Frontend shows "Frontend not built yet" | Run cd frontend && npm install && npm run build |
| Chatbot says "Gemini API not configured" | Set GEMINI_API_KEY environment variable |
| Port 8000 already in use | Kill the process running on port 8000 (e.g., 
etstat -ano) |

---

## ?? License
Built for **Smart India Hackathon 2026 — Oil India Limited**.
Designed for safety. Engineered for impact. ????
