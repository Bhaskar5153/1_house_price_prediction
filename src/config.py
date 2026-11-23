import os
from dataclasses import dataclass, field

from pathlib import Path
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
print(f"Root folder is {PROJECT_ROOT}")


@dataclass
class Settings:
    db_host: str
    db_port: int
    db_name: str
    db_table: str
    db_user: str
    db_password: str = field(repr=False)
    db_schema: str
    raw_data_dir: str


def load_settings():
    load_dotenv(dotenv_path=PROJECT_ROOT / ".env", override=False)
    password = os.getenv("DB_PASSWORD")

    if not password:
        raise ValueError("DB password is missing")

    raw_data_dir = Path(os.getenv("RAW_DATA_DIR", "artifcats/raw"))

    return Settings(
        db_host=os.getenv("DB_HOST", "localhost"),
        db_port=os.getenv("DB_PORT", "5432"),
        db_name=os.getenv("DB_NAME"),
        db_schema=os.getenv("DB_SCHEMA"),
        db_table=os.getenv("DB_TABLE"),
        db_user=os.getenv("DB_USER"),
        db_password=password,
        raw_data_dir=raw_data_dir
    )


if __name__ =="__main__":
    settings = load_settings()

    print(settings)





    