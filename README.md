# Humsafar

Humsafar is an AI-powered civic procedure navigator for Indian government services. You enter what you need in plain language (for example, *"Domicile certificate in Maharashtra"*), and Humsafar turns scattered official portal pages into a verified, step-by-step roadmap with a document checklist, source links, and a step-specific Q&A assistant.

Project Deployed Link : humsafarr-plum.vercel.app/

---

## The Problem & How Humsafar Solves It

Applying for government certificates and civic services usually means dealing with fragmented state portals, conflicting blog posts, unclear document requirements, and discovering missing prerequisites halfway through an application.

Humsafar addresses this directly:

- **Official sources only:** Search results are strictly filtered to `.gov.in` and `.nic.in` domains. Blogs, forums, and third-party SEO sites are discarded before any LLM sees them.
- **Zero-guesswork extraction:** The LLM only extracts facts present in the retrieved government pages and must attach a `source_id` to every step and document. If a fee or detail isn't in the source text, it stays unconfirmed rather than guessed.
- **Validated dependency graph:** Extracted steps go through structural validation—including Depth-First Search (DFS) cycle detection—so prerequisite chains (`depends_on`) are always valid before reaching the UI.
- **Step-scoped doubt assistant:** Instead of a generic chatbot, the Q&A assistant only receives the active step's context and its linked official sources. If the answer isn't backed by those sources, it explicitly tells you so.
- **Built for real-world prep:** Users can switch between **English**, **Hindi**, and **Marathi**, track required documents before visiting an office, and export their checklist plus official portal link directly to **WhatsApp**.
- **Resilient fallback pipeline:** Fresh SQLite cache → live discovery (Tavily + official filter + Groq/Gemini + validator) → stale SQLite cache → verified demo procedures → clear error message. Users never hit silent failures or blank screens.

---

## Key Features

- **Natural-Language Query Normalization:** Maps plain-text requests to normalized `(service, jurisdiction)` pairs and prompts for clarification if essential details (like state or city) are missing.
- **Document Packing Checklist:** Tracks mandatory and optional documents before you begin, showing which step requires each document and the official portal backing it.
- **Interactive Journey Map:** Displays sequential steps with dependency locking so prerequisite steps are completed first, along with department, office, mode (online/office), fees, and application links.
- **Source Provenance Drawer:** Inspect every `.gov.in` / `.nic.in` source backing a procedure, step, or document in one click.
- **One-Click WhatsApp Checklist Sharing:** Generates a pre-formatted WhatsApp message (`wa.me`) containing the procedure name, document checklist, and official application link so you can save it or share it with family.
- **Context-Grounded Step Q&A:** Ask questions about the current stop and get answers strictly tied to verified source IDs.
- **30-Day SQLite Caching:** Validated procedures are cached locally in SQLite with a configurable freshness window (`FRESHNESS_DAYS=30`) for fast repeat lookups.
- **Editorial UI & Theme Support:** Built with a field-guide / travel-ticket interface, printable completion pass, and light/dark mode toggle.

---

## How to Navigate the Website

1. **Search:** Enter a procedure and location (e.g., *"Income certificate in Maharashtra"*), pick a popular route, or select a category chip. If the jurisdiction is missing, Humsafar prompts you to specify it.
2. **Journey Brief:** Review the ticket-style summary—jurisdiction, issuing authority, total steps, official fees, and an expandable *"How Humsafar found this"* pipeline trace—then click **Start journey**.
3. **Document Checklist:** Check off each required document as you gather it, or click the info icon on any item to see which step requires it and its official source. You can also click **Send checklist to WhatsApp** to send the full document list and official portal link to WhatsApp. Once mandatory documents are checked, proceed to the map.
4. **Journey Map:** Follow the visual route stop by stop. Click the active stop to view instructions, fees, and department details, open **Inspect Provenance** to verify government URLs, or click **Ask about this step** to open the Doubt Assistant. Locked steps unlock automatically as prior steps are completed.
5. **Completion Pass:** After clearing the final stop, review the procedural audit log, open the official application portal directly, or print/save your itinerary.

---

## Tech Stack & APIs

