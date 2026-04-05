# Interview Screening AI Platform – Project Scaffolding

> **Version:** 1.0 | **Date:** March 2026 | **Stack:** FastAPI · React 18 · Gemini AI · PostgreSQL

---

## 1. Repository Structure

```
interview-screening/
├── docker-compose.yml
├── .env.example
├── README.md
│
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py                      # FastAPI app entry-point
│   ├── config.py                    # Pydantic Settings (env loader)
│   ├── database.py                  # SQLAlchemy engine + session factory
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── category.py              # Category ORM model
│   │   ├── question.py              # Question ORM model
│   │   ├── candidate.py             # Candidate ORM model
│   │   ├── session.py               # Session + SessionQuestion models
│   │   └── proctor.py               # ProctorLog + Violation models
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── auth.py                  # Register / OTP / Token schemas
│   │   ├── test.py                  # Question, Answer, Flag schemas
│   │   ├── admin.py                 # Category, Upload, Candidate list
│   │   ├── grade.py                 # GradeRequest / GradeResponse
│   │   └── report.py               # Report download schemas
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py                  # /api/auth/*
│   │   ├── test.py                  # /api/test/*
│   │   ├── grade.py                 # /api/grade/*
│   │   ├── proctor.py               # /api/proctor/*
│   │   ├── report.py                # /api/report/*
│   │   └── admin.py                 # /api/admin/*
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── excel_parser.py          # openpyxl ingestion + validation
│   │   ├── shuffle_engine.py        # MCQ option permutation per session
│   │   ├── otp_service.py           # 6-digit OTP generation + SMTP send
│   │   ├── gemini_service.py        # Google Gemini API wrapper
│   │   └── pdf_service.py           # WeasyPrint report generation
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── security.py              # JWT encode/decode, password hashing
│   │   └── encryption.py            # AES encrypt/decrypt for answers
│   │
│   └── alembic/
│       ├── alembic.ini
│       ├── env.py
│       └── versions/                # Auto-generated migration scripts
│
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf                   # Production reverse-proxy config
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   ├── tailwind.config.ts
│   ├── postcss.config.js
│   ├── tsconfig.json
│   │
│   └── src/
│       ├── main.tsx                 # React entry-point
│       ├── App.tsx                  # Router setup
│       ├── index.css                # Tailwind base imports
│       │
│       ├── api/
│       │   ├── client.ts            # Axios instance (baseURL, interceptors)
│       │   └── endpoints.ts         # Typed API call functions
│       │
│       ├── store/
│       │   ├── authStore.ts         # JWT + candidate state
│       │   ├── testStore.ts         # Questions, answers, flags, timer
│       │   └── adminStore.ts        # Categories, candidate list
│       │
│       ├── pages/
│       │   ├── Register.tsx
│       │   ├── VerifyOTP.tsx
│       │   ├── Test.tsx
│       │   ├── Result.tsx
│       │   └── admin/
│       │       ├── Dashboard.tsx
│       │       ├── Categories.tsx
│       │       ├── Upload.tsx
│       │       └── CandidateDetail.tsx
│       │
│       ├── components/
│       │   ├── QuestionCard.tsx
│       │   ├── Timer.tsx
│       │   ├── SidebarNav.tsx
│       │   ├── ProgressBar.tsx
│       │   ├── WebcamMonitor.tsx
│       │   └── FlagButton.tsx
│       │
│       └── hooks/
│           ├── useProctor.ts        # Webcam capture + violation detection
│           └── useTimer.ts          # Countdown logic with server sync
│
└── tests/
    ├── backend/
    │   ├── test_auth.py
    │   ├── test_excel_parser.py
    │   ├── test_shuffle_engine.py
    │   └── test_grading.py
    └── frontend/
        └── e2e/                     # Playwright E2E specs
```

---

## 2. Tech Stack Summary

| Layer          | Technology                         | Purpose                                  |
|----------------|------------------------------------|------------------------------------------|
| **Backend**    | FastAPI + Uvicorn                  | ASGI web framework & server              |
| **ORM**        | SQLAlchemy 2.0 + Alembic          | Database models & migrations             |
| **AI**         | Google Gemini API (`gemini-1.5-pro`) | Subjective answer grading              |
| **Frontend**   | React 18 + Vite 5                 | SPA with HMR dev server                 |
| **Styling**    | Tailwind CSS 3                    | Utility-first CSS framework             |
| **State**      | Zustand                           | Lightweight global state management      |
| **HTTP**       | Axios + React Query               | API communication & caching             |
| **DB (dev)**   | SQLite                            | Zero-config local development            |
| **DB (prod)**  | PostgreSQL 15                     | Production-grade relational DB           |
| **Container**  | Docker + docker-compose v2        | Reproducible environments               |
| **PDF**        | WeasyPrint                        | Server-side report generation            |

