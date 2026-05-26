from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import OperationalError, ProgrammingError

from config import get_settings


def create_database_if_missing() -> None:
    settings = get_settings()
    target_url = make_url(settings.database_url)
    database_name = target_url.database

    if not database_name:
        raise SystemExit("DATABASE_URL must include a database name.")

    admin_url = target_url.set(database="postgres")
    admin_engine = create_engine(admin_url, isolation_level="AUTOCOMMIT")

    try:
        with admin_engine.connect() as connection:
            exists = connection.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :name"),
                {"name": database_name},
            ).scalar()

            if exists:
                print(f'Database "{database_name}" already exists.')
                return

            quoted_name = '"' + database_name.replace('"', '""') + '"'
            connection.execute(text(f"CREATE DATABASE {quoted_name}"))
            print(f'Database "{database_name}" created successfully.')
    except (OperationalError, ProgrammingError) as exc:
        print("Could not create database.")
        print("Check your PostgreSQL username, password, and server status.")
        print(f"Driver error: {getattr(exc, 'orig', exc)}")
        raise SystemExit(1) from exc
    finally:
        admin_engine.dispose()


if __name__ == "__main__":
    create_database_if_missing()
