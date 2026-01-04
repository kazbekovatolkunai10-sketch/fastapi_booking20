from booking_site.database.models import (UserProfile, City, Country, RefreshToken, Service,
                                          Hotel, HotelImage, Room, RoomImage, Booking, Review)
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CityAdmin(ModelView, model=City):
    column_list = [City.city_name]

class CountryAdmin(ModelView, model=Country):
    column_list = [Country.country_name]

class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.service_name]

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.token]

class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.hotel_name]

class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.hotel_image]

class RoomAdmin(ModelView, model=Room):
    column_list = [Room.room_number]

class RoomImageAdmin(ModelView, model=RoomImage):
    column_list = [RoomImage.room_image]

class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.user]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.user]