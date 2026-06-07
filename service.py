from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_reviews(
    request: Request,
    db: Session,
):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJyb3NldHN0ZXNoQGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogImY2MzYxNTBiYTFlODRiNjQ5NDZhN2IzOGViZDg5MDcyIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMTQiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogInJvc2VUcmVudGluZWxsYSIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc4MTQyMTM3MCwgImV4cGlyeV90aW1lIjogMTc4MTQyMTM3MH3JEskpjWfgbOLlTQHfgyi29i_hvjlHNXKgFAOC07vMdPGyY__OcipYFsXERjAql_jLq0LWqP0GoJcTXJSyUBUD",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_bce348a1e1a14e34bf8da748db660e1b",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_restaurants(
    request: Request,
    db: Session,
):

    query = db.query(models.Restaurants)

    restaurants_all = query.all()
    restaurants_all = (
        [new_data.to_dict() for new_data in restaurants_all]
        if restaurants_all
        else restaurants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_all": restaurants_all},
    }
    return res


async def get_restaurants_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    restaurants_one = query.first()

    restaurants_one = (
        (
            restaurants_one.to_dict()
            if hasattr(restaurants_one, "to_dict")
            else vars(restaurants_one)
        )
        if restaurants_one
        else restaurants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_one": restaurants_one},
    }
    return res


async def post_restaurants(
    request: Request,
    db: Session,
    raw_data: schemas.PostRestaurants,
):
    owner_id: Union[int, float] = raw_data.owner_id
    name: str = raw_data.name
    description: str = raw_data.description
    cuisine_type: str = raw_data.cuisine_type
    address: str = raw_data.address
    city: str = raw_data.city
    price_range: Union[int, float] = raw_data.price_range
    cover_photo_url: str = raw_data.cover_photo_url
    operating_hours: str = raw_data.operating_hours
    average_rating: float = raw_data.average_rating
    total_reviews: Union[int, float] = raw_data.total_reviews
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "city": city,
        "name": name,
        "address": address,
        "owner_id": owner_id,
        "description": description,
        "price_range": price_range,
        "cuisine_type": cuisine_type,
        "created_at_dt": created_at_dt,
        "total_reviews": total_reviews,
        "updated_at_dt": updated_at_dt,
        "average_rating": average_rating,
        "cover_photo_url": cover_photo_url,
        "operating_hours": operating_hours,
    }
    new_restaurants = models.Restaurants(**record_to_be_added)
    db.add(new_restaurants)
    db.commit()
    db.refresh(new_restaurants)
    restaurants_inserted_record = new_restaurants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_inserted_record": restaurants_inserted_record},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """4_pCyIAZK1_87wyvdjDJi5XqRO9mj4IbLz1nagC-fDE="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """4_pCyIAZK1_87wyvdjDJi5XqRO9mj4IbLz1nagC-fDE="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_notifications(
    request: Request,
    db: Session,
):

    query = db.query(models.Notifications)

    notifications_all = query.all()
    notifications_all = (
        [new_data.to_dict() for new_data in notifications_all]
        if notifications_all
        else notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_all": notifications_all},
    }
    return res


async def get_reservations(
    request: Request,
    db: Session,
):

    query = db.query(models.Reservations)

    reservations_all = query.all()
    reservations_all = (
        [new_data.to_dict() for new_data in reservations_all]
        if reservations_all
        else reservations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_all": reservations_all},
    }
    return res


async def get_reservations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    reservations_one = query.first()

    reservations_one = (
        (
            reservations_one.to_dict()
            if hasattr(reservations_one, "to_dict")
            else vars(reservations_one)
        )
        if reservations_one
        else reservations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_one": reservations_one},
    }
    return res


async def post_reservations(
    request: Request,
    db: Session,
    raw_data: schemas.PostReservations,
):
    user_id: Union[int, float] = raw_data.user_id
    restaurant_id: Union[int, float] = raw_data.restaurant_id
    table_id: Union[int, float] = raw_data.table_id
    reservation_dt: str = convert_to_datetime(raw_data.reservation_dt)
    party_size: Union[int, float] = raw_data.party_size
    special_requests: str = raw_data.special_requests
    status: str = raw_data.status
    reference_code: str = raw_data.reference_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "table_id": table_id,
        "party_size": party_size,
        "created_at_dt": created_at_dt,
        "restaurant_id": restaurant_id,
        "updated_at_dt": updated_at_dt,
        "reference_code": reference_code,
        "reservation_dt": reservation_dt,
        "special_requests": special_requests,
    }
    new_reservations = models.Reservations(**record_to_be_added)
    db.add(new_reservations)
    db.commit()
    db.refresh(new_reservations)
    reservations_inserted_record = new_reservations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_inserted_record": reservations_inserted_record},
    }
    return res


