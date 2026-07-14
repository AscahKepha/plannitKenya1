# PlannitKenya Backend

A beginner-friendly Python API for your booking system.

---

## What your copilot had already done (before hitting the limit)

| Done | Not done |
|------|----------|
| Created `.venv` (Python virtual environment) | No finished backend inside `plannitbackend` |
| Installed FastAPI, SQLAlchemy, uvicorn, etc. | |
| Started partial code in `plannitKenya/backend/` | That code was split/incomplete (two different `main.py` and `app.py` files) |

**This folder (`plannitbackend`) now has the complete, cleaned-up backend.**

---

## How to run the server

Open PowerShell in this folder (`plannitbackend`):

```powershell
# 1. Activate the virtual environment (optional but helpful)
.\.venv\Scripts\Activate.ps1

# 2. Start the API server
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

The `--reload` flag auto-restarts when you edit code (great while learning).

### Useful URLs

| URL | What it does |
|-----|--------------|
| http://127.0.0.1:8000/health | Check if server is alive |
| http://127.0.0.1:8000/docs | Interactive API docs (Swagger UI) |
| http://127.0.0.1:8000/api/v1/events | List all events |
| http://127.0.0.1:8000/api/v1/events/ev-business-001 | Get one event |

### Quick test in PowerShell

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-RestMethod http://127.0.0.1:8000/api/v1/events
```

---

## What was installed (and why)

Packages are listed in `requirements.txt`. Your `.venv` already has them.

| Package | Role (plain English) |
|---------|----------------------|
| **fastapi** | Builds your REST API — handles URLs, JSON, validation |
| **uvicorn** | Runs the server (like `npm run dev` for Node) |
| **sqlalchemy** | Talks to the database using Python classes |
| **pydantic** | Validates request/response data shapes |
| **pydantic-settings** | Reads config from `.env` file |
| **python-dotenv** | Loads `.env` into environment variables |
| **qrcode** + **pillow** | For future QR ticket generation |

To reinstall everything on a new machine:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

---

## Folder structure (how files are arranged)

```
plannitbackend/
├── .venv/                  # Python packages (do NOT edit; auto-generated)
├── .env                    # Your local secrets/settings (copy from .env.example)
├── .env.example            # Template for .env
├── requirements.txt        # List of packages to install
├── plannit.db              # SQLite database file (created on first run)
├── README.md               # This file
│
└── app/                    # Your actual backend code lives here
    ├── main.py             # ENTRY POINT — starts the app, wires everything together
    │
    ├── core/               # App-wide infrastructure
    │   ├── config.py       # Settings (title, DB URL, API version)
    │   └── database.py     # Database connection + session factory
    │
    ├── models/             # DATABASE TABLES (how data is stored)
    │   ├── event.py
    │   ├── attendee.py
    │   └── booking.py
    │
    ├── schemas/            # API SHAPES (what JSON looks like in/out)
    │   ├── event.py
    │   └── booking.py
    │
    ├── services/           # BUSINESS LOGIC (the "brain")
    │   ├── event_service.py
    │   └── booking_service.py
    │
    └── api/                # HTTP ENDPOINTS (what the frontend calls)
        ├── deps.py         # Shared helpers (e.g. get DB session)
        └── routes/
            ├── health.py
            ├── events.py
            └── bookings.py
```

---

## How a request flows (the most important concept)

When someone visits `GET /api/v1/events`:

```
Browser/Frontend
      │
      ▼
api/routes/events.py     ← "list_events" function handles this URL
      │
      ▼
services/event_service.py ← Queries the database, applies business rules
      │
      ▼
models/event.py          ← Reads rows from the "events" table
      │
      ▼
schemas/event.py         ← Converts DB rows to JSON the frontend expects
      │
      ▼
JSON response back to client
```

### Why separate files?

| Layer | File type | Responsibility |
|-------|-----------|----------------|
| **Routes** (`api/routes/`) | API / Controller | Receive HTTP request, call service, return response |
| **Services** (`services/`) | Service | Business logic — create booking, validate event exists |
| **Models** (`models/`) | Model | Database table structure |
| **Schemas** (`schemas/`) | DTO / Validation | Shape of JSON — separate from DB because API ≠ database |
| **Core** (`core/`) | Config / Infra | Settings, DB connection — used everywhere |

**Rule of thumb:** Routes stay thin. Services do the work. Models describe storage. Schemas describe JSON.

---

## API endpoints currently available

### Events
- `GET /api/v1/events` — list events
- `GET /api/v1/events/{id}` — get one event
- `POST /api/v1/events` — create event

### Bookings
- `POST /api/v1/bookings/initiate` — start a booking (before payment)
- `POST /api/v1/bookings/mpesa-callback` — M-Pesa payment confirmation webhook

### Health
- `GET /health` — server status check

---

## Example: create a booking

```powershell
$body = @{
  attendee = @{
    name = "Jane Doe"
    email = "jane@example.com"
    phone = "254712345678"
  }
  event_id = "ev-business-001"
  ticket_count = 2
  amount_cents = 1100000
  payment_method = "mpesa"
  checkout_request_id = "test-checkout-123"
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Method POST -Uri "http://127.0.0.1:8000/api/v1/bookings/initiate" -Body $body -ContentType "application/json"
```

---

## Connecting your React frontend

Your frontend (`plannitKenya`) currently uses static data in `src/data/events.ts`.

To use this API instead, fetch from:

```ts
const response = await fetch('http://127.0.0.1:8000/api/v1/events');
const events = await response.json();
```

CORS is already enabled for `http://localhost:5173` (Vite dev server).

---

## Key Python concepts for beginners

### Virtual environment (`.venv`)
Isolated Python "workspace" for this project. Keeps packages separate from other projects.

### `__init__.py`
Makes a folder a Python **package** so you can `import app.models.event`.

### `Depends(get_session)`
FastAPI **dependency injection** — automatically gives each request its own database session.

### `requirements.txt`
Like `package.json` in Node — lists dependencies with versions.

### `plannit.db`
SQLite database file. All events, attendees, and bookings are stored here. You can inspect it with [DB Browser for SQLite](https://sqlitebrowser.org/).

---

## Next steps you can learn

1. Open http://127.0.0.1:8000/docs and try endpoints interactively
2. Add a new field to `Event` in `models/event.py` and `schemas/event.py`
3. Wire the React frontend to call `/api/v1/events` instead of static data
4. Add authentication (JWT tokens) when you're ready
