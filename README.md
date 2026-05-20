# Socratic AI Tutor

An intelligent Python coding feedback tool that guides students toward solutions through Socratic questioning rather than giving direct answers. Submissions are processed through a three-tier pipeline — syntax checking, a semantic cache, and generative AI — to deliver fast, cost-efficient, and educationally sound feedback.

---

## Project Structure

```
3YP-Dev/
├── backend/
│   ├── app.py              # Flask API server (main entry point)
│   └── syntax_check.py     # Tier 1: AST-based syntax validation
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── EditorView.vue  # Main code submission interface
│   │   ├── History.vue     # Analytics dashboard
│   │   ├── LandingPage.vue
│   │   ├── NewAccount.vue
│   │   └── router/
│   │       └── index.js    # Vue Router configuration
│   ├── package.json
│   └── vite.config.js      # Dev proxy: /api → Flask on port 5000
├── .env                    # Secret keys (not committed — see below)
└── venv/                   # Python virtual environment
```

---

## Prerequisites

Before running this project, make sure you have:

- **Python 3.10+** — [python.org](https://www.python.org/downloads/)
- **Node.js 18+ and npm** — [nodejs.org](https://nodejs.org/)
- **A Google Gemini API key** — obtainable from [Google AI Studio](https://aistudio.google.com/)
- **A MongoDB Atlas cluster URI** — the cluster must contain a database called `ai_tutor_db` with a `submissions` collection that has a vector search index configured on the `embedding` field (768 dimensions)

---

## Environment Variables

Create a file called `.env` in the **project root** (`3YP-Dev/.env`) with the following contents:

```
GEMINI_API_KEY=your_gemini_api_key_here
MONGO_URI=your_mongodb_atlas_connection_string_here
```

This file is not committed to the repository and must be created manually on each new device.

---

## Installation & Running

Open **two terminals**, both starting from the project root (`3YP-Dev/`).

### Terminal 1 — Backend

```bash
# Create and activate a Python virtual environment
python -m venv venv

# Windows
.\venv\Scripts\activate

# macOS / Linux
# source venv/bin/activate

# Install dependencies
#Using the requirements.txt file (recommended):
pip install -r requirements.txt

# Start the Flask server
cd backend
python app.py
```

The backend will be available at `http://127.0.0.1:5000`.

### Terminal 2 — Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:5173` — open this in your browser.

---

## How It Works

Code submissions are processed through three tiers:

| Tier | Name | Description |
|------|------|-------------|
| 1 | Syntax Check | Instant error detection using Python AST parsing |
| 2 | Semantic Cache | Looks up similar past submissions via Gemini embeddings + MongoDB Atlas Vector Search (similarity threshold: 0.88) |
| 3 | AI Generation | Calls Gemini 2.5 Flash with a Socratic system prompt to generate a fresh hint; result is saved to the cache for future reuse |

Tier 3 (personalised AI hints) is limited to **3 requests per user per day** to manage API costs. Users can also force a fresh Tier 3 response when a cached answer is shown.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/submit` | Submit code for feedback. Body: `{ code, user_id, force_fresh }` |
| GET | `/api/dashboard/<user_id>` | Retrieve submission history and topic breakdown |
