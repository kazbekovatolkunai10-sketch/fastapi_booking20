from decimal import Decimal
from sqlalchemy import Date, DateTime, Text, String, Integer, ForeignKey, Enum, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from booking_site.database.db import Base
from enum import Enum as PyEnum
from datetime import date, datetime
from typing import Optional, List

class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(52), nullable=False)
    country_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)

    cities: Mapped[List['City']] = relationship('City', back_populates='country', cascade='all, delete-orphan')
    hotels: Mapped[List['Hotel']] = relationship('Hotel', back_populates='country', cascade='all, delete-orphan')

    def __str__(self):
        return self.country_name


class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'


class UserProfile(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(50))
    username: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    user_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    password: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, nullable=False)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    bookings: Mapped[List['Booking']] = relationship('Booking', back_populates='user', cascade='all, delete-orphan')
    reviews: Mapped[List['Review']] = relationship('Review', back_populates='user', cascade='all, delete-orphan')
    token_user: Mapped[List['RefreshToken']] = relationship(back_populates='token_user')

    def __str__(self):
        return f'{self.first_name},  {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    token: Mapped[str] = mapped_column(String)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    token_user: Mapped[UserProfile] = relationship(back_populates='token_user')

    def __repr__(self):
        return f'{self.id}'


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(50), nullable=False)
    city_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))

    country: Mapped[Country] = relationship('Country', back_populates='cities')
    hotels: Mapped[List['Hotel']] = relationship('Hotel', back_populates='city', cascade='all, delete-orphan')

    def __str__(self):
        return self.city_name


class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    service_name: Mapped[str] = mapped_column(String(50), nullable=False)

    hotels: Mapped[List['Hotel']] = relationship('Hotel', back_populates='service', cascade='all, delete-orphan')

    def __str__(self):
        return self.service_name


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(64), nullable=False)
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    hotel_stars: Mapped[int] = mapped_column(Integer, nullable=True)
    street: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    postal_index: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    service_id: Mapped[int] = mapped_column(ForeignKey('service.id'))

    country: Mapped[Country] = relationship('Country', back_populates='hotels')
    city: Mapped[City] = relationship('City', back_populates='hotels')
    service: Mapped[Service] = relationship('Service', back_populates='hotels')
    owner: Mapped[UserProfile] = relationship('UserProfile')

    hotel_images: Mapped[List['HotelImage']] = relationship('HotelImage', back_populates='hotel', cascade='all, delete-orphan')
    rooms: Mapped[List['Room']] = relationship('Room', back_populates='hotel', cascade='all, delete-orphan')
    bookings: Mapped[List['Booking']] = relationship('Booking', back_populates='hotel', cascade='all, delete-orphan')
    reviews: Mapped[List['Review']] = relationship('Review', back_populates='hotel', cascade='all, delete-orphan')

    def __str__(self):
        return self.hotel_name


class HotelImage(Base):
    __tablename__ = 'hotel_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel_image: Mapped[str] = mapped_column(String, nullable=False)

    hotel: Mapped[Hotel] = relationship('Hotel', back_populates='hotel_images')

    def __str__(self):
        return f'{self.hotel.hotel_name}'


class TypeRoom(str, PyEnum):
    люкс = 'люкс'
    полулюкс = 'полулюкс'
    эконом = 'эконом'
    семейный = 'семейный'
    одноместный = 'одноместный'

class StatusChoices(str, PyEnum):
    занят = 'занят'
    забронирован = 'забронирован'
    свободен = 'свободен'

class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_number: Mapped[int] = mapped_column(Integer, nullable=False)
    room_type: Mapped[TypeRoom] = mapped_column(Enum(TypeRoom))
    room_status: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices))
    price: Mapped[Decimal] = mapped_column(Numeric(10,2))
    room_description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    hotel: Mapped[Hotel] = relationship('Hotel', back_populates='rooms')
    images: Mapped[List['RoomImage']] = relationship('RoomImage', back_populates='room', cascade='all, delete-orphan')
    bookings: Mapped[List['Booking']] = relationship('Booking', back_populates='room')

    def __str__(self):
        return f'{self.hotel.hotel_name} - {self.room_number}'


class RoomImage(Base):
    __tablename__ = 'room_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room_image: Mapped[str] = mapped_column(String, nullable=False)

    room: Mapped[Room] = relationship('Room', back_populates='images')

    def __str__(self):
        return f'{self.room.room_number} - {self.room_image}'


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    hotel: Mapped[Hotel] = relationship('Hotel', back_populates='bookings')
    room: Mapped[Room] = relationship('Room', back_populates='bookings')
    user: Mapped[UserProfile] = relationship('UserProfile', back_populates='bookings')

    def __str__(self):
        return f'{self.user.email}'


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    comment: Mapped[str] = mapped_column(Text, nullable=False)
    stars: Mapped[int] = mapped_column(Integer)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    hotel: Mapped[Hotel] = relationship('Hotel', back_populates='reviews')
    user: Mapped[UserProfile] = relationship('UserProfile', back_populates='reviews')

    def __str__(self):
        return f'{self.user.first_name}'