async def get_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    phone: str = raw_data.phone
    dietary_preferences: str = raw_data.dietary_preferences
    seating_preferences: str = raw_data.seating_preferences
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "user_id": user_id,
        "updated_at_dt": updated_at_dt,
        "dietary_preferences": dietary_preferences,
        "seating_preferences": seating_preferences,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    phone: str = raw_data.phone
    dietary_preferences: str = raw_data.dietary_preferences
    seating_preferences: str = raw_data.seating_preferences
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "phone": phone,
            "user_id": user_id,
            "updated_at_dt": updated_at_dt,
            "dietary_preferences": dietary_preferences,
            "seating_preferences": seating_preferences,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def put_reservations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReservationsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    restaurant_id: Union[int, float] = raw_data.restaurant_id
    table_id: Union[int, float] = raw_data.table_id
    reservation_dt: str = convert_to_datetime(raw_data.reservation_dt)
    party_size: Union[int, float] = raw_data.party_size
    special_requests: str = raw_data.special_requests
    status: str = raw_data.status
    reference_code: str = raw_data.reference_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))
    reservations_edited_record = query.first()

    if reservations_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "table_id": table_id,
            "party_size": party_size,
            "created_at_dt": created_at_dt,
            "restaurant_id": restaurant_id,
            "updated_at_dt": updated_at_dt,
            "reference_code": reference_code,
            "reservation_dt": reservation_dt,
            "special_requests": special_requests,
        }.items():
            setattr(reservations_edited_record, key, value)

        db.commit()

        db.refresh(reservations_edited_record)

        reservations_edited_record = (
            reservations_edited_record.to_dict()
            if hasattr(reservations_edited_record, "to_dict")
            else vars(reservations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_edited_record": reservations_edited_record},
    }
    return res


async def delete_reservations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reservations)
    query = query.filter(and_(models.Reservations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reservations_deleted = record_to_delete.to_dict()
    else:
        reservations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reservations_deleted": reservations_deleted},
    }
    return res


async def put_restaurants_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRestaurantsId,
):
    id: str = raw_data.id
    owner_id: Union[int, float] = raw_data.owner_id
    name: str = raw_data.name
    description: str = raw_data.description
    cuisine_type: str = raw_data.cuisine_type
    address: str = raw_data.address
    city: str = raw_data.city
    price_range: Union[int, float] = raw_data.price_range
    cover_photo_url: str = raw_data.cover_photo_url
    operating_hours: str = raw_data.operating_hours
    average_rating: float = raw_data.average_rating
    total_reviews: Union[int, float] = raw_data.total_reviews
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))
    restaurants_edited_record = query.first()

    if restaurants_edited_record:
        for key, value in {
            "id": id,
            "city": city,
            "name": name,
            "address": address,
            "owner_id": owner_id,
            "description": description,
            "price_range": price_range,
            "cuisine_type": cuisine_type,
            "created_at_dt": created_at_dt,
            "total_reviews": total_reviews,
            "updated_at_dt": updated_at_dt,
            "average_rating": average_rating,
            "cover_photo_url": cover_photo_url,
            "operating_hours": operating_hours,
        }.items():
            setattr(restaurants_edited_record, key, value)

        db.commit()

        db.refresh(restaurants_edited_record)

        restaurants_edited_record = (
            restaurants_edited_record.to_dict()
            if hasattr(restaurants_edited_record, "to_dict")
            else vars(restaurants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_edited_record": restaurants_edited_record},
    }
    return res


async def delete_restaurants_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Restaurants)
    query = query.filter(and_(models.Restaurants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        restaurants_deleted = record_to_delete.to_dict()
    else:
        restaurants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"restaurants_deleted": restaurants_deleted},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_notifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    notifications_one = query.first()

    notifications_one = (
        (
            notifications_one.to_dict()
            if hasattr(notifications_one, "to_dict")
            else vars(notifications_one)
        )
        if notifications_one
        else notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_one": notifications_one},
    }
    return res


async def post_notifications(
    request: Request,
    db: Session,
    raw_data: schemas.PostNotifications,
):
    user_id: Union[int, float] = raw_data.user_id
    reservation_id: Union[int, float] = raw_data.reservation_id
    type: str = raw_data.type
    channel: str = raw_data.channel
    is_sent: Union[int, float] = raw_data.is_sent
    sent_at_dt: str = convert_to_datetime(raw_data.sent_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "channel": channel,
        "is_sent": is_sent,
        "user_id": user_id,
        "sent_at_dt": sent_at_dt,
        "created_at_dt": created_at_dt,
        "reservation_id": reservation_id,
    }
    new_notifications = models.Notifications(**record_to_be_added)
    db.add(new_notifications)
    db.commit()
    db.refresh(new_notifications)
    notifications_inserted_record = new_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_inserted_record": notifications_inserted_record},
    }
    return res


