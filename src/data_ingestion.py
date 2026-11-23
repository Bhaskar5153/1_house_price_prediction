from pathlib import Path
from uuid import uuid4

import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

from .config import Settings, load_settings
from .database import get_engine


def read_data(engine: Engine, settings: Settings):
    query = text(
        """
        SELECT * FROM public.indian_house_prices
    """
    )

    with engine.connect() as connection:
        df = pd.read_sql(sql=query, con=connection)

    if df.empty:
        raise ValueError("No records found in the database table")
    # print(f"Data loaded successfuly {df.shape} and {df.columns.tolist()}")
    # print(df.head(10))

    return df



if __name__ == "__main__":
    settings = load_settings()
    engine = get_engine(settings=settings)
    read_data(engine=engine, settings=settings)