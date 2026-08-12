# 🧪 API Test Report

## Project

**Backend Fundamentals with FastAPI**

## Test environment

- Python: 3.10+
- FastAPI
- Pydantic v2
- pytest
- httpx
- Swagger UI

## Endpoint coverage

| Endpoint | Method | Test | Expected result |
|---|---|---|---|
| `/health` | GET | Valid request | `200`, status/version/timestamp |
| `/chat` | POST | Valid message | `200`, structured `answer` |
| `/quiz` | POST | Valid topic + question count | `200`, list of questions |
| `/quiz` | POST | 21 questions | `422`, validation error |
| `/summarise` | POST | Valid text + max bullets | `200`, summary list |

## Manual Swagger UI tests

### Test 1 — Valid `/chat`

Request:

```json
{
  "message": "Hello FastAPI"
}
```

Expected:

- HTTP `200`
- JSON contains `answer`
- JSON contains `metadata`
- `metadata.ai_model_called` is `false`

### Test 2 — Invalid `/quiz`

Request:

```json
{
  "topic": "Python",
  "number_of_questions": 21
}
```

Expected:

- HTTP `422 Unprocessable Entity`
- Pydantic validation error
- The error identifies `number_of_questions` as exceeding its maximum of 20

## Automated tests

Run:

```bash
pytest -q
```

Expected coverage:

- Health endpoint returns required fields.
- Chat endpoint returns a structured response.
- Quiz endpoint rejects values above the configured maximum.

## Validation rules

### Chat

- `message`: 1–2000 characters

### Quiz

- `topic`: 2–100 characters
- `number_of_questions`: 1–20

### Summarise

- `text`: 10–10000 characters
- `max_bullets`: 1–10

## Final expected result

All valid requests should return structured JSON with HTTP `200`.

Invalid request bodies should return HTTP `422` and a Pydantic validation error.

The `/health` endpoint never calls the AI model.
