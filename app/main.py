from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Session, select

from .db import get_session, init_db
from .models import Application, ApplicationCreate, ApplicationUpdate

init_db()
app = FastAPI()


@app.get("/")
def home():
    return {"message": "JobTrack AI is running"}


@app.post("/applications")
def create_application(
    data: ApplicationCreate, session: Session = Depends(get_session)
):
    item = Application.model_validate(data)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@app.get("/applications")
def list_applications(session: Session = Depends(get_session)):
    return session.exec(select(Application)).all()


@app.put("/applications/{app_id}")
def update_application(
    app_id: int, data: ApplicationUpdate, session: Session = Depends(get_session)
):
    item = session.get(Application, app_id)
    if not item:
        raise HTTPException(status_code=404, detail="Application not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(item, key, value)
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@app.delete("/applications/{app_id}")
def delete_application(app_id: int, session: Session = Depends(get_session)):
    item = session.get(Application, app_id)
    if not item:
        raise HTTPException(status_code=404, detail="Application not found")
    session.delete(item)
    session.commit()
    return {"ok": True}
