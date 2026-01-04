from booking_site.database.models import Country
from booking_site.database.schema import CountryInputSchema, CountryOutSchema
from booking_site.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List

country_router = APIRouter(prefix='/country', tags=['Country CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@country_router.post('/', response_model=CountryOutSchema)
async def create_country(country: CountryInputSchema,
                         db: Session = Depends(get_db)):
    country_db = Country(**country.dict())
    db.add(country_db)
    db.commit()
    db.refresh(country_db)
    return country_db


@country_router.get('/', response_model=List[CountryOutSchema])
async def list_country(db: Session = Depends(get_db)):
    return db.query(Country).all()


@country_router.get('/{country_id}', response_model=CountryOutSchema)
async def detail_country(country_id: int,
                         db: Session = Depends(get_db)):
    country = db.query(Country).filter(Country.id==country_id).first()

    if not country:
        raise HTTPException(detail='Мындай мамлекет жок', status_code=400)
    return country


@country_router.put('/{country_id}', response_model=dict)
async def update_category(country_id: int,
                          category: CountryInputSchema,
                          db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if not country_db:
        raise HTTPException(detail='Мындай мамлекет жок', status_code=400)

    db.commit()
    db.refresh(country_db)
    return {'message': 'мамлекет озгорулду'}


@country_router.delete('/{country_id}', response_model=dict)
async def delete_category(country_id: int,
                          db: Session = Depends(get_db)):
    country_db = db.query(Country).filter(Country.id == country_id).first()

    if not country_db:
        raise HTTPException(detail='Мындай мамлекет жок', status_code=400)

    db.delete(country_db)
    db.commit()
    return {'message': 'Мамлекет удалить болду'}

