# 🎟️ PlannitKenya — Event Booking System

> **A full-stack event booking platform built for the Kenyan market.** Discover, book, and manage events across Nairobi and beyond — with multi-tier ticketing, QR digital passes, M-Pesa payments, gate scanning, and an organizer command center.

---

## 📁 Project Structure

```
BookingSystemProject/
├── plannitKenya/          ← React + TypeScript frontend (Vite)
│   ├── src/
│   │   ├── api/           ← API client (fetchEvent, initiateBooking)
│   │   ├── components/    ← All React UI components
│   │   ├── data/          ← Static event seed data
│   │   ├── hooks/         ← Custom React hooks
│   │   ├── App.tsx        ← Root component + routing
│   │   └── main.tsx       ← ReactDOM entry point
│   ├── package.json
│   ├── vite.config.ts
│   └── tailwind.config.ts
│
└── plannitbackend/        ← FastAPI + SQLAlchemy backend (Python)
    ├── app/
    │   ├── api/
    │   │   └── routes/    ← bookings.py, events.py, health.py
    │   ├── core/          ← config.py, database.py
    │   ├── data/          ← Seed data
    │   ├── models/        ← SQLAlchemy ORM models
    │   ├── schemas/       ← Pydantic request/response schemas
    │   ├── services/      ← event_service.py (seeding, business logic)
    │   └── main.py        ← FastAPI app entry point
    ├── requirements.txt
    ├── .env               ← Environment variables (not committed)
    └── .env.example       ← Environment variable template
```

---

## 🛠️ Technology Stack

### Frontend (`plannitKenya/`)
| Layer | Technology |
|---|---|
| Framework | React 19 + TypeScript |
| Build Tool | Vite 5 |
| Routing | React Router DOM v7 |
| Styling | Tailwind CSS v3 |
| Icons | Lucide React |
| Package Manager | pnpm |

### Backend (`plannitbackend/`)
| Layer | Technology |
|---|---|
| Framework | FastAPI |
| ASGI Server | Uvicorn |
| ORM | SQLAlchemy 2.x |
| Database | SQLite (dev) |
| Validation | Pydantic v2 |
| QR Codes | `qrcode` + Pillow |
| Settings | pydantic-settings + python-dotenv |

---

## 🚀 Getting Started

### Prerequisites
- **Python** 3.11+ (with `pip`)
- **Node.js** 18+ and **pnpm** (`npm install -g pnpm`)
- **Git**

---

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd BookingSystemProject
```

---

### 2. Start the Backend

```powershell
# Navigate to the backend folder
cd plannitbackend

# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment variables
copy .env.example .env

# Start the development server
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

The backend will be available at: **http://127.0.0.1:8000**
- Swagger docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

---

### 3. Start the Frontend

Open a **new terminal** (keep the backend running):

```powershell
# Navigate to the frontend folder
cd plannitKenya

# Install dependencies
pnpm install

# Start the dev server
pnpm dev
```

The frontend will be available at: **http://localhost:5173**

---

## 🌐 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `GET` | `/events` | List all events |
| `GET` | `/events/{id}` | Get a single event |
| `POST` | `/bookings` | Create a booking |
| `GET` | `/bookings/{id}` | Get booking details |

---

## 🎨 Key Features

### For Attendees
- 🔍 **Event Discovery** — Browse by category (Business, Sports, Culture, etc.)
- 🎟️ **Multi-Tier Ticketing** — Choose Regular, VIP, or VVIP seats
- 💳 **Payment Options** — M-Pesa, Card, Airtel Money, Bank Transfer
- 📱 **Digital QR Tickets** — Download or share your pass as PDF
- 👤 **Member Dashboard** — Track active tickets, purchase history, saved events

### For Organizers
- 📋 **Event Creation Wizard** — Step-by-step event setup with live preview
- 📊 **Organizer Dashboard** — Sales analytics, payout tracking, revenue reports
- 💰 **Escrow Payout System** — 50% advance + 50% post-event release policy

### For Staff
- 📷 **Gate Check-In Scanner** — Real-time QR code scanning terminal
- 🔐 **Duty Assignments** — Gate-specific shift management

### For Admins
- 🖥️ **Admin Control Center** — Platform-wide event and user management
- 💼 **Escrow Reserve Manager** — Payout hold ledger and fund release controls
- 🚨 **Dispute Governance** — Alert management and booking audit trails

---

## 🔧 Environment Variables

Copy `.env.example` to `.env` in `plannitbackend/`:

```env
APP_TITLE=PlannitKenya Backend
DATABASE_URL=sqlite:///./plannit.db
```

For production, replace `DATABASE_URL` with a PostgreSQL connection string.

---

## 🏗️ Architecture Notes

### Data Flow
```
Browser (React)
    ↕ REST API calls (fetch)
FastAPI Backend (port 8000)
    ↕ SQLAlchemy ORM
SQLite Database (plannit.db)
```

### Offline Fallback
The frontend includes **static fallback data** (`src/data/events.ts`) so the UI works even when the backend is offline — useful for demos and development.

### CORS
The backend allows requests from:
- `http://127.0.0.1:5173`
- `http://localhost:5173`

---

## 🐛 Troubleshooting

### Backend won't start — `WinError 10013` (port already in use)

```powershell
# Find what's using port 8000
netstat -ano | findstr ":8000"

# Kill the process (replace PID with the number from above)
Stop-Process -Id <PID> -Force

# Then restart uvicorn
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### Frontend TypeScript errors on build

```powershell
cd plannitKenya
npx tsc --noEmit   # Check for type errors
pnpm dev           # Start dev server (hot reload ignores type errors)
```

### pnpm not found

```powershell
npm install -g pnpm
```

### Python venv activation blocked (PowerShell)

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📜 Scripts Reference

### Backend

```powershell
# Activate virtual environment (Windows)
.\.venv\Scripts\Activate.ps1

# Run with auto-reload (development)
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# Run without auto-reload (production)
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Frontend

```powershell
pnpm dev        # Start dev server (http://localhost:5173)
pnpm build      # Build for production
pnpm preview    # Preview production build
```

---

## 🧩 Component Map

| Component | Route | Description |
|---|---|---|
| `LandingPage` | `/` | Home page with hero, features, event categories |
| `AuthPages` | `/` (modal) | Login and Signup flows |
| `ExplorerPage` | `/explore` | Browse all events |
| `EventCategoryPage` | `/explore/:category` | Category-filtered events |
| `EventDetailsPage` | `/event/:eventId` | Full event details + booking flow |
| `CreateEventWizard` | `/create-event` | Multi-step event creation |
| `MemberDashboard` | `/dashboard` | Member workspace (Attendee / Organizer / Staff views) |
| `ProfilePage` | `/profile` | User profile settings |
| `AdminDashboard` | `/admin/dashboard` | Admin control center |
| `GateCheckInScanner` | `/scan` | QR gate scanning terminal |
| `RoleBasedDashboard` | (internal) | Role switcher demo component |

---

## 📄 License

This project is private. All rights reserved 2026 PlannitKenya.