---

## 3. Environment Variables

Create `.env` at the project root (see `.env.example`):

```dotenv
# ─── Database ───────────────────────────────────
DB_URL=sqlite:///./dev.db                          # Dev: SQLite
# DB_URL=postgresql://user:pass@db:5432/interview  # Prod: PostgreSQL
DB_PASSWORD=changeme

# ─── Auth ───────────────────────────────────────
JWT_SECRET=super-secret-key-change-in-production
JWT_EXPIRE_MINUTES=120

# ─── Email / OTP ────────────────────────────────
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=you@gmail.com
SMTP_PASS=app-password
FROM_EMAIL=noreply@interview-platform.com

# ─── Google Gemini ──────────────────────────────
GEMINI_API_KEY=your-gemini-api-key

# ─── Proctoring ─────────────────────────────────
WEBCAM_SNAPSHOT_INTERVAL_SEC=30
```

---

## 4. Database Schema

### 4.1 Entity-Relationship Diagram

```mermaid
erDiagram
    categories ||--o{ topics : has
    categories ||--o{ questions : contains
    topics ||--o{ questions : groups
    candidates ||--o{ sessions : takes
    sessions ||--o{ session_questions : includes
    sessions ||--o{ proctor_logs : captures
    sessions ||--o{ violations : records
    questions ||--o{ session_questions : assigned_to
```

### 4.2 Table Definitions

#### `categories`
| Column       | Type           | Constraints             |
|--------------|----------------|-------------------------|
| `id`         | INTEGER        | PRIMARY KEY             |
| `name`       | VARCHAR(100)   | UNIQUE, NOT NULL        |
| `created_at` | TIMESTAMP      | DEFAULT NOW()           |

#### `topics`
| Column        | Type           | Constraints             |
|---------------|----------------|-------------------------|
| `id`          | INTEGER        | PRIMARY KEY             |
| `name`        | VARCHAR(200)   | NOT NULL                |
| `category_id` | INTEGER        | FK → categories.id      |
| `created_at`  | TIMESTAMP      | DEFAULT NOW()           |

#### `questions`
| Column               | Type                     | Constraints        |
|----------------------|--------------------------|--------------------|
| `id`                 | INTEGER                  | PRIMARY KEY        |
| `category_id`        | INTEGER                  | FK → categories.id |
| `topic_id`           | INTEGER                  | FK → topics.id     |
| `question_type`      | ENUM('MCQ','Subjective') | NOT NULL           |
| `question_text`      | TEXT                     | NOT NULL           |
| `option_a`           | TEXT                     | NULLABLE           |
| `option_b`           | TEXT                     | NULLABLE           |
| `option_c`           | TEXT                     | NULLABLE           |
| `option_d`           | TEXT                     | NULLABLE           |
| `correct_answer_hash`| TEXT                     | ENCRYPTED          |
| `created_at`         | TIMESTAMP                | DEFAULT NOW()      |

#### `candidates`
| Column         | Type          | Constraints             |
|----------------|---------------|-------------------------|
| `id`           | INTEGER       | PRIMARY KEY             |
| `name`         | VARCHAR(200)  | NOT NULL                |
| `email`        | VARCHAR(255)  | UNIQUE, NOT NULL        |
| `otp_code`     | VARCHAR(6)    | NULLABLE                |
| `otp_verified` | BOOLEAN       | DEFAULT FALSE           |
| `created_at`   | TIMESTAMP     | DEFAULT NOW()           |

#### `sessions`
| Column         | Type      | Constraints             |
|----------------|-----------|-------------------------|
| `id`           | INTEGER   | PRIMARY KEY             |
| `candidate_id` | INTEGER   | FK → candidates.id      |
| `started_at`   | TIMESTAMP |                         |
| `completed_at` | TIMESTAMP | NULLABLE                |
| `score_mcq`    | INTEGER   | DEFAULT 0               |
| `score_subj`   | FLOAT     | DEFAULT 0               |
| `total_score`  | FLOAT     | DEFAULT 0               |

