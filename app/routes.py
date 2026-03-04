from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import schemas
from .utils import calculate_distance
from app import crud

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/address")
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    return crud.create_address(db, address)


@router.get("/addresses")
def get_all(db: Session = Depends(get_db)):
    return crud.get_addresses(db)


@router.put("/address/{id}")
def update(id: int, data: schemas.AddressCreate, db: Session = Depends(get_db)):
    result = crud.update_address(db, id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Address not found")
    return result


@router.delete("/address/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    result = crud.delete_address(db, id)
    if not result:
        raise HTTPException(status_code=404, detail="Address not found")
    return {"message": "Deleted successfully"}


@router.get("/nearby")
def get_nearby(lat: float, lon: float, distance: float, db: Session = Depends(get_db)):

    addresses = db.query(models.Address).all()

    result = []

    for addr in addresses:
        d = calculate_distance(lat, lon, addr.latitude, addr.longitude)

        if d <= distance:
            result.append(addr)

    return result