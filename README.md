# Digital Shadow Engine

![Digital Shadow Engine](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-00a393)
![React](https://img.shields.io/badge/React-18-61dafb)

The **Digital Shadow Engine** is an advanced AI system designed to clone your personality, memory, and coding habits into a "Digital Twin". It works by constantly listening to your data (reading documents, parsing GitHub commits, monitoring events) and storing those events in a long-term Vector Database. 

When a new task arrives, the Engine spins up a team of specialized, autonomous AI workers (a Planner, a Researcher, and a Coder). They collaborate, retrieve your past memories to see how *you* would solve the problem, and execute the task using your unique personality and style. It is essentially an autonomous, intelligent backup of yourself.

## Key Features
- **Semantic Memory & Vector DB**: Uses `Qdrant` and `SentenceTransformers` to convert events into high-dimensional semantic vectors for instant RAG (Retrieval-Augmented Generation) recall.
- **Autonomous Agent Swarm**: A Coordinator dynamically delegates complex workflows to specialized agents (Planner, Coder, Researcher).
- **Personality Modeling**: Simulates a live emotional state and tracks the Big Five personality traits, adjusting the AI's behavior based on incoming stimuli.
- **Monte Carlo Simulator**: Runs "What-If" scenarios through the digital twin with stochastic noise to predict the highest probability human reactions.
- **Omnichannel Ingestion**: A robust routing pipeline for parsing text documents and GitHub webhooks.
- **Visual Dashboard**: A sleek, dark-mode React frontend to monitor the engine's real-time state.

---

## Project Architecture
The project adheres strictly to SOLID principles, dependency injection, and asynchronous Python best practices:

```text
digital_shadow_engine/
├── src/digital_shadow/
│   ├── agents/          # Autonomous swarm agents (Planner, Coder, Researcher, Coordinator)
│   ├── api/             # FastAPI entry points and exception handling
│   ├── dashboard/       # Secured REST API endpoints for the React frontend
│   ├── embeddings/      # HuggingFace SentenceTransformer wrappers
│   ├── ingestion/       # Data parsers (Documents, Github Webhooks)
│   ├── llm/             # Provider integrations (OpenAI, Gemini)
│   ├── memory/          # Multi-tiered caching (Working -> Short Term -> Long Term Vector DB)
│   ├── personality/     # Behavior models and trait mapping
│   ├── simulation/      # Digital Twin and stochastic prediction engines
│   ├── storage/         # Database and Qdrant integration
│   └── timeline/        # Chronological index for episodic memories
├── frontend/            # Vite + React + Vanilla CSS visual dashboard
└── tests/               # Integration and Swarm flow tests
```

---

## Installation & Setup

### Prerequisites
- Python 3.10+
- Node.js (for the frontend)

### 1. Backend Setup
Create a virtual environment and install dependencies:

```bash
python -m venv env
# Windows:
.\env\Scripts\activate
# Mac/Linux:
source env/bin/activate

pip install -r requirements.txt
```

Configure your environment variables by creating a `.env` file in the root directory:
```env
OPENAI_API_KEY="your-openai-key"
GEMINI_API_KEY="your-gemini-key"
DSE_API_KEY="default-dev-key"
```

### 2. Frontend Setup
```bash
cd frontend
npm install
```

---

## Running the Engine

You will need two terminal windows to run both the backend server and the frontend dashboard.

**Terminal 1: FastAPI Backend**
```powershell
# Ensure you are in the project root with the virtual environment activated
$env:PYTHONPATH="src"
uvicorn digital_shadow.api.app:app --reload --host 0.0.0.0 --port 8000 --app-dir src
```
*API Docs available at: `http://localhost:8000/docs`*

**Terminal 2: React Dashboard**
```powershell
cd frontend
npm run dev
```
*Dashboard available at: `http://localhost:5173`*

---

## Security
The dashboard API routes are secured via API Key authentication. Ensure `X-API-Key` headers matching your `DSE_API_KEY` are passed when interacting with the API programmatically. All sensitive system state changes are logged immutably via the Audit Logger.
