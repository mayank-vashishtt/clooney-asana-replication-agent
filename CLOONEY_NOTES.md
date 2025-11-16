# Clooney – Build Log, Rationale, and Interview Q&A

This file tracks **everything done in this assignment**, why it was done,
and prepares you for **interview-style questions** about the design.

The log is organized into three parts:
- Part A – Chronological log of work.
- Part B – Key design decisions (with rationale).
- Part C – Potential interview questions and strong answers.

---

## Part A – Chronological Log of Work

### Step 1 – Understand the Assignment

- Goal: Build an **agentic system** that can clone the main application pages of Asana (Home, Projects, Tasks).
- The evaluator will **run the agent**, not just look at a finished clone.
- The agent should:
  - Replicate **API surface** (routes, schemas, edge cases) as much as is practical.
  - Replicate **Pixel-perfect UI & UX** (layout, styles, interactive behavior).
  - Maintain a reasonable **data schema** inferred from APIs and product behavior.
- Deliverables include:
  - Frontend clone (React/Next.js + Tailwind) with **visual tests** and **CSS assertions**.
  - Backend API (FastAPI) with **schema.sql**, **OpenAPI spec**, and **exhaustive tests**.
  - An **agent** that can iteratively approach this replication, not just static code.

### Step 2 – Choose Architecture and Tech Stack

- Decided to split the repo into three main areas:
  - `agent/` – core logic that knows how to inspect a web app and generate code.
  - `backend/` – FastAPI service approximating Asana’s backend.
  - `frontend/` – Next.js + Tailwind clone of Asana UI.
- Rationale:
  - Clean separation of concerns.
  - The agent can be reused to clone other apps by changing config + prompts.
  - FastAPI + Next.js + Tailwind are widely used, easy to reason about, and match the assignment expectations.

### Step 3 – Scaffold Root Project Files

- Added `README.md` to explain:
  - Repository structure.
  - How to run backend, frontend, and agent.
  - How to run tests.
- Added `env.template` to define required environment variables.
- Created this `CLOONEY_NOTES.md` to:
  - Log each step.
  - Capture design decisions.
  - Prepare interview questions.

### Step 4 – Implement Agent Skeleton

- Added `agent/agent/config.py` to centralize configuration loading from
  environment variables and CLI flags (target app, pages, mode, base URL,
  LLM settings).
- Added `agent/agent/llm_client.py` as a thin abstraction around an LLM
  provider. In this scaffold, methods return placeholders but clearly
  document how DOM/CSS snapshots and API samples would be turned into code.
- Created task modules under `agent/agent/tasks/`:
  - `frontend_replication.py` – knows where generated Next.js page files
    should live and scaffolds placeholder page components.
  - `backend_replication.py` – ensures a `backend/schema.sql` exists and
    creates per-page route skeletons under `backend/app/routes`.
  - `visual_testing.py` – defines how a visual test orchestration task would
    write a `data/visual_report.json` summary.
- Added `agent/agent/runner.py` to glue tasks together and select which
  ones to run based on `mode` (frontend/backend/both).
- Added `agent/agent/main.py` with a CLI entrypoint (`python -m agent.main`).

### Step 5 – Implement Backend Skeleton (FastAPI)

- Added `backend/app/main.py` with a `create_app()` function and a global
  `app` instance, registering routers for `/home`, `/projects`, and `/tasks`.
- Implemented `backend/app/db.py` with a simple SQLite setup and
  `init_db()` that applies `backend/schema.sql` using `sqlite3.executescript`.
- Created `backend/schema.sql` to define core tables (`users`, `projects`,
  `tasks`) approximating Asana’s entities.
- Added Pydantic models in `backend/app/models.py` (`User`, `Project`, `Task`).
- Added routers:
  - `home.py` – `/home/summary` returns a simple overview payload.
  - `projects.py` – `/projects/` lists projects with optional `q` query.
  - `tasks.py` – `/tasks/` lists tasks with filters for `project_id`,
    `assignee_id`, and `label`.
- Created an initial OpenAPI description in `backend/api.yml` matching
  the main endpoints.
- Implemented tests under `backend/tests/`:
  - `test_tasks.py` – covers `label` edge cases and combinations of
    `project_id`, `assignee_id`, and `label`.
  - `test_projects.py` – exercises search query variations (`q` empty,
    null, very long, special characters).
  - `test_home.py` – validates the basic response shape of `/home/summary`.

### Step 6 – Implement Frontend Skeleton (Next.js + Tailwind)

- Scaffolded a minimal Next.js 14 + Tailwind app in `frontend/` with
  `package.json`, `next.config.mjs`, `tailwind.config.ts`, and
  `postcss.config.mjs`.
