from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Notifications(BaseModel):
    user_id: int
    reservation_id: Optional[Union[int, float]]=None
    type: str
    channel: str
    is_sent: Optional[Union[int, float]]=None
    sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: int
    reservation_id: Optional[Union[int, float]]=None
    type: str
    channel: str
    is_sent: Optional[Union[int, float]]=None
    sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    name: Optional[str]=None
    phone: Optional[str]=None
    dietary_preferences: Optional[str]=None
    seating_preferences: Optional[str]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    name: Optional[str]=None
    phone: Optional[str]=None
    dietary_preferences: Optional[str]=None
    seating_preferences: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reservations(BaseModel):
    user_id: int
    restaurant_id: int
    table_id: Optional[Union[int, float]]=None
    reservation_dt: Any
    party_size: int
    special_requests: Optional[str]=None
    status: Optional[str]=None
    reference_code: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadReservations(BaseModel):
    user_id: int
    restaurant_id: int
    table_id: Optional[Union[int, float]]=None
    reservation_dt: Any
    party_size: int
    special_requests: Optional[str]=None
    status: Optional[str]=None
    reference_code: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Restaurants(BaseModel):
    owner_id: int
    name: str
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    price_range: Optional[Union[int, float]]=None
    cover_photo_url: Optional[str]=None
    operating_hours: Optional[str]=None
    average_rating: Optional[float]=None
    total_reviews: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadRestaurants(BaseModel):
    owner_id: int
    name: str
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    price_range: Optional[Union[int, float]]=None
    cover_photo_url: Optional[str]=None
    operating_hours: Optional[str]=None
    average_rating: Optional[float]=None
    total_reviews: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: int
    restaurant_id: int
    reservation_id: int
    food_rating: Optional[Union[int, float]]=None
    service_rating: Optional[Union[int, float]]=None
    ambiance_rating: Optional[Union[int, float]]=None
    overall_rating: int
    comment: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: int
    restaurant_id: int
    reservation_id: int
    food_rating: Optional[Union[int, float]]=None
    service_rating: Optional[Union[int, float]]=None
    ambiance_rating: Optional[Union[int, float]]=None
    overall_rating: int
    comment: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TableConfigurations(BaseModel):
    restaurant_id: int
    table_label: str
    capacity: int
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTableConfigurations(BaseModel):
    restaurant_id: int
    table_label: str
    capacity: int
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRestaurants(BaseModel):
    owner_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    price_range: Optional[Union[int, float]]=None
    cover_photo_url: Optional[str]=None
    operating_hours: Optional[str]=None
    average_rating: Optional[Any]=None
    total_reviews: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostReservations(BaseModel):
    user_id: int = Field(...)
    restaurant_id: int = Field(...)
    table_id: Optional[int]=None
    reservation_dt: str = Field(..., max_length=100)
    party_size: int = Field(...)
    special_requests: Optional[str]=None
    status: Optional[str]=None
    reference_code: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: int = Field(...)
    name: Optional[str]=None
    phone: Optional[str]=None
    dietary_preferences: Optional[str]=None
    seating_preferences: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: Optional[str]=None
    phone: Optional[str]=None
    dietary_preferences: Optional[str]=None
    seating_preferences: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReservationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    restaurant_id: Union[int, float] = Field(...)
    table_id: Optional[Union[int, float]]=None
    reservation_dt: str = Field(..., max_length=100)
    party_size: Union[int, float] = Field(...)
    special_requests: Optional[str]=None
    status: Optional[str]=None
    reference_code: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRestaurantsId(BaseModel):
    id: str = Field(..., max_length=100)
    owner_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    cuisine_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    price_range: Optional[Union[int, float]]=None
    cover_photo_url: Optional[str]=None
    operating_hours: Optional[str]=None
    average_rating: Optional[Any]=None
    total_reviews: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Union[int, float] = Field(...)
    reservation_id: Optional[Union[int, float]]=None
    type: str = Field(..., max_length=50)
    channel: str = Field(..., max_length=20)
    is_sent: Optional[Union[int, float]]=None
    sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    reservation_id: Optional[Union[int, float]]=None
    type: str = Field(..., max_length=50)
    channel: str = Field(..., max_length=20)
    is_sent: Optional[Union[int, float]]=None
    sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Union[int, float] = Field(...)
    restaurant_id: Union[int, float] = Field(...)
    reservation_id: Union[int, float] = Field(...)
    food_rating: Optional[Union[int, float]]=None
    service_rating: Optional[Union[int, float]]=None
    ambiance_rating: Optional[Union[int, float]]=None
    overall_rating: Union[int, float] = Field(...)
    comment: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    restaurant_id: Union[int, float] = Field(...)
    reservation_id: Union[int, float] = Field(...)
    food_rating: Optional[Union[int, float]]=None
    service_rating: Optional[Union[int, float]]=None
    ambiance_rating: Optional[Union[int, float]]=None
    overall_rating: Union[int, float] = Field(...)
    comment: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTableConfigurations(BaseModel):
    restaurant_id: Union[int, float] = Field(...)
    table_label: str = Field(..., max_length=50)
    capacity: Union[int, float] = Field(...)
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTableConfigurationsId(BaseModel):
    id: str = Field(..., max_length=100)
    restaurant_id: Union[int, float] = Field(...)
    table_label: str = Field(..., max_length=50)
    capacity: Union[int, float] = Field(...)
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for get_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReservationsIdQueryParams(BaseModel):
    """Query parameter validation for get_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReservationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reservations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTableConfigurationsIdQueryParams(BaseModel):
    """Query parameter validation for get_table_configurations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTableConfigurationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_table_configurations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
