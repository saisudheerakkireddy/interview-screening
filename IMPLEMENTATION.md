# Interview Screening AI Platform – Implementation Guide

> **23 Requirements · 8 Sprints · 26 Dev Days**

---

## Sprint S-1: Foundation & Infrastructure (3 days)

### Objectives
- Repository scaffolding, Docker configuration, database schema, Alembic migrations, environment configuration

### Backend Tasks

#### 1.1 Project Initialization
```bash
mkdir -p backend/{models,schemas,routers,services,utils,alembic}
touch backend/main.py backend/config.py backend/database.py
```

#### 1.2 `config.py` — Pydantic Settings
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_URL: str = "sqlite+aiosqlite:///./dev.db"
    JWT_SECRET: str = "changeme"
    JWT_EXPIRE_MINUTES: int = 120
    GEMINI_API_KEY: str = ""
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASS: str = ""
    FROM_EMAIL: str = ""
    WEBCAM_SNAPSHOT_INTERVAL_SEC: int = 30

    class Config:
        env_file = ".env"
```

#### 1.3 `database.py` — Async SQLAlchemy Engine
```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_async_engine(settings.DB_URL, echo=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
```

#### 1.4 ORM Models (`models/`)

| File             | Models                          | Key Fields                                               |
|------------------|---------------------------------|----------------------------------------------------------|
| `category.py`    | `Category`, `Topic`             | name, category_id (FK)                                   |
| `question.py`    | `Question`                      | question_type (enum), options a–d, correct_answer_hash   |
| `candidate.py`   | `Candidate`                     | name, email (unique), otp_code, otp_verified             |
| `session.py`     | `Session`, `SessionQuestion`    | candidate_id (FK), scores, shuffled_options (JSON)       |
| `proctor.py`     | `ProctorLog`, `Violation`       | snapshot_b64, violation_type                             |

#### 1.5 Alembic Setup
```bash
cd backend
alembic init alembic
# Edit alembic/env.py to import Base.metadata and Settings.DB_URL
alembic revision --autogenerate -m "initial schema"
alembic upgrade head
```

#### 1.6 `main.py` — FastAPI App
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Interview Screening AI", version="1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Include routers
# app.include_router(auth_router, prefix="/api/auth")
# app.include_router(test_router, prefix="/api/test")
# ... etc.

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
```

#### 1.7 Docker & Compose
- Write `backend/Dockerfile` (multi-stage Python 3.11)
- Write `frontend/Dockerfile` (Node 20 build → Nginx serve)
- Write `docker-compose.yml` with `db`, `backend`, `frontend` services

### Deliverables Checklist
- [ ] Repo structure created
- [ ] SQLAlchemy models for all 8 tables
- [ ] Alembic initial migration generated & applied
- [ ] `docker-compose up` starts all 3 services
- [ ] `.env.example` with all 10 environment variables

---

## Sprint S-2: Auth & Candidate Registration (3 days)

### API Endpoints

| Method | Path                    | Auth  | Description                       |
|--------|-------------------------|-------|-----------------------------------|
| POST   | `/api/auth/register`    | ✗     | Register candidate, trigger OTP   |
| POST   | `/api/auth/verify-otp`  | ✗     | Validate OTP, return JWT          |

### Backend Implementation

#### 2.1 `services/otp_service.py`
- Generate cryptographically secure 6-digit code
- Store hashed OTP in `candidates.otp_code` with 10-minute TTL
- Send via `aiosmtplib` (async SMTP)
- Dev mode fallback: log OTP to console

#### 2.2 `utils/security.py`
```python
from jose import jwt
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_access_token(data: dict) -> str: ...
def verify_token(token: str) -> dict: ...
def hash_otp(otp: str) -> str: ...
def verify_otp(plain: str, hashed: str) -> bool: ...
```

#### 2.3 `routers/auth.py`
- `POST /register`: validate email format → create/update candidate → generate OTP → send email → return `{"message": "OTP sent"}`
- `POST /verify-otp`: lookup candidate by email → verify hashed OTP → check TTL → issue JWT → return `{"token": "...", "candidate_id": N}`

#### 2.4 Pydantic Schemas (`schemas/auth.py`)
```python
class RegisterRequest(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    email: EmailStr

class OTPVerifyRequest(BaseModel):
    email: EmailStr
    otp_code: str = Field(min_length=6, max_length=6)

class TokenResponse(BaseModel):
    token: str
    candidate_id: int
```

### Frontend Implementation

#### 2.5 `pages/Register.tsx`
- Form: Name + Email inputs with validation
- On submit → call `POST /api/auth/register`
- On success → redirect to `/verify-otp`

#### 2.6 `pages/VerifyOTP.tsx`
- 6-digit OTP input (auto-focus next digit)
- Timer showing OTP expiry countdown
- Resend OTP button (with cooldown)
- On success → store JWT in Zustand → redirect to `/test`

#### 2.7 `store/authStore.ts`
```typescript
interface AuthState {
  token: string | null;
  candidateId: number | null;
  setAuth: (token: string, id: number) => void;
  clearAuth: () => void;
}
```

### Deliverables Checklist
- [ ] Registration endpoint creates candidate + sends OTP
- [ ] OTP validation returns valid JWT
- [ ] React registration + OTP pages functional
- [ ] JWT middleware protects authenticated routes
- [ ] Dev mode OTP fallback working

---

## Sprint S-3: Admin – Data Ingestion (4 days)

### API Endpoints

| Method | Path                      | Auth    | Description                    |
|--------|---------------------------|---------|--------------------------------|
| GET    | `/api/admin/categories`   | admin   | List all categories            |
| POST   | `/api/admin/categories`   | admin   | Create a category              |
| POST   | `/api/admin/upload-excel`  | admin   | Parse .xlsx, bulk-insert Qs    |

### Backend Implementation

#### 3.1 `routers/admin.py` — Category CRUD
- `GET /categories` → paginated list with question count
- `POST /categories` → create with duplicate-name check
- `PUT /categories/:id` → rename
- `DELETE /categories/:id` → soft delete (only if no questions linked)

#### 3.2 `services/excel_parser.py`
```python
def parse_excel(file: UploadFile) -> tuple[list[Question], list[dict]]:
    """
    Reads .xlsx with openpyxl.
    Validates columns: Category, Topic, QuestionType, Question,
                       Option1-4, CorrectAnswer.
    Returns (valid_questions, error_rows).
    """
```

**Validation rules:**
- Category must match existing admin-created category (case-insensitive)
- Topic auto-created under its category if new
- QuestionType must be `MCQ` or `Subjective`
- MCQ rows require all 4 options + CorrectAnswer matching one option
- Subjective rows: options must be blank, CorrectAnswer = reference answer
- Return row-level errors with row number + reason

#### 3.3 `services/shuffle_engine.py`
```python
import random

def shuffle_mcq_options(question: Question, seed: int) -> dict:
    """
    Creates deterministic shuffle of options for a session.
    Returns {"options": ["opt3","opt1","opt4","opt2"], "mapping": {0:2, 1:0, 2:3, 3:1}}
    """
    options = [question.option_a, question.option_b, question.option_c, question.option_d]
    rng = random.Random(seed)
    indexed = list(enumerate(options))
    rng.shuffle(indexed)
    return {
        "options": [opt for _, opt in indexed],
        "mapping": {new_idx: orig_idx for new_idx, (orig_idx, _) in enumerate(indexed)}
    }
```

#### 3.4 `utils/encryption.py`
- AES-256 encrypt/decrypt for `correct_answer_hash` field
- Key derived from `JWT_SECRET` via PBKDF2

### Frontend Implementation

#### 3.5 `pages/admin/Categories.tsx`
- Table listing categories with create/edit/delete actions
- Modal form for category creation

#### 3.6 `pages/admin/Upload.tsx`
- Drag-and-drop .xlsx upload zone
- Preview parsed questions before confirming
- Display row-level validation errors
- Success summary: N questions imported across M topics

### Deliverables Checklist
- [ ] Category CRUD fully functional
- [ ] Excel parser handles MCQ + Subjective rows
- [ ] Row-level validation errors returned to admin
- [ ] Shuffle engine produces deterministic permutations
- [ ] Correct answers encrypted at rest
- [ ] Admin UI for categories + upload working

---

## Sprint S-4: Candidate Test UI (4 days)

### API Endpoints

| Method | Path                 | Auth | Description                              |
|--------|----------------------|------|------------------------------------------|
| GET    | `/api/test/questions`| ✓    | Shuffled question set for active session |
| POST   | `/api/test/answer`   | ✓    | Save single answer (auto-save)           |
| POST   | `/api/test/flag`     | ✓    | Toggle flag-for-review                   |
| POST   | `/api/test/submit`   | ✓    | Finalise session, trigger grading        |

### Backend Implementation

#### 4.1 `routers/test.py`
- `GET /questions`: Create session → assign questions → shuffle MCQ options → return question list (without correct answers)
- `POST /answer`: Upsert answer in `session_questions`, update `time_spent_sec`
- `POST /flag`: Toggle `is_flagged` on `session_questions`
- `POST /submit`: Set `completed_at` → auto-grade MCQs → queue subjective grading → return scores

#### 4.2 MCQ Auto-Grading Logic
```python
def grade_mcq(session_question: SessionQuestion, question: Question) -> bool:
    """Compare answer_text against decrypted correct_answer using shuffle mapping."""
    mapping = session_question.shuffled_options["mapping"]
    # Reverse-map selected option index to original index
    # Compare with correct_answer
```

### Frontend Implementation

#### 4.3 `pages/Test.tsx` — Main Test Interface
Layout:
```
┌─────────────┬──────────────────────────────────────┐
│  Sidebar     │  Header: Timer | Progress | Submit  │
│  Nav         │─────────────────────────────────────│
│              │                                      │
│  Section 1   │  QuestionCard                       │
│  ├ Q1 ●      │  ┌─────────────────────────────┐   │
│  ├ Q2 ○      │  │ Q3. What is polymorphism?    │   │
│  ├ Q3 ◉      │  │                              │   │
│  Section 2   │  │ ○ Option A                   │   │
│  ├ Q4 ○      │  │ ● Option B                   │   │
│  ├ Q5 ⚑      │  │ ○ Option C                   │   │
│              │  │ ○ Option D                   │   │
│              │  │                              │   │
│  Legend:     │  │ [Flag] [Prev] [Next]         │   │
│  ● Answered  │  └─────────────────────────────┘   │
│  ○ Unanswered│                                      │
│  ⚑ Flagged   │  WebcamMonitor (floating corner)    │
└─────────────┴──────────────────────────────────────┘
```

#### 4.4 `components/Timer.tsx`
- Server-provided `session.started_at` + configured duration → derive deadline
- `useTimer` hook with `setInterval` for countdown display
- Warn at 5 minutes remaining (visual + audio cue)
- Auto-submit on expiry via `POST /api/test/submit`

#### 4.5 `components/SidebarNav.tsx`
- Group questions by Topic
- Show status indicators: answered (●), unanswered (○), flagged (⚑)
- Click to navigate to specific question

#### 4.6 `components/QuestionCard.tsx`
- MCQ: Radio buttons for shuffled options
- Subjective: Large textarea (copy-paste disabled)
- Auto-save on change (debounced 500ms) → `POST /api/test/answer`
- Flag button toggle

#### 4.7 `components/ProgressBar.tsx`
- Visual bar: `attempted / total` with percentage
- Real-time update as answers are saved

#### 4.8 `store/testStore.ts`
```typescript
interface TestState {
  questions: Question[];
  answers: Record<number, string>;       // questionId → answer
  flags: Record<number, boolean>;         // questionId → flagged
  currentIndex: number;
  sessionId: number | null;
  deadline: Date | null;
}
```

### Deliverables Checklist
- [ ] Question delivery with shuffled MCQ options
- [ ] Answer auto-save on every input
- [ ] Flag-for-review toggle + visual indicator
- [ ] Countdown timer with auto-submit
- [ ] Section-grouped sidebar navigation
- [ ] Progress counter (attempted / total)
- [ ] Subjective textarea with copy-paste disabled

---

## Sprint S-5: Proctoring (3 days)

### API Endpoints

| Method | Path                     | Auth | Description                    |
|--------|--------------------------|------|--------------------------------|
| POST   | `/api/proctor/snapshot`  | ✓    | Accept base64 webcam image     |
| POST   | `/api/proctor/violation` | ✓    | Log tab-switch / blur event    |

### Backend Implementation

#### 5.1 `routers/proctor.py`
- `POST /snapshot`: Validate base64 string → insert into `proctor_logs` → return `{"status": "ok"}`
- `POST /violation`: Insert into `violations` (type: `tab_switch` | `window_blur` | `fullscreen_exit`) → return violation count

#### 5.2 Server-Side Measures
- JWT required on all `/api/test/*` and `/api/proctor/*` routes
- Session start/end timestamps server-validated (client timer is display-only)
- Auto-submit if server detects session expiry on any request
- Violation count surfaced in admin candidate detail view

### Frontend Implementation

#### 5.3 `hooks/useProctor.ts`
```typescript
export function useProctor(sessionId: number) {
  // 1. Request webcam permission via navigator.mediaDevices.getUserMedia
  // 2. setInterval every WEBCAM_SNAPSHOT_INTERVAL_SEC:
  //    - Capture frame from <video> to <canvas>
  //    - canvas.toDataURL('image/jpeg', 0.5) → POST /api/proctor/snapshot
  // 3. Register event listeners:
  //    - document.addEventListener('visibilitychange', handleTabSwitch)
  //    - window.addEventListener('blur', handleBlur)
  //    - document.addEventListener('fullscreenchange', handleFullscreen)
  // 4. Cleanup on unmount
}
```

#### 5.4 `components/WebcamMonitor.tsx`
- Floating PiP-style video preview in corner of test UI
- Visual indicator: green dot = active, red dot = permission denied
- Graceful fallback if webcam denied (flag in session, no blocking)

#### 5.5 Anti-Cheat Event Handlers
```typescript
// Copy-paste blocking (on question + answer elements)
onCopy={(e) => e.preventDefault()}
onPaste={(e) => e.preventDefault()}
onCut={(e) => e.preventDefault()}
onContextMenu={(e) => e.preventDefault()}  // Right-click disable
```

#### 5.6 Tab-Switch Detection
```typescript
document.addEventListener('visibilitychange', () => {
  if (document.hidden) {
    api.post('/api/proctor/violation', {
      session_id: sessionId,
      violation_type: 'tab_switch'
    });
    showWarningOverlay("Tab switch detected! This has been recorded.");
  }
});
```

### Deliverables Checklist
- [ ] Webcam snapshot capture at configurable interval
- [ ] Tab-switch + window blur detection & logging
- [ ] Copy/paste/cut/right-click disabled on test elements
- [ ] Fullscreen prompt with exit detection
- [ ] Violation count visible in admin dashboard
- [ ] Graceful webcam permission denial handling

---

## Sprint S-6: AI Grading Pipeline (3 days)

### API Endpoints

| Method | Path                      | Auth | Description                           |
|--------|---------------------------|------|---------------------------------------|
| POST   | `/api/grade/subjective`   | ✓    | Internal: Gemini grading per question |

### Backend Implementation

#### 6.1 `services/gemini_service.py`
```python
import google.generativeai as genai

class GeminiGrader:
    SYSTEM_PROMPT = """Act as a strict technical interviewer. You will receive a 
    question, a reference correct answer, and the candidate's answer. Return ONLY 
    a JSON object with exactly two fields: 'score' (integer 0-10) and 'critique' 
    (string, 2-4 sentences explaining the score)."""

    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-pro')

    async def grade(self, question: str, reference: str, answer: str) -> dict:
        prompt = f"""Question: {question}
Reference Answer: {reference}
Candidate Answer: {answer}"""
        response = await self.model.generate_content_async(
            [{"role": "user", "parts": [prompt]}],
            generation_config={"response_mime_type": "application/json"}
        )
        return json.loads(response.text)  # {"score": N, "critique": "..."}
```

#### 6.2 `routers/grade.py` — Grading Pipeline
```python
@router.post("/subjective")
async def grade_subjective(session_id: int, db: AsyncSession = Depends(get_db)):
    # 1. Fetch all subjective session_questions for this session
    # 2. For each:
    #    a. Decrypt reference answer from question.correct_answer_hash
    #    b. Call gemini_service.grade(question, reference, candidate_answer)
    #    c. Store ai_score + ai_critique in session_questions
    #    d. Handle: truncate answer at 4000 tokens if too long
    # 3. Aggregate: session.score_subj = avg(ai_scores) * weight
    # 4. session.total_score = score_mcq + score_subj
```

#### 6.3 Error Handling & Resilience
- **Rate limiting**: Sequential grading with 500ms delay between calls
- **Retry**: 3 attempts per question with exponential backoff
- **Fallback**: If Gemini fails after retries → `ai_score = None`, `ai_critique = "Grading failed – pending manual review"`
- **Token limit**: Truncate candidate answers at 4000 tokens, log truncation
- **Validation**: Parse JSON response strictly; reject malformed responses

#### 6.4 Grading Trigger Flow
```
POST /api/test/submit
  ├── 1. Mark session completed_at = now()
  ├── 2. Grade MCQs synchronously (fast, local)
  ├── 3. Queue async task: grade_subjective(session_id)  
  └── 4. Return immediate response with MCQ score
         (subjective scores available after async completion)
```

### Deliverables Checklist
- [ ] Gemini service wrapper with retry logic
- [ ] Subjective grading endpoint functional
- [ ] Score aggregation (MCQ + subjective) computed
- [ ] Error resilience: retries, fallbacks, token truncation
- [ ] Grading triggered automatically on test submission

---

## Sprint S-7: Reports & Export (3 days)

### API Endpoints

| Method | Path                          | Auth    | Description                        |
|--------|-------------------------------|---------|------------------------------------|
| GET    | `/api/report/candidate/:id`   | ✓       | Full result JSON for candidate     |
| GET    | `/api/report/download/:id`    | ✓       | Stream PDF report                  |
| GET    | `/api/admin/candidates`       | admin   | List all candidates with scores    |
| GET    | `/api/admin/export/:id`       | admin   | Generate per-candidate PDF/HTML    |

### Backend Implementation

#### 7.1 `routers/report.py`
- `GET /candidate/:id`: Return session details + all questions with answers + AI scores/critiques + violation count + proctoring summary
- `GET /download/:id`: Generate PDF via WeasyPrint → stream as `application/pdf`

#### 7.2 `services/pdf_service.py`
```python
from weasyprint import HTML

def generate_candidate_report(candidate, session, questions) -> bytes:
    """
    Renders HTML template with:
    - Candidate info (name, email, date)
    - Score summary (MCQ, Subjective, Total, Percentile)
    - Per-question breakdown:
      - Question text
      - Candidate answer
      - Correct answer (MCQ only)
      - AI score + critique (Subjective)
    - Proctoring summary (violation count, snapshot count)
    Returns PDF bytes.
    """
    html_content = render_template("report.html", ...)
    return HTML(string=html_content).write_pdf()
```

#### 7.3 `routers/admin.py` — Candidate Management
- `GET /candidates`: Paginated list with columns: Name, Email, Score, AI Grading Status, Violations, Date
- `GET /export/:id`: Same as report download but admin-scoped

### Frontend Implementation

#### 7.4 `pages/Result.tsx` (Candidate-facing)
- Score summary card (total, MCQ, subjective breakdown)
- Per-question review (read-only, with AI critique for subjective)
- Download PDF button → `GET /api/report/download/:id`

#### 7.5 `pages/admin/Dashboard.tsx`
- Candidate list table with search, sort, filter
- Columns: Name | Email | Total Score | MCQ Score | Subjective Score | Violations | Status
- Row click → navigate to candidate detail
- Bulk export button

#### 7.6 `pages/admin/CandidateDetail.tsx`
- Full candidate report view (same data as PDF but interactive)
- Proctoring tab: violation timeline + webcam snapshots gallery
- Export PDF / HTML buttons

### Deliverables Checklist
- [ ] Candidate result page with score breakdown
- [ ] PDF report generation via WeasyPrint
- [ ] Admin candidate list with sorting & filtering
- [ ] Admin per-candidate detail view
- [ ] PDF download working for both candidate & admin roles

---

## Sprint S-8: QA & Hardening (3 days)

### Testing Strategy

#### 8.1 Backend Unit Tests (`pytest`)
```bash
pytest tests/backend/ -v --cov=backend --cov-report=html
```

| Test File                  | Coverage Target                                    |
|----------------------------|----------------------------------------------------|
| `test_auth.py`             | Registration, OTP generation/verification, JWT     |
| `test_excel_parser.py`     | Valid/invalid Excel files, edge cases              |
| `test_shuffle_engine.py`   | Deterministic shuffling, seed consistency          |
| `test_grading.py`          | MCQ auto-grade, Gemini mock, score aggregation     |

#### 8.2 Frontend Unit Tests (`Vitest + React Testing Library`)
- Component rendering tests for QuestionCard, Timer, SidebarNav
- Store tests for Zustand state transitions
- API mock tests with MSW (Mock Service Worker)

#### 8.3 E2E Tests (`Playwright`)
```bash
npx playwright test
```

| Test Scenario                  | Flow                                                  |
|--------------------------------|-------------------------------------------------------|
| Candidate Registration         | Register → OTP → Verify → Redirected to test          |
| Full Test Flow                  | Start test → Answer questions → Submit → View result  |
| Admin Upload                    | Login as admin → Upload Excel → Verify questions      |
| Proctoring                      | Detect tab switch → Verify violation logged           |

### Security Audit Checklist
- [ ] JWT tokens expire correctly (120-min TTL)
- [ ] OTP codes hashed in database (never plaintext)
- [ ] Correct answers encrypted at rest (AES-256)
- [ ] CORS whitelist configured for production
- [ ] File upload validation (only .xlsx, size limit 10MB)
- [ ] SQL injection protection (parameterized queries via SQLAlchemy)
- [ ] Rate limiting on OTP resend (max 3 per 10 minutes)
- [ ] Input sanitization on all user-submitted text

### Performance Checklist
- [ ] Database indexes on: `candidates.email`, `sessions.candidate_id`, `session_questions.session_id`
- [ ] Async Gemini calls (non-blocking grading)
- [ ] Frontend code-splitting with React.lazy
- [ ] Image optimization for webcam snapshots (JPEG quality 50%)
- [ ] Connection pooling in SQLAlchemy for PostgreSQL

### Deliverables Checklist
- [ ] >80% backend test coverage
- [ ] Core E2E flows passing
- [ ] Security audit completed
- [ ] Performance optimizations applied
- [ ] README.md with full setup & usage documentation

---

## Risk Mitigation Summary

| Risk                                    | Mitigation                                                        |
|-----------------------------------------|-------------------------------------------------------------------|
| Gemini API rate limits / latency        | Async pipeline; grade after submit; retry with backoff; cache     |
| Webcam permission denied                | Graceful fallback; flag as 'No Webcam'; admin policy review       |
| Malformed Excel data                    | Row-level validation; return error report with row numbers        |
| OTP email delivery failure              | Resend with cooldown; dev mode console fallback                   |
| JWT token theft                         | Short TTL (120 min); HttpOnly cookies in prod; CORS whitelist     |
| Large subjective answers                | Truncate at 4000 tokens; log truncation                           |
| Concurrent SQLite sessions              | PostgreSQL in production; SQLite for local dev only               |

---

## Candidate Test Flow (End-to-End)

```mermaid
sequenceDiagram
    participant C as Candidate
    participant FE as React Frontend
    participant BE as FastAPI Backend
    participant DB as Database
    participant AI as Gemini API
    participant EM as SMTP Server

    C->>FE: Enter Name + Email
    FE->>BE: POST /api/auth/register
    BE->>EM: Send 6-digit OTP email
    BE->>DB: Store hashed OTP (10-min TTL)
    BE-->>FE: {"message": "OTP sent"}

    C->>FE: Enter OTP code
    FE->>BE: POST /api/auth/verify-otp
    BE->>DB: Verify OTP hash + TTL
    BE-->>FE: {"token": "JWT...", "candidate_id": N}

    FE->>BE: GET /api/test/questions (JWT)
    BE->>DB: Create session + assign shuffled questions
    BE-->>FE: Question list (shuffled MCQ options)

    loop Every answer change
        FE->>BE: POST /api/test/answer
        BE->>DB: Upsert answer in session_questions
    end

    loop Every 30 seconds
        FE->>BE: POST /api/proctor/snapshot (base64)
        BE->>DB: Insert into proctor_logs
    end

    loop On tab switch / blur
        FE->>BE: POST /api/proctor/violation
        BE->>DB: Insert into violations
    end

    C->>FE: Click Submit (or timer expires)
    FE->>BE: POST /api/test/submit
    BE->>DB: Grade MCQs (local, instant)
    BE->>AI: Grade subjective answers (async)
    AI-->>BE: {"score": N, "critique": "..."}
    BE->>DB: Store ai_score + ai_critique
    BE-->>FE: Score summary

    C->>FE: View Result page
    FE->>BE: GET /api/report/download/:id
    BE-->>FE: PDF report stream
```

---

## API Reference (All Endpoints)

| #  | Method | Path                          | Auth    | Description                              |
|----|--------|-------------------------------|---------|------------------------------------------|
| 1  | POST   | `/api/auth/register`          | ✗       | Candidate registration; triggers OTP     |
| 2  | POST   | `/api/auth/verify-otp`        | ✗       | Validate OTP; return JWT                 |
| 3  | GET    | `/api/test/questions`         | ✓       | Shuffled question set for session        |
| 4  | POST   | `/api/test/answer`            | ✓       | Save single answer (auto-save)           |
| 5  | POST   | `/api/test/flag`              | ✓       | Toggle flag-for-review                   |
| 6  | POST   | `/api/test/submit`            | ✓       | Finalise session; trigger grading        |
| 7  | POST   | `/api/grade/subjective`       | ✓       | Internal: Gemini grading pipeline        |
| 8  | GET    | `/api/report/candidate/:id`   | ✓       | Full result JSON for candidate           |
| 9  | GET    | `/api/report/download/:id`    | ✓       | Stream PDF report                        |
| 10 | POST   | `/api/proctor/snapshot`       | ✓       | Accept base64 webcam snapshot            |
| 11 | POST   | `/api/proctor/violation`      | ✓       | Log tab-switch / blur event              |
| 12 | GET    | `/api/admin/categories`       | admin   | List all categories                      |
| 13 | POST   | `/api/admin/categories`       | admin   | Create a category                        |
| 14 | POST   | `/api/admin/upload-excel`     | admin   | Parse .xlsx, bulk-insert questions       |
| 15 | GET    | `/api/admin/candidates`       | admin   | List candidates with scores              |
| 16 | GET    | `/api/admin/export/:id`       | admin   | Generate per-candidate PDF/HTML report   |
