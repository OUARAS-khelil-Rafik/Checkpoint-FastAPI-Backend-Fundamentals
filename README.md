# 🚀 Backend Fundamentals with FastAPI

A clean, beginner-friendly FastAPI project implementing four testable API endpoints:

- `GET /health`
- `POST /chat`
- `POST /quiz`
- `POST /summarise`

The AI-related routes currently use **deterministic placeholder logic**. This keeps the project easy to run and test without an API key. A real AI provider can be integrated later without changing the public API structure.

## 📁 Project structure

```text
fastapi_backend_fundamentals/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   └── routers/
│       ├── __init__.py
│       ├── chat.py
│       ├── quiz.py
│       └── summarise.py
├── docs/
│   └── api-test-report.md
├── notebooks/
│   └── fastapi_backend_fundamentals.ipynb
├── tests/
│   └── test_api.py
├── requirements.txt
└── README.md
```

## 🧰 Installation

Python 3.10+ is recommended.

```bash
python -m venv .venv
```

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the API

From the project root:

```bash
uvicorn app.main:app --reload
```

The API is available at:

- `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## 🧪 Example requests

### Health

```bash
curl http://127.0.0.1:8000/health
```

Expected shape:

```json
{
  "status": "ok",
  "version": "1.0.0",
  "timestamp": "2026-08-12T10:00:00+00:00"
}
```

### Chat

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Explain FastAPI in one sentence."}'
```

### Quiz

```bash
curl -X POST http://127.0.0.1:8000/quiz \
  -H "Content-Type: application/json" \
  -d '{"topic":"Python","number_of_questions":3}'
```

### Summarise

```bash
curl -X POST http://127.0.0.1:8000/summarise \
  -H "Content-Type: application/json" \
  -d '{"text":"FastAPI is a modern Python framework. It supports type hints and automatic API documentation. It is useful for building APIs.","max_bullets":2}'
```

## ❌ Validation examples

Pydantic rejects invalid data automatically.

Examples:

- `/chat` with an empty message → `422 Unprocessable Entity`
- `/quiz` with `number_of_questions: 21` → `422 Unprocessable Entity`
- `/summarise` with `max_bullets: 11` → `422 Unprocessable Entity`
- Missing required fields → `422 Unprocessable Entity`

## 🧪 Automated tests

Run:

```bash
pytest -q
```

The test suite covers:

- `/health`
- `/chat`
- `/quiz` validation

## 🖥️ Manual Swagger tests

Open:

```text
http://127.0.0.1:8000/docs
```

Recommended manual checks:

1. `POST /chat` → valid request:
   `{"message":"Hello FastAPI"}`
2. `POST /quiz` → invalid request:
   `{"topic":"Python","number_of_questions":21}`

Swagger should display a successful response for the valid request and HTTP `422` for the invalid request.

## 🧠 Why this architecture?

- **Routers** keep endpoint code separated by feature.
- **Pydantic models** keep validation and API contracts explicit.
- **Response models** guarantee structured JSON.
- **Tests** provide a safety net before adding real AI integrations.
- **Placeholder logic** avoids API keys and rate limits during the fundamentals stage.

## 🔌 Future AI integration

The `/chat`, `/quiz`, and `/summarise` route functions can later call an AI service layer. Keep API keys in environment variables and never commit secrets to Git.

## 📚 Useful references

- FastAPI: https://fastapi.tiangolo.com/
- Pydantic: https://docs.pydantic.dev/
- pytest: https://docs.pytest.org/
- HTTPX: https://www.python-httpx.org/
