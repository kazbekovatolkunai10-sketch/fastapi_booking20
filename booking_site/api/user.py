from booking_site.database.models import UserProfile
from booking_site.database.schema import UserProfileOutSchema, UserProfileInputSchema
from booking_site.database.db import SessionLocal
from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, Depends
from typing import List


user_router = APIRouter(prefix='/user', tags=['UserProfile CRUD'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_router.get('/', response_model=List[UserProfileOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()


@user_router.get('/{user_id}', response_model=UserProfileOutSchema)
async def detail_user(user_id: int,
                          db: Session = Depends(get_db)):
    user = db.query(UserProfile).filter(UserProfile.id==user_id).first()

    if not user:
        raise HTTPException(detail='Мындай профиль жок', status_code=400)
    return user


@user_router.put('/{user_id}', response_model=dict)
async def update_user(user_id: int,
                            user: UserProfileInputSchema,
                            db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(detail='Мындай профиль жок', status_code=400)


    db.commit()
    db.refresh(user_db)
    return {'message': 'профиль озгорулду'}


@user_router.delete('/{user_id}', response_model=dict)
async def delete_category(user_id: int,
                          db: Session = Depends(get_db)):
    user_db = db.query(UserProfile).filter(UserProfile.id == user_id).first()

    if not user_db:
        raise HTTPException(detail='Мындай профиль жок', status_code=400)


    db.delete(user_db)
    db.commit()
    return {'message': 'Профиль удалить болду'}