from decimal import Decimal
from pydantic import BaseModel, EmailStr
from datetime import date, datetime
from typing import Optional
from .models import TypeRoom, RoleChoices, StatusChoices


class CountryInputSchema(BaseModel):
    country_name: str
    country_image: str


class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: str


class UserProfileInputSchema(BaseModel):
    username: str
    age: int
    first_name: str
    last_name: str
    user_image: str
    country: str
    email: EmailStr
    password: str
    role: RoleChoices
    phone_number: Optional[str]
    created_date: date

class UserProfileLoginSchema(BaseModel):
    user_name: str
    password: str

class UserProfileOutSchema(BaseModel):
    id: int
    username: str
    age: int
    first_name: str
    last_name: str
    user_image: str
    country: str
    role: RoleChoices
    email: EmailStr
    password: str
    phone_number: Optional[str]
    created_date: date


class RefreshTokenSchema(BaseModel):
    id: int
    user_id: int
    token: str
    created_date: datetime


class CityInputSchema(BaseModel):
    city_name: str
    city_image: str
    country_id: int


class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: int


class ServiceInputSchema(BaseModel):
    service_image: str
    service_name: str


class ServiceOutSchema(BaseModel):
    id: int
    service_image: str
    service_name: str


class HotelInputSchema(BaseModel):
    hotel_name: str
    city_id: int
    country_id: int
    hotel_stars: int
    street: str
    postal_index: int
    description: str
    owner: str


class HotelOutSchema(BaseModel):
    id:int
    hotel_name: str
    city_id: int
    country_id: int
    hotel_stars: int
    street: str
    postal_index: int
    description: str
    owner: str


class HotelImageInputSchema(BaseModel):
    hotel_id: int
    hotel_image: str

class HotelImageOutSchema(BaseModel):
    id: int
    hotel_id: int
    hotel_image: str


class RoomInputSchema(BaseModel):
    hotel_id: int
    room_number: int
    room_type: TypeRoom
    room_status: StatusChoices
    price: Decimal
    room_description: str


class RoomOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_number: int
    room_type: TypeRoom
    room_status: StatusChoices
    price: Decimal
    room_description: str


class RoomImageInputSchema(BaseModel):
    room_id: int
    room_image: str

class RoomImageOutSchema(BaseModel):
    id: int
    room_id: int
    room_image: str


class BookingInputSchema(BaseModel):
    hotel_id: int
    room_id: int
    user_id: int
    check_out: date
    check_in: date
    created_date: datetime


class BookingOutSchema(BaseModel):
    id: int
    hotel_id: int
    room_id: int
    user_id: int
    check_out: date
    check_in: date
    created_date: datetime


class ReviewInputSchema(BaseModel):
    hotel_id: int
    user_id: int
    comment: str
    stars: int
    created_date: datetime


class ReviewOutSchema(BaseModel):
    id: int
    hotel_id: int
    user_id: int
    comment: str
    stars: int
    created_date: datetime