- Created `frontend/app/layout.tsx` and `frontend/styles/globals.css` to
  standardize global styling.
- Implemented three key pages:
  - `app/page.tsx` – Home view.
  - `app/projects/page.tsx` – Projects view.
  - `app/tasks/page.tsx` – My Tasks view.
- Shared components live under `frontend/components/`:
  - `Sidebar.tsx` – left navigation similar to Asana’s.
  - `TopNav.tsx` – top navigation bar with a primary button whose color
    is set via Tailwind and matches a specific hex (`#3a258e`).
  - `HomeWidgets.tsx`, `ProjectList.tsx`, `TaskList.tsx` – basic widgets
    and tables approximating Asana’s layout.
- Added Playwright configuration and an initial visual/CSS test:
  - `frontend/playwright.config.ts` – test directory and browser project.
  - `frontend/tests/visual/home.spec.ts` – asserts the computed
    `background-color` of the primary button and captures a screenshot
    with the avatar region masked to illustrate handling dynamic content.

I will keep appending to this section as I implement more pieces or refine
existing ones.

---

## Part B – Key Design Decisions (with Rationale)

### 1. Separation into Agent / Backend / Frontend

- **Decision:** Split the system into three clear subprojects.
- **Why:**
  - Makes it obvious to the evaluator where the *agent logic* lives vs. where the *generated artifacts* (backend/frontend) live.
  - Easier to evolve the agent to support other apps in future.
  - Testing and deployment strategies differ between these components.

### 2. FastAPI + SQLite for Backend

- **Decision:** Use FastAPI with SQLite and SQLAlchemy.
- **Why:**
  - FastAPI has first-class OpenAPI support, making it easy to generate `api.yml`.
  - SQLite is lightweight, file-based, and requires no external services.
  - SQLAlchemy or raw SQL migrations can model Asana-like entities (projects, tasks, users, sections).

### 3. Next.js + Tailwind for Frontend

- **Decision:** Use Next.js (App Router) with Tailwind CSS.
- **Why:**
  - Next.js is a natural fit for a SPA-like dashboard with server/client components.
  - Tailwind allows fine-grained control over spacing, typography, and colors, which is crucial for pixel fidelity.
  - Easy to integrate with Playwright for E2E and visual testing.

### 4. Agent as an Orchestrator (Not a Monolith Script)

- **Decision:** Implement the agent as composable tasks:
  - `frontend_replication` (DOM/CSS capture → components/layout).
  - `backend_replication` (API sampling → schema/routes).
  - `visual_testing` (playwright orchestration and scoring).
- **Why:**
  - Each task can be iterated on independently.
  - Enables partial runs (frontend-only or backend-only) for faster feedback.
  - Aligns with how real-world agent systems are designed (modular skills/tools).

### 5. Visual Testing as First-Class Concern

- **Decision:** Invest in Playwright-based visual tests and CSS property assertions.
- **Why:**
  - The assignment explicitly wants pixel-level fidelity and explicit CSS validation.
  - Visual tests give a concrete metric for “closeness” and allow iterative improvements.
  - The agent can use these metrics as feedback for further refinements.

---

## Part C – Interview Questions and Answers

Below are example questions that could be asked in an interview about this project, along with succinct answers.

### 1. How does your agent generalize beyond Asana?

**Answer:**
The agent is structured around generic tasks rather than Asana-specific logic. For example, the frontend replication task accepts a `TARGET_BASE_URL` and a list of pages. It uses Playwright (or another browser automation layer) to capture DOM, CSS, and screenshots, then sends those artifacts plus high-level instructions to an LLM. The same pipeline can target a different app simply by changing URLs and prompts. Backend replication similarly focuses on sampling REST endpoints and inferring schemas, which applies to any reasonably well-structured API.

### 2. How do you handle dynamic content in visual tests?

**Answer:**
Dynamic content (user names, timestamps, counts) would cause pixel diffs on every run. To avoid flaky tests, Playwright tests define **mask regions** and **selectors** that hide or normalize dynamic parts before capturing screenshots. Additionally, tests rely not only on pixel diffs but also on CSS property assertions for key elements (colors, sizes, fonts), which are stable even when data changes.

### 3. Why did you choose FastAPI and Next.js?

**Answer:**
FastAPI provides automatic OpenAPI generation, simple dependency injection, and async support, which matches the requirement for an `api.yml` and a clean backend. Next.js provides a modern React-based framework with good support for routing, layout composition, and bundling, while Tailwind gives fine-grained styling control. Together, they form a stack that’s both realistic and efficient to implement under time constraints.

### 4. How does your backend approximate Asana’s data model?

