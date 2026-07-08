from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import models, schemas

def create_slot(db: Session, slot: schemas.ParkingSlotCreate):
    data = models.ParkingSlot(**slot.model_dump())
    try:
        db.add(data)
        db.commit()
        db.refresh(data)
        return data
    except IntegrityError:
        db.rollback()
        return None

def get_slots(db: Session):
    return db.query(models.ParkingSlot).all()

def get_slot(db: Session, slot_id: int):
    return db.query(models.ParkingSlot).filter(models.ParkingSlot.id == slot_id).first()