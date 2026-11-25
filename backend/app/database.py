import os
from pathlib import Path
from sqlalchemy import URL, create_engine, event
from sqlalchemy.orm import Session

BACKEND = Path(__file__).resolve().parents[1]
url = URL.create("sqlite", database=os.environ.get("CAMPUS_DB", str(BACKEND / "campus.db")))
engine = create_engine(url, connect_args={"check_same_thread": False, "timeout": 15})

@event.listens_for(engine, "connect")
def enable_foreign_keys(connection, _):
    connection.execute("PRAGMA foreign_keys=ON")

def database():
    with Session(engine) as session, session.begin():
        yield session