#### `session_questions`
| Column            | Type    | Constraints           |
|-------------------|---------|-----------------------|
| `id`              | INTEGER | PRIMARY KEY           |
| `session_id`      | INTEGER | FK → sessions.id      |
| `question_id`     | INTEGER | FK → questions.id     |
| `shuffled_options` | JSON   | NULLABLE              |
| `answer_text`     | TEXT    | NULLABLE              |
| `is_flagged`      | BOOLEAN | DEFAULT FALSE         |
| `time_spent_sec`  | INTEGER | DEFAULT 0             |
| `ai_score`        | FLOAT   | NULLABLE              |
| `ai_critique`     | TEXT    | NULLABLE              |

#### `proctor_logs`
| Column         | Type      | Constraints        |
|----------------|-----------|--------------------|
| `id`           | INTEGER   | PRIMARY KEY        |
| `session_id`   | INTEGER   | FK → sessions.id   |
| `snapshot_b64` | TEXT      |                    |
| `captured_at`  | TIMESTAMP |                    |

#### `violations`
| Column           | Type         | Constraints        |
|------------------|--------------|--------------------|
| `id`             | INTEGER      | PRIMARY KEY        |
| `session_id`     | INTEGER      | FK → sessions.id   |
| `violation_type` | VARCHAR(50)  |                    |
| `occurred_at`    | TIMESTAMP    |                    |

---

## 5. Docker Setup

### 5.1 `docker-compose.yml`

```yaml
version: "3.9"

services:
  db:
    image: postgres:15-alpine
    restart: unless-stopped
    environment:
      POSTGRES_DB: interview
      POSTGRES_USER: interview_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    restart: unless-stopped
    ports:
      - "8000:8000"
    env_file: .env
    depends_on:
      - db

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    restart: unless-stopped
    ports:
      - "3000:80"
    depends_on:
      - backend

volumes:
  pgdata:
```

### 5.2 Backend `Dockerfile`

```dockerfile
# ---- Build Stage ----
FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---- Runtime Stage ----
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 5.3 Frontend `Dockerfile`

```dockerfile
# ---- Build Stage ----
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# ---- Serve Stage ----
FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
```

---

## 6. Dependencies

### 6.1 Backend (`requirements.txt`)

```
fastapi>=0.111
uvicorn[standard]
sqlalchemy>=2.0
alembic
pydantic[email]>=2.0
python-jose[cryptography]
passlib[bcrypt]
openpyxl
google-generativeai
weasyprint
aiosmtplib
python-multipart
python-dotenv
aiosqlite
psycopg2-binary
```

### 6.2 Frontend (`package.json` — key dependencies)

```json
{
  "dependencies": {
    "react": "^18.3.0",
    "react-dom": "^18.3.0",
    "react-router-dom": "^6.26.0",
    "zustand": "^4.5.0",
    "axios": "^1.7.0",
    "@tanstack/react-query": "^5.50.0",
    "react-webcam": "^7.2.0",
    "react-timer-hook": "^3.0.0",
    "html2pdf.js": "^0.10.1"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.3.0",
    "vite": "^5.4.0",
    "tailwindcss": "^3.4.0",
    "postcss": "^8.4.0",
    "autoprefixer": "^10.4.0",
    "typescript": "^5.5.0",
    "@types/react": "^18.3.0",
    "@types/react-dom": "^18.3.0"
  }
}
```

---

## 7. Quick Start (Local Development)

```bash
# 1. Clone & configure
git clone <repo-url> && cd interview-screening
cp .env.example .env          # Fill in your keys

# 2. Backend
cd backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head          # Run migrations
uvicorn main:app --reload     # http://localhost:8000

# 3. Frontend (new terminal)
cd frontend
npm install
npm run dev                   # http://localhost:5173

# 4. Docker (full stack)
docker compose up --build     # Backend :8000 | Frontend :3000 | DB :5432
```

---

## 8. Excel Upload Template

| Category | Topic | QuestionType | Question | Option1 | Option2 | Option3 | Option4 | CorrectAnswer |
|----------|-------|-------------|----------|---------|---------|---------|---------|---------------|
| Python   | OOP   | MCQ         | What is encapsulation? | Hiding data | Inheriting data | Looping | None | Hiding data |
| Python   | OOP   | Subjective  | Explain polymorphism with an example. | | | | | Polymorphism allows objects of different classes to be treated as objects of a common parent class… |

> **Rules:** `Category` must match an existing admin-created category. `Topic` is auto-created if new. MCQ rows require all four options. `CorrectAnswer` for subjective = reference answer for AI grading.