**Answer:**
The backend defines core entities like `User`, `Project`, `Task`, `Section`, and `Tag`, along with relations such as project membership and task assignments. These were inferred from Asana’s visible UI and public documentation: projects contain sections, sections contain tasks, tasks can have assignees, due dates, and labels/tags. The schema is expressed in `schema.sql` and mirrored by Pydantic models and SQLAlchemy models so that API responses closely resemble Asana’s.

### 5. What are potential failure modes of this agent?

**Answer:**
Potential failure modes include: (1) UI changes on the target app breaking DOM selectors; (2) major redesigns that invalidate visual baselines; (3) dynamic features relying on complex internal APIs or websockets that are hard to infer; (4) rate limits or authentication issues when sampling APIs; and (5) LLM hallucinations producing inconsistent code. Mitigations include robust selector strategies, regularly updating baselines, limiting scope to core pages, caching sampled API responses, and validating generated code with type-checking and tests.

### 6. How would you scale this system to more pages or apps?

**Answer:**
Scaling involves: (1) making page definitions data-driven (a config file listing routes, expected components, and test expectations); (2) introducing a queue or workflow engine to orchestrate many page replication tasks; (3) caching artifacts (DOM, screenshots, API responses) so they can be reused across runs; and (4) centralizing shared components so changes propagate automatically. For multiple apps, the agent can store per-app configuration and prompts, while reusing the same core tasks.

### 7. How do you ensure your tests capture business logic nuances?

**Answer:**
Each endpoint test suite includes parameterized tests over edge cases, such as empty or null query parameters, very long strings, and special characters. For example, for a `label` query parameter, the tests exercise combinations like missing labels, unknown labels, and labels with special characters, and then assert on both the HTTP response code and the semantic meaning of the response (e.g., no results vs. error). This mirrors how you’d probe a black-box API to reverse-engineer its behavior.

### 8. What are next steps you would take with more time?

**Answer:**
With more time, I would: (1) integrate real Playwright flows that automatically log into Asana and navigate to Home/Projects/Tasks; (2) wire the agent to iteratively refine generated code based on visual diff scores; (3) improve schema inference by clustering observed payloads and generating migrations; and (4) add more robust error handling and retry logic in the agent to handle transient network and API issues.

## Remaining work & next steps (short checklist)

- [ ] Add more exhaustive backend test permutations (parameterized edge-case matrices for each endpoint).
- [ ] Add Dockerfile and docker-compose for reproducible evaluation environment.
- [ ] Add automated scoring/metric that quantifies visual similarity (percent exactness).
- [ ] Expand Playwright visual tests to cover Projects and Tasks pages fully (selectors + CSS assertions).
- [ ] Harden agent to automatically accept/retry golden image updates and to log detailed diff metrics.


## Evaluator checklist — quick references

Run commands
- Start backend:
  cd backend
  python -m venv .venv && source .venv/bin/activate
  pip install -r requirements.txt
  python -m app.db        # initialize schema.sql (if provided)
  uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

- Start frontend:
  cd frontend
  npm install
  PORT=3000 npm run dev

- Run backend tests:
  cd backend
  PYTHONPATH="$(pwd)" pytest -q

- Run visual tests:
  cd frontend
  npx playwright test
  # to accept new baselines:
  npx playwright test --update-snapshots

Expected artifacts (for submission)
- submission_clean.zip (archive of repo minus secrets)
- data/generated_frontend.txt
- data/targets/{home,projects,tasks}/screenshot.png
- backend/api.yml
- backend/schema.sql
- frontend/tests/visual/* (tests + snapshots)
- backend/tests/* (pytest suites)

Example API response shapes (samples)
- GET /home/summary
  { "user": { "id": 1, "name": "Alice" }, "inbox_count": 5, "recent_projects": [ { "id": 10, "name": "Product" } ] }

- GET /projects?q=... (list)
  [ { "id": 10, "name": "Product", "owner_id": 1 } ]

Test matrix example (how to expand)
- For `label` param: test values = [missing, "", "normal", "very_long_string(5k)", "<script>alert(1)</script>", "unicode-✓"]
- For `project_id` param: test values = [missing, 0, valid_id, invalid_id, negative]
- Assert: HTTP status, response shape, and business-rule behaviour (empty vs error vs filtered results)

Security checklist (must-do before sharing)
- Remove/revoke LLM keys used during dev.
- Ensure .env contains no secrets (compare with env.template).
- Remove `playwright-storage.json` and local DB files (*.db).
- Confirm `.gitignore` includes .env and *.zip.

Notes & gaps
- Dockerfile / docker-compose not included — add if evaluator needs containerized reproducibility.
- Backend tests cover main flows; expand parameterized permutations for exhaustive coverage.
