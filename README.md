# PetroSentinel AI (formerly Safeguard AI)
### Smart India Hackathon (SIH 26165) — Oil India Limited

An enterprise-grade AI platform that detects escalating safety incident patterns across Oil India's Duliajan facility in Assam. Using NLP, a Temporal Knowledge Graph, and multi-factor risk scoring, it connects isolated hazard reports across time, equipment, and locations to predict Serious Injuries and Fatalities (SIF) before they happen.

---

## What's New (Latest Updates)
* **Official Government UI**: Transitioned to a strict, formal Indian Government Deep Navy Blue (#003366) theme with 100% opaque white text globally, replacing "AI-made" gradients with a highly professional aesthetic.
* **Formal PDF Reporting (Compliance-Ready)**: The export engine now generates strict, official PDFs using Times-Roman font in 100% black ink, stripping all UI colors to match official filing requirements.
* **Collapsible Top Navbar**: Replaced the sidebar with a sleek, collapsible top navigation bar using Google Material Icons to maximize dashboard screen real estate.
* **HSE Escalation Workflows**: Added direct Escalate to HSE, Delay, and Mark Complete action buttons to immediately route critical precursors to local safety officers.

---

## Tech Stack & Architecture Justification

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
* **SHAP/LIME logic**: Implemented to provide transparent, explainable AI (XAI) feature contribution charts so human officers know exactly why a risk score was assigned.

### 4. Persistence & Security
* **SQLite / JSON**: Used for rapid prototyping, zero-config local persistence, and offline fallback.
* **MongoDB**: Enterprise document store for scaling raw unstructured report ingestion.
* **Spring Boot (Java)**: Handles JWT Authentication and Role-Based Access Control (RBAC) for production deployment compliance.

---

## Key Features

| Feature | Description |
| :--- | :--- |
| **NLP Entity Extraction** | 230 Oil India domain terms - equipment, hazards, locations, Hindi-mixed reports |
| **ML Classification** | TF-IDF + Logistic Regression - 97.4% accuracy on unseen test data |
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

## ML Performance

| Metric | Value |
| :--- | :--- |
| **Dataset** | 190 reports (5 styles: clean, messy, Hindi-mixed, escalation, edge cases) |
| **Classification Accuracy**| 97.4% on held-out test set (80/20 stratified split) |
| **Cross-Validation** | 98.9% +/- 1.3% (5-fold) |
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

## Architecture

```mermaid
graph TD
    A[Report Text] -->|Ingested| B(1. NLP Engine)
    B -->|Entity extraction, Embeddings| C(2. ML Classifier)
    C -->|7-class categorization| D(3. Temporal Knowledge Graph)
    D -->|NetworkX linking| E(4. 14-Factor Risk Engine)
    E -->|Score 0-100, Trajectory| F(5. AI Explanation)
    F -->|Google Gemini 'Why Now?'| G(6. Frontend Dashboard)
    
    classDef engine fill:#003366,stroke:#ffffff,stroke-width:2px,color:#ffffff;
    class B,C,D,E,F,G engine;
```

---

## How to Run Locally (Step-by-Step)

### What You Need First
| Tool | Version | How to Check | How to Install |
| :--- | :--- | :--- | :--- |
| **Python** | 3.9 or higher | Open terminal, type `python --version` | python.org/downloads |
| **Node.js** | 18 or higher | Open terminal, type `node --version` | nodejs.org |
| **Git** | Any version | Open terminal, type `git --version` | git-scm.com |
| **pip** | Comes with Python | Open terminal, type `pip --version` | Included with Python |

*(Windows users: During Python installation, check the box that says "Add Python to PATH" - this is critical!)*

### Step 1 - Clone the Project
Open a terminal (Command Prompt, PowerShell, or Git Bash) and run:
```bash
git clone https://github.com/peeyush521/Sih-oil7.git
cd Sih-oil7
```

### Step 2 - Install Python Packages
```bash
pip install -r requirements.txt
```
*(If pip doesn't work, try `pip3 install -r requirements.txt` or `python -m pip install -r requirements.txt`)*

### Step 3 - Download the spaCy Language Model
```bash
python -m spacy download en_core_web_sm
```

### Step 4 - Set the Gemini API Key (Optional but Recommended)
The system works WITHOUT an API key using template-based fallback explanations, but for the chatbot and deep AI reasoning, set your API key:
* **Windows PowerShell**:
  ```powershell
  $env:GEMINI_API_KEY="your_api_key_here"
  ```
* **Windows Command Prompt**:
  ```cmd
  set GEMINI_API_KEY=your_api_key_here
  ```
* **Mac/Linux**:
  ```bash
  export GEMINI_API_KEY="your_api_key_here"
  ```

### Step 5 - Build the Frontend
```bash
cd frontend
npm install
npm run build
cd ..
```

### Step 6 - Start the Backend Server
```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```
Wait until you see `INFO: Uvicorn running on http://127.0.0.1:8000`. Keep this terminal window open!

### Step 7 - Open in Your Browser
Navigate to http://127.0.0.1:8000

---

## Docker Deployment (Alternative)
Build and start both backend and frontend:
```bash
docker-compose up --build
```
Or run just the backend:
```bash
docker build -t safeguard-ai .
docker run -p 8000:8000 --env-file .env safeguard-ai
```

---

## Project Structure
```text
Sih-oil7/
+-- main.py                   # FastAPI backend (all endpoints)
+-- nlp_engine.py             # spaCy NER + SentenceTransformers
+-- classification_engine.py  # TF-IDF + Logistic Regression
+-- risk_engine.py            # 14-factor risk scoring with time decay
+-- graph_engine.py           # NetworkX temporal knowledge graph
+-- llm_engine.py             # Google Gemini API with template fallback
+-- data_loader.py            # 190-report dataset loader
+-- alerts.py                 # Email precursor alerts (SMTP)
+-- pdf_generator.py          # PDF report export
+-- mongo_persistence.py      # MongoDB persistence (JSON fallback)
+-- requirements.txt          # Python dependencies
+-- Dockerfile                # Docker build config
+-- docker-compose.yml        # Full stack orchestration
+-- .env                      # Environment variables
+-- frontend/
¦   +-- src/
¦   ¦   +-- App.jsx           # React dashboard main logic
¦   ¦   +-- AIEnginesTab.jsx  # AI engine views
¦   ¦   +-- index.css         # Official UI styling
¦   +-- package.json          # Frontend dependencies
¦   +-- vite.config.js        # Vite configuration
+-- sif-auth/                 # Spring Boot auth service (Java)
    +-- src/main/java/        # JWT, RBAC, Audit
```

---

## API Endpoints

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/api/health` | GET | System health check (reports count, Gemini status) |
| `/api/process_next` | POST | Process next report from dataset |
| `/api/submit_report` | POST | Analyze a custom safety report |
| `/api/upload_report` | POST | Upload PDF/Excel/CSV/TXT file |
| `/api/state` | GET | All processed reports + current state |
| `/api/graph_data` | GET | Knowledge graph nodes + edges (Cytoscape format) |
| `/api/analytics` | GET | Location distribution, equipment frequency, hazard types |
| `/api/benchmark` | GET | ML metrics: accuracy, CV scores, per-class F1 |
| `/api/chat` | POST | Chatbot: ask questions about safety data |
| `/api/duplicates` | GET | Detect similar/duplicate reports |
| `/api/alerts` | GET | All alerts with severity, equipment, SIF pathway |
| `/api/alerts/{id}/acknowledge`| POST | Acknowledge an alert |
| `/api/translate` | POST | Translate Hindi/Hinglish to English (Gemini AI) |
| `/api/export/pdf` | GET | Export PDF safety report |

---

## Chatbot — What to Ask
The Gemini-powered chatbot answers questions about loaded safety data:
* "Which location is most hazardous?"
* "What are the danger zones?"
* "What should I do next?"
* "Which equipment is most dangerous?"
* "Is the risk increasing?"

*(Without Gemini: Rule-based answers using keyword matching and structured data queries. With Gemini: Open-ended natural language answers using full context from all loaded reports.)*

---

## Dataset
The system ships with 190 industrial safety reports covering Oil India's Duliajan facility:
* **Clean Reports (40)**: Professional incident reports with clear descriptions.
* **Messy Reports (40)**: Abbreviated field notes, shorthand, incomplete sentences.
* **Hindi-Mixed Reports (30)**: Hinglish code-switching ("P-104 ka seal toot gaya hai").
* **Escalation Chains (26)**: Sequential reports showing risk escalation over time.
* **Edge Cases (54)**: Short reports, multi-hazard, unusual equipment, rare events.

---

## For Judges
**"Is this real AI or just if-else rules?"**
Five distinct AI layers:
1. **spaCy NER** - Pre-trained transformer extracts entities from free text (230 domain terms).
2. **Sentence Transformers** - Converts reports to 384-dim vectors for semantic similarity.
3. **Scikit-Learn Classifier** - TF-IDF + Logistic Regression trained on 190 reports.
4. **14-Factor Risk Engine** - Composite scoring based on safety science research, time decay, and cross-equipment correlation.
5. **Google Gemini** - Generates natural language explanations, translations, and chatbot responses.

**"How does it handle unseen data?"**
* 80/20 stratified train/test split.
* 5-fold cross-validation: 98.9% +/- 1.3%.
* Handles Hindi-mixed, abbreviated, and messy field notes natively.

**"What's the business impact?"**
* Detects precursor patterns before serious incidents occur.
* Reduces false alerts (keyword-only: 60/100 false alerts -> our system: 2/100).
* Explainable risk scores with traceable reasoning.

---

## Troubleshooting

| Issue | Fix |
| :--- | :--- |
| `ModuleNotFoundError: spacy` | Run `pip install -r requirements.txt` |
| Can't find model `en_core_web_sm` | Run `python -m spacy download en_core_web_sm` |
| Frontend shows "Frontend not built yet" | Run `cd frontend && npm install && npm run build` |
| Chatbot says "Gemini API not configured" | Set `GEMINI_API_KEY` environment variable |
| Port 8000 already in use | Kill the process running on port 8000 (e.g., `netstat -ano`) |

---

## Deploy to Render (Free Hosting)
1. Push your code to GitHub.
2. Go to render.com -> Sign up (free) -> New Web Service.
3. Connect your GitHub repo. Render auto-detects `render.yaml`.
4. Add `GEMINI_API_KEY` to the Environment tab.
5. Click Deploy!

---

## License
Built for **Smart India Hackathon 2026 — Oil India Limited**.
Designed for safety. Engineered for impact.
