# SantWeb Backend

FastAPI backend for the SantWeb agency portfolio. It stores contact inquiries, portfolio projects, and admin dashboard data in PostgreSQL.

## Setup

1. Create a PostgreSQL database:

```sql
CREATE DATABASE santweb;
```

2. Create and activate a virtual environment, then install dependencies:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and update `DATABASE_URL` if needed.

Your PostgreSQL password must match the password you set during PostgreSQL installation:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/santweb
```

You can test the connection before starting the API:

```bash
python check_db.py
```

If the database does not exist yet:

```bash
python create_database.py
```

4. Start the API:

```bash
uvicorn main:app --reload
```

The API will run at `http://127.0.0.1:8000`.

## Endpoints

- `GET /health`
- `POST /contact`
- `GET /admin/contacts`
- `GET /projects`
- `POST /projects`
- `PATCH /projects/{project_id}`
- `DELETE /projects/{project_id}`
- `GET /admin/stats`

Interactive docs are available at `http://127.0.0.1:8000/docs`.

## Optional Seed Data

After starting PostgreSQL and installing dependencies:

```bash
python seed.py
```

## SQL Bootstrap

The app creates tables automatically on startup. If you prefer manual SQL, run `schema.sql` against the `santweb` database.