async def put_notifications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNotificationsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    reservation_id: Union[int, float] = raw_data.reservation_id
    type: str = raw_data.type
    channel: str = raw_data.channel
    is_sent: Union[int, float] = raw_data.is_sent
    sent_at_dt: str = convert_to_datetime(raw_data.sent_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))
    notifications_edited_record = query.first()

    if notifications_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "channel": channel,
            "is_sent": is_sent,
            "user_id": user_id,
            "sent_at_dt": sent_at_dt,
            "created_at_dt": created_at_dt,
            "reservation_id": reservation_id,
        }.items():
            setattr(notifications_edited_record, key, value)

        db.commit()

        db.refresh(notifications_edited_record)

        notifications_edited_record = (
            notifications_edited_record.to_dict()
            if hasattr(notifications_edited_record, "to_dict")
            else vars(notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_edited_record": notifications_edited_record},
    }
    return res


async def delete_notifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notifications_deleted = record_to_delete.to_dict()
    else:
        notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_deleted": notifications_deleted},
    }
    return res


async def get_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostReviews,
):
    user_id: Union[int, float] = raw_data.user_id
    restaurant_id: Union[int, float] = raw_data.restaurant_id
    reservation_id: Union[int, float] = raw_data.reservation_id
    food_rating: Union[int, float] = raw_data.food_rating
    service_rating: Union[int, float] = raw_data.service_rating
    ambiance_rating: Union[int, float] = raw_data.ambiance_rating
    overall_rating: Union[int, float] = raw_data.overall_rating
    comment: str = raw_data.comment
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "comment": comment,
        "user_id": user_id,
        "food_rating": food_rating,
        "created_at_dt": created_at_dt,
        "restaurant_id": restaurant_id,
        "overall_rating": overall_rating,
        "reservation_id": reservation_id,
        "service_rating": service_rating,
        "ambiance_rating": ambiance_rating,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReviewsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    restaurant_id: Union[int, float] = raw_data.restaurant_id
    reservation_id: Union[int, float] = raw_data.reservation_id
    food_rating: Union[int, float] = raw_data.food_rating
    service_rating: Union[int, float] = raw_data.service_rating
    ambiance_rating: Union[int, float] = raw_data.ambiance_rating
    overall_rating: Union[int, float] = raw_data.overall_rating
    comment: str = raw_data.comment
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "comment": comment,
            "user_id": user_id,
            "food_rating": food_rating,
            "created_at_dt": created_at_dt,
            "restaurant_id": restaurant_id,
            "overall_rating": overall_rating,
            "reservation_id": reservation_id,
            "service_rating": service_rating,
            "ambiance_rating": ambiance_rating,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()

        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_table_configurations(
    request: Request,
    db: Session,
):

    query = db.query(models.TableConfigurations)

    table_configurations_all = query.all()
    table_configurations_all = (
        [new_data.to_dict() for new_data in table_configurations_all]
        if table_configurations_all
        else table_configurations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_configurations_all": table_configurations_all},
    }
    return res


async def get_table_configurations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.TableConfigurations)
    query = query.filter(and_(models.TableConfigurations.id == id))

    table_configurations_one = query.first()

    table_configurations_one = (
        (
            table_configurations_one.to_dict()
            if hasattr(table_configurations_one, "to_dict")
            else vars(table_configurations_one)
        )
        if table_configurations_one
        else table_configurations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_configurations_one": table_configurations_one},
    }
    return res


async def post_table_configurations(
    request: Request,
    db: Session,
    raw_data: schemas.PostTableConfigurations,
):
    restaurant_id: Union[int, float] = raw_data.restaurant_id
    table_label: str = raw_data.table_label
    capacity: Union[int, float] = raw_data.capacity
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "capacity": capacity,
        "is_active": is_active,
        "table_label": table_label,
        "created_at_dt": created_at_dt,
        "restaurant_id": restaurant_id,
    }
    new_table_configurations = models.TableConfigurations(**record_to_be_added)
    db.add(new_table_configurations)
    db.commit()
    db.refresh(new_table_configurations)
    table_configurations_inserted_record = new_table_configurations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "table_configurations_inserted_record": table_configurations_inserted_record
        },
    }
    return res


async def put_table_configurations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTableConfigurationsId,
):
    id: str = raw_data.id
    restaurant_id: Union[int, float] = raw_data.restaurant_id
    table_label: str = raw_data.table_label
    capacity: Union[int, float] = raw_data.capacity
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.TableConfigurations)
    query = query.filter(and_(models.TableConfigurations.id == id))
    table_configurations_edited_record = query.first()

    if table_configurations_edited_record:
        for key, value in {
            "id": id,
            "capacity": capacity,
            "is_active": is_active,
            "table_label": table_label,
            "created_at_dt": created_at_dt,
            "restaurant_id": restaurant_id,
        }.items():
            setattr(table_configurations_edited_record, key, value)

        db.commit()

        db.refresh(table_configurations_edited_record)

        table_configurations_edited_record = (
            table_configurations_edited_record.to_dict()
            if hasattr(table_configurations_edited_record, "to_dict")
            else vars(table_configurations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "table_configurations_edited_record": table_configurations_edited_record
        },
    }
    return res


async def delete_table_configurations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.TableConfigurations)
    query = query.filter(and_(models.TableConfigurations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        table_configurations_deleted = record_to_delete.to_dict()
    else:
        table_configurations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"table_configurations_deleted": table_configurations_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """4_pCyIAZK1_87wyvdjDJi5XqRO9mj4IbLz1nagC-fDE=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