| Layer | Technologies & Services |
|---|---|
| **Frontend** | React 18, TypeScript, Vite, Tailwind CSS, Lucide React |
| **Backend** | Python, FastAPI, Uvicorn, Pydantic, HTTPX |
| **Database** | SQLite (`humsafar.db` via Python `sqlite3`) |
| **Web Search** | **Tavily Search API** (live discovery of government procedure pages) |
| **Primary LLM** | **Groq API** (`openai/gpt-oss-120b` in JSON mode, with automatic retry) |
| **Fallback LLM** | **Google Gemini Flash API** (`gemini-3.8-flash` via `google-genai` / `google-generativeai`) |

---

## Architecture Overview

```text
User Query (React UI)
  │
  ▼  POST /api/roadmap
FastAPI (api/main.py)
  │
  ▼
Orchestrator (orchestrator/orchestrator.py)
  ├── 1. Normalizer       ──► Extracts (service, jurisdiction) or asks clarification
  ├── 2. SQLite Cache     ──► Returns fresh verified procedure (< 30 days) if present
  ├── 3. Search Service   ──► Queries Tavily API for official pages
  ├── 4. Source Filter    ──► Keeps only .gov.in / .nic.in domains
  ├── 5. LLM Extractor    ──► Groq (primary) -> Gemini Flash (fallback) -> JSON
  ├── 6. Validator        ──► Checks IDs, references, and DFS dependency cycles
  └── 7. SQLite Save      ──► Caches verified procedure (falls back to stale/demo on failure)
```

### API Endpoints

- `POST /api/roadmap` — Normalizes the query, runs the cache/live pipeline, and returns a `RoadmapResponse` (`procedure` or `clarification`).
- `POST /api/doubt` — Answers a question about a specific `step_id` using only that step's linked official sources.
- `GET /api/health` — Reports database connectivity and active LLM provider availability.

---

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js 18+ and npm
- API keys for **Tavily**, **Groq**, and **Google Gemini**

### 1. Backend Setup

```bash
cd humsafar-backend
pip install -r requirements.txt
```

Create a `.env` file from `.env.example`:

```bash
# Windows
copy .env.example .env

# Mac / Linux
cp .env.example .env
```

Add your API keys to `humsafar-backend/.env`:

```env
TAVILY_API_KEY=your_tavily_key
GROQ_API_KEY=your_groq_key
GROQ_MODEL=openai/gpt-oss-120b
GEMINI_API_KEY=your_gemini_key
GEMINI_MODEL=gemini-3.8-flash
FRESHNESS_DAYS=30
```

Start the FastAPI server:

```bash
uvicorn api.main:app --reload
```

The backend runs at `http://127.0.0.1:8000` (interactive API docs at `http://127.0.0.1:8000/docs`).

### 2. Frontend Setup

```bash
cd humsafar-frontend
npm install
npm run dev
```

Vite serves the frontend locally and proxies `/api/*` requests to `http://127.0.0.1:8000` (configured in `humsafar-frontend/vite.config.ts`). For production builds targeting a separate backend URL, set `VITE_API_BASE_URL` before running `npm run build`.

---

## Project Structure

- `humsafar-backend/` — FastAPI app, query normalizer, Tavily search service, `.gov.in`/`.nic.in` source filter, Groq/Gemini Flash LLM extraction & doubt assistant, DFS dependency validator, SQLite caching layer, and pipeline orchestrator.
- `humsafar-frontend/` — React + TypeScript + Vite application (`screens/` for the 5-stage user flow, `components/` for the ticket UI and provenance drawer, `lib/` for the API client and response adapter).

---

## Team & Contributions

| Member | Responsibilities |
|---|---|
| **[Rucha Sinkar](https://github.com/RuchaSinkar)** | Backend–frontend integration, API synchronization and testing, DFS cycle detection in the validator, fallback handling, language translations, and WhatsApp link sharing |
| **[Yash Takhtani](https://github.com/yashtakhtani)** | Tavily search integration, official `.gov.in` / `.nic.in` source filtering, safety validators, frontend UI/UX design, and deployment |
| **[Piyush Singh](https://github.com/piyushsingh310)** | Groq API integration, Gemini Flash fallback pipeline, structured JSON procedure extraction, query normalization, and context-based Doubt Assistant chatbot |
| **[Aditya Shelke](https://github.com/AdityaShelke1103)** | SQLite database architecture, caching and freshness logic, procedure seeding, and deployment |
