# PersonaSync — AI-Driven Personality-Based Team Matcher (Starter)

This is a full-stack starter for **PersonaSync** with:
- **Frontend**: Next.js 14 (App Router) + TypeScript + Tailwind CSS + Recharts
- **Backend**: FastAPI + SQLAlchemy + PostgreSQL (with placeholder matching service)
- **Dev**: Docker Compose (Postgres), local run instructions

> NOTE: This is a starter you can expand. It includes API stubs and UI placeholders so you can iterate quickly.

## Prerequisites
- Node.js 18+ and npm
- Python 3.10+
- PostgreSQL (local) _or_ Docker
- (Optional) Docker & Docker Compose

---

## Setup (Frontend)
```bash
cd personasync-frontend
npm install
npm run dev
# App runs at http://localhost:3000
```

## Setup (Backend)
1) Create `.env` from example and update values if needed.
```bash
cd personasync-backend
cp .env.example .env
python -m venv venv
source venv/bin/activate  # (Windows: venv\Scripts\activate)
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
# API at http://localhost:8000
```

2) Create DB tables (simple auto-create on first import). For production, add Alembic migrations.

## Docker (Postgres only, optional)
```bash
docker compose up -d db
# Exposes Postgres at localhost:5432
```

## Folder Structure
```
personasync/
├─ personasync-frontend/      # Next.js app
└─ personasync-backend/       # FastAPI app
```

## Next steps
- Flesh out personality quiz questions in `PersonalityQuiz.tsx`
- Implement actual matching logic in `app/services/ai_matcher.py`
- Secure auth, add JWT, and role-based access (organizer vs participant)
- Add charts and real API wiring in dashboard pages
```
