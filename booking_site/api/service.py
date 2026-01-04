from booking_site.database.models import Service
from booking_site.database.schema import ServiceOutSchema, ServiceInputSchema
from booking_site.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List



service_router = APIRouter(prefix='/service', tags=['Service CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@service_router.post('/', response_model=ServiceOutSchema)
async def create_service(service: ServiceInputSchema,
                          db: Session = Depends(get_db)):
    service_db = Service(**service.dict())
    db.add(service_db)
    db.commit()
    db.refresh(service_db)
    return service_db


@service_router.get('/', response_model=List[ServiceOutSchema])
async def list_service(db: Session = Depends(get_db)):
    return db.query(Service).all()


@service_router.get('/{service_id}', response_model=ServiceOutSchema)
async def detail_service(service_id: int,
                          db: Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id==service_id).first()

    if not service:
        raise HTTPException(detail='Мындай сервис жок', status_code=400)
    return Service


@service_router.put('/{service_id}', response_model=dict)
async def update_service(service_id: int,
                          service: ServiceInputSchema,
                          db: Session = Depends(get_db)):
    service = db.query(Service).filter(Service.id == service_id).first()

    if not service:
        raise HTTPException(detail='Мындай сервис жок', status_code=400)

    db.commit()
    db.refresh(service)
    return {'message': 'сервис озгорулду'}


@service_router.delete('/{service_id}', response_model=dict)
async def delete_service(service_id: int,
                          db: Session = Depends(get_db)):
    service_db = db.query(Service).filter(Service.id == service_id).first()

    if not service_db:
        raise HTTPException(detail='Мындай сервис жок', status_code=400)


    db.delete(service_db)
    db.commit()
    return {'message': 'Сервис удалить болду'}