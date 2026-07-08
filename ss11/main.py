from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, Request
from sqlalchemy.orm import Session
import models, crud, schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)
app = FastAPI()
def res(code, msg, err, data, path):
    return {
        "statusCode": code,
        "message": msg,
        "error": err,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

@app.post("/parking-slots")
def create(slot: schemas.ParkingSlotCreate, request: Request, db: Session = Depends(get_db)):
    data = crud.create_slot(db, slot)
    if not data:
        raise HTTPException(400, "Slot code already exists")
    return res(201, "Thêm vị trí đỗ xe thành công", None, data, request.url.path)
@app.get("/parking-slots")
def get_all(request: Request, db: Session = Depends(get_db)):
    return res(200, "Danh sách vị trí đỗ xe", None, crud.get_slots(db), request.url.path)
@app.get("/parking-slots/{slot_id}")
def get_one(slot_id: int, request: Request, db: Session = Depends(get_db)):
    data = crud.get_slot(db, slot_id)
    if not data:
        raise HTTPException(404, "Parking slot not found")
    return res(200, "Lấy thông tin thành công", None, data, request.url.path)