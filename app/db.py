from sqlmodel import SQLModel, Session, create_engine
from . import models  # noqa: F401  (makes sure the table class is loaded)

engine = create_engine("sqlite:///jobtrack.db")


def init_db():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
