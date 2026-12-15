from fastapi import Depends, FastAPI
from sqlmodel import Session, select

from .db import get_session, init_db
from .models import Application

init_db()
app = FastAPI()


@app.get("/")
def home():
    return {"message": "JobTrack AI is running"}


@app.post("/applications")
def create_application(item: Application, session: Session = Depends(get_session)):
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@app.get("/applications")
def list_applications(session: Session = Depends(get_session)):
    return session.exec(select(Application)).all()
