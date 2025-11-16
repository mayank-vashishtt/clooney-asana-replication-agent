# Clooney – Web App Cloning Agent (Asana)

Agentic system to automate high‑fidelity replication of a web application. This project targets Asana’s main application pages (Home, Projects, Tasks) and provides an agent that collects artifacts, infers schemas, scaffolds frontend/backend code, and runs visual/style tests.

Short description
- Agent: orchestrates DOM/CSS capture, schema inference, code generation and visual testing.
- Frontend: Next.js + Tailwind scaffold that replicates UI for Home / Projects / Tasks.
- Backend: FastAPI app with OpenAPI spec (backend/api.yml) and schema.sql.
- Visual testing: Playwright tests with masking of dynamic content and explicit computed-style assertions.

Repository layout
- agent/ — Clooney agent and tasks (frontend_replication, backend_replication, visual_testing).
- backend/ — FastAPI app (app/), OpenAPI spec (api.yml), schema.sql and pytest tests.
- frontend/ — Next.js app, components, Playwright visual tests and snapshots.
- data/ — generated artifacts: screenshots, visual report, generated_frontend.txt.
- env.template — template for required environment variables.
- CLOONEY_NOTES.md — implementation log, rationale, and interview Q&A.

Requirements
- Python 3.10+ (venv recommended)
- Node.js 18+ and npm
- Playwright (installed via npm install)
- Optional: Docker for containerization (not included by default)

Important ports
- Backend: http://127.0.0.1:8000
- Frontend: http://127.0.0.1:3000

Security note (must read)
- Do NOT commit .env or any real API keys. Use env.template to share variable names only.
- Revoke any LLM/OpenAI keys used for development before sharing artifacts or pushing to public repos.

Quickstart — setup and run

1) Prepare environment
```bash
# Copy env template and fill values (do not commit .env)
cp env.template .env
# Fill OPENAI_API_KEY and any optional variables
```

2) Backend (FastAPI)
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# initialize sqlite schema (if the project provides initializer)
python -m app.db

# start server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

3) Frontend (Next.js + Tailwind)
```bash
cd frontend
npm install

# development server (default port 3000)
PORT=3000 npm run dev

# build for production
npm run build
```

4) Run the Clooney agent (optional / for generation)
```bash
cd agent
pip install -r requirements.txt

# Example run: generate scaffolds + visual testing
python -m agent.main --target asana --pages home,projects,tasks --mode both
```

Tests and verification

Backend unit tests
```bash
cd backend
# Ensure PYTHONPATH points to backend so tests import app package
PYTHONPATH="$(pwd)" pytest -q
```

Playwright visual tests (frontend)
```bash
cd frontend
# run visual and CSS assertions
npx playwright test

# to accept and regenerate goldens (only after manual review)
npx playwright test --update-snapshots
```

Notes about visual testing
- Tests live in `frontend/tests/visual/`.
- Dynamic regions (avatars, timestamps) are masked before taking screenshots to avoid flakiness — see the test files for mask selectors.
- Tests include explicit computed-style assertions (e.g., primary button color) to verify CSS parity.

Files to include for evaluation / submission
- backend/api.yml
- backend/schema.sql
- backend/ (source and tests)
- frontend/ (source, Playwright tests, snapshots)
- agent/ (agent code and tasks)
- data/targets/* (captured screenshots)
- data/generated_frontend.txt (scaffold log)
- README.md, CLOONEY_NOTES.md, env.template

Do NOT include in repository or public submission
- .env (real keys)
- playwright-storage.json (authenticated session storage)
- node_modules/ and frontend/.next/ (build caches)
- any local DB files (*.db) or large binary artifacts

Create a submission ZIP (example)
```bash
# from repo root
zip -r submission_clean.zip . \
  -x "node_modules/*" "frontend/node_modules/*" "frontend/.next/*" ".git/*" \
     "playwright-storage.json" ".env" "backend/*.db" "*.zip" "agent.log"
```

Recommended final steps before sharing
1. Revoke any exposed LLM/OpenAI keys in the provider dashboard.
2. Clear or remove sensitive local files:
```bash
rm -f playwright-storage.json
sed -i '' 's/^OPENAI_API_KEY=.*/OPENAI_API_KEY=""/' .env || true
unset OPENAI_API_KEY
```
3. Verify tests and builds:
- PYTHONPATH="$(pwd)/backend" pytest -q (or run from backend with PYTHONPATH)
- npm --prefix frontend run build
- cd frontend && npx playwright test

Known gaps and next steps
- Dockerization (Dockerfile / docker-compose) is not included — can be added on request.
- Backend test coverage covers main flows; exhaustive parameterized edge-case matrices can be added to meet stricter evaluation criteria.
- Optional: add an automated visual-similarity metric (percent exactness) and CI integration.

Contacts and submission note
- Include submission_clean.zip in the portal (do not add to the repo). For GitHub, push source only and attach the zip to a Release if required.
- If you want me to (a) add Dockerfiles, (b) extend backend tests, or (c) add CI workflows, say which and I’ll prepare the changes.
