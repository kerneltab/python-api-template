# Python API

FastAPI course catalog with a few routes, Pydantic models, and an in-memory store.

## Run

```bash
python3 -m pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open [http://localhost:8000/docs](http://localhost:8000/docs) or forward port `8000`.

```bash
python3 -m pytest
```

## Layout

- `app/models.py` — request and response models
- `app/catalog.py` — in-memory courses
- `app/main.py` — `/health`, `/courses`, waitlist
- `tests/` — API checks

## Try next

Persist the catalog (SQLite is available in this environment) or add a `DELETE` waitlist route.
