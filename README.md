# 🧠 Backend – AI-Powered Quiz Web App

[Try the practice demo](https://quiz-app-frontend.nick-efe-oni.dev/) | [API documentation](https://quiz-app-backend.nick-efe-oni.dev/docs)

The hosted version uses local fill-in-the-blank generation, not Gemini. Use only fictional details and non-sensitive sample documents.

This is the **FastAPI backend** for the AI-powered quiz generation platform. It handles user authentication, file uploads, quiz generation using Gemini AI, answer evaluation, history tracking, and more.

---

### Related Repositories

> 🖥️ The frontend for this project is built with React.js. Check it out here: [quiz-app-frontend](https://github.com/VictoriousWealth/quiz-app-frontend)

---

## 🚀 Tech Stack

- **FastAPI** (with Starlette and Pydantic)
- **SQLAlchemy** (ORM with PostgreSQL)
- **Alembic** for database migrations
- **Google Gemini API** for AI-powered quiz generation
- **UUID-based models** for secure record identification
- **JWT Authentication**

---

## 📁 Folder Structure

```bash
.
├── ai_prompts/                 # Gemini AI prompts engineering
├── backend
    ├── alembic/                # Migration scripts
    ├── alembic.ini             # Alembic config
    ├── auth/                   # Login, password hashing, token generation
    ├── db/                     # Database models and session management
    ├── main.py                 # App entry point
    ├── uploads/                # Uploaded files (PDF, DOCX, TXT)
    ├── Procfile                # Deployemnt instructions
    ├── requirements.txt        # Backend dependencies
    ├── routes/                 # API routes: answers, quizzes, uploads, users
    ├── runtime.txt
    ├── services/               # Gemini AI service logic
    └── tests/                  # Pytest-based test suite
```

---

## 🔐 Authentication

- JWT tokens are issued on login via `/auth/login`
- Token is passed in the header: `Authorization: Bearer <token>`
- Authenticated endpoints use FastAPI `Depends` to extract and verify tokens

---

## 📂 API Endpoints (Key Routes)

| Method | Path                        | Description                                  |
|--------|-----------------------------|----------------------------------------------|
| POST   | `/auth/register`            | Register a new user                          |
| POST   | `/auth/login`               | Log in and receive JWT token                 |
| POST   | `/upload-db/`               | Upload a document (PDF, DOCX, TXT)           |
| POST   | `/quizzes/generate/`        | Trigger Gemini to generate quiz questions    |
| POST   | `/answers/`                 | Submit answers and receive evaluation        |
| GET    | `/dashboard`                | Get user-specific uploaded files/quizzes     |
| GET    | `/dashboard/files/{id}`     | Get quizzes per uploaded file                |
| GET    | `/history`                  | View latest attempt for each quiz            |
| GET    | `/history/{quiz_id}`        | View all attempts for a quiz                 |

---

## 📚 API Documentation

The former Heroku service is retired. Run locally and open
http://localhost:8000/docs. Use a dedicated PostgreSQL database and a
fresh signing secret. Set `FRONTEND_ORIGIN` to the browser origin (no
trailing slash) and `GEMINI_MODEL` to an available model. The public demo uses
`QUIZ_MODE=practice`: fill-in-the-blank questions generated locally, not
Gemini. Source text is retained in PostgreSQL for additional sections. The
uploaded file is deleted after extraction. Only use synthetic material.
Use a new database for this schema; existing installations must migrate
`questions.quiz_id` to UUID and add `uploaded_files.source_text` (text).
Use a unique `SECRET_KEY` of at least 32 characters.
The Docker service starts Uvicorn on port 8000. The browser and API use
different origins, so configure the frontend allowlist before deployment.
Wrangler state is local only and excluded from version control.

---

## 🧠 AI Integration

- Uses **Google Gemini** via `services/gemini_service.py`
- Prompt engineering done in `ai_prompts/gemini_prompts.py`
- All quizzes include: `question`, `options[]`, `correct answer`, and `explanation`

---

## 🧪 Testing

Tests are located in `backend/tests/` and use **Pytest**

### ✅ Covered
- Auth flows
- Upload validations (`PDF`/`DOCX`/`TXT` only)
- Quiz submission and scoring
- Dashboard and history fetch
- Edge cases (e.g., empty files, bad JSON, invalid quiz attempts)

### Run tests:
```bash
cd backend
pytest
```

---

## ⚙️ Setup Instructions

### 1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate    # Windows
```

### 2. Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Set environment variables in `.env`:
```
DATABASE_URL=postgresql://user:password@localhost/quizdb
GEMINI_API_KEY=your_google_gemini_key
GEMINI_MODEL=your_enabled_model
SECRET_KEY=your_jwt_secret_key
```

### 4. Start on a fresh database:
```bash
cd backend
```

### 5. Start backend:
```bash
uvicorn main:app --reload
```

Multiple-choice submissions are scored using the stored questions belonging
to the signed-in user. Gemini is only needed to generate new questions.

---

## 📌 Notes

- Gemini-generated quizzes are stored per file per user
- Each quiz has multiple attempts tracked
- UUIDs ensure secure and unique identification
- CORS enabled for frontend at `http://localhost:3000`

---

## 🌟 Example Prompts
See `ai_prompts/` for detailed prompt templates sent to Gemini API.

---

## Responsive video demo

[![Watch the 22-second Quizify AI demo](./docs/videos/desktop.jpg)](./docs/videos/desktop.mp4)

Watch: [Desktop (16:9)](./docs/videos/desktop.mp4) · [Tablet (4:3)](./docs/videos/tablet.mp4) · [Phone (9:16)](./docs/videos/mobile.mp4)

Upload study material → answer quiz questions → review answers and explanations. Each edition shows the frontend captured at its corresponding responsive layout. The app currently displays **QuizGen** in its navigation; **Quizify AI** is its portfolio name.

These edited demos use fictional biology questions and local fixture responses. They illustrate the frontend workflow, not live AI generation or a production backend session. GitHub README video versions are selected manually.

<details>
<summary>Media credits</summary>

[Music and sound-effect credits](./docs/videos/credits.txt).

</details>

## Related Docs

- [Overview](./docs/architecture/overview.md): High-level description of system components.
- [Data Flow](./docs/architecture/data_flow.md): Describes how data moves from upload to evaluation.
- [API Design](./docs/architecture/api_design.md): RESTful endpoints powering the system.
- [General System Diagram (PDF)](./docs/diagrams/general_system_flow.pdf): Visual architecture representation.
- [User Stories](./docs/user_stories/20250409_143339_user_story.txt): Features from a user perspective.
- [System Architecture](./docs/README_architecture.md): Direct access to all technical documentation related to the system design, architecture, and data flow of the **AI-Powered Quiz Web App**.

---

## 📄 License
MIT License

---

## 📬 Contact
Built with 💙 by [Nick Efe Oni](mailto:efeoni10@gmail.com).

Feel free to fork, star, and share your feedback!

## ✍️ Author

**Nick Efe Oni**  
[GitHub](https://github.com/VictoriousWealth) • [LinkedIn](https://www.linkedin.com/in/nick-efe-oni)  
✉️ [efeoni10@gmail.com](mailto:efeoni10@gmail.com)
