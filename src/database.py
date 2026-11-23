from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine, URL

from src.config import Settings, load_settings


def get_engine(settings: Settings) -> Engine:

    database_url = URL.create(
        drivername="postgresql+psycopg",
        username=settings.db_user,
        password=settings.db_password,
        host=settings.db_host,
        port=settings.db_port,
        database=settings.db_name
    )

    engine = create_engine(
        database_url,
        hide_parameters=True,
    )

    return engine


def test_connection(engine: Engine):
    query = text("""
        SELECT
            current_database() AS database_name,
            current_user AS database_user
    """)

    with engine.connect() as connection:
        result = connection.execute(query).mappings().one()

        print("PostgreSQL connection is successful")
        print(f"Database: {result['database_name']}")


if __name__ == "__main__":
    settings = load_settings()
    engine = get_engine(settings=settings)

    try:
        test_connection(engine=engine)
    finally:
        engine.dispose()