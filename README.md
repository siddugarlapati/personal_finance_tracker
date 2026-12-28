# Personal Finance Dashboard

A **local, synthetic-data prototype** using React, Vite and FastAPI. The active React entry point now implements transaction entry, category totals, category filtering and a summary. The backend is intentionally in-memory with decimal arithmetic and input validation; it does **not** have SQLite persistence, authentication, bank integrations or user isolation. Do not enter actual financial or personal information and do not expose it to a public network.

## Run locally (Python 3.11 and Node 22)

In one terminal:

```sh
cd backend
python -m venv .venv
source .venv/bin/activate
# Windows: .venv\Scripts\activate
python -m pip install -r requirements-demo.txt
python main.py
```

In a second:

```sh
cd frontend
npm ci
npm run dev -- --host localhost --port 5173 --strictPort
```

Open http://localhost:5173. API: http://localhost:8000/docs. Example transaction: date 2026-01-01, amount 10.50, category Synthetic, description Example, type Expense. Entries disappear when the backend restarts. This prototype displays USD, with no currency conversion.

The root convenience scripts and older TypeScript dashboard prototype are historical; use the documented commands and active JSX entry point above.

## Checks

```sh
cd backend
python -m unittest -v test_main
cd ../frontend
npm ci
npm run build
npm run lint
```

The API tests exercise FastAPI's HTTP entry point using isolated synthetic data. A frontend build and lint check do not establish browser integration or production readiness. Authentication, storage, tenancy and production security require a separate design/review.
