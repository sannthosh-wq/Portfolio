from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from database import engine


def check_database() -> None:
    try:
        with engine.connect() as connection:
            version = connection.execute(text("SELECT version()")).scalar_one()
        print("Database connection successful.")
        print(version)
    except OperationalError as exc:
        print("Database connection failed.")
        print("Check DATABASE_URL in backend/.env.")
        print("Example: postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/santweb")
        print(f"Driver error: {exc.orig}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    check_database()
