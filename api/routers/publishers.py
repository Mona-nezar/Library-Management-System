import sqlite3
from typing import Optional

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.publishers import (
    add_publisher,
    get_all_publishers,
    get_publisher_by_id,
    update_publisher,
    delete_publisher,
    search_publishers
)


router = APIRouter(prefix="/publishers", tags=["Publishers"])


# =========================================================
# Schemas (Pydantic)
# =========================================================

class PublisherCreate(BaseModel):

    name: str
    email: str
    phone_number: str
    address: str


class PublisherUpdate(BaseModel):

    name: str
    email: str
    phone_number: str
    address: str


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_publishers():

    return get_all_publishers()


@router.get("/search")
def search_publishers_endpoint(name: str):

    return search_publishers(name)


@router.get("/{publisher_id}")
def get_publisher(publisher_id: int):

    publisher = get_publisher_by_id(publisher_id)

    if publisher is None:
        raise HTTPException(
            status_code=404,
            detail="Publisher not found"
        )

    return publisher


@router.post("", status_code=201)
def create_publisher(publisher: PublisherCreate, current_user: str = Depends(get_current_user)):

    new_id = add_publisher(
        publisher.name,
        publisher.email,
        publisher.phone_number,
        publisher.address
    )

    return {
        "id": new_id,
        "name": publisher.name,
        "email": publisher.email,
        "phone_number": publisher.phone_number,
        "address": publisher.address
    }


@router.put("/{publisher_id}")
def edit_publisher(publisher_id: int, publisher: PublisherUpdate, current_user: str = Depends(get_current_user)):

    existing = get_publisher_by_id(publisher_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Publisher not found"
        )

    # الاسم هنا هو اسم الدالة المستوردة من models.publishers أعلى الملف -
    # وهو مختلف تمامًا عن اسم الدالة التي نحن بداخلها الآن (edit_publisher).
    update_publisher(
        publisher_id,
        publisher.name,
        publisher.email,
        publisher.phone_number,
        publisher.address
    )

    return {
        "id": publisher_id,
        "name": publisher.name,
        "email": publisher.email,
        "phone_number": publisher.phone_number,
        "address": publisher.address
    }


@router.delete("/{publisher_id}")
def remove_publisher(publisher_id: int, current_user: str = Depends(get_current_user)):

    existing = get_publisher_by_id(publisher_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Publisher not found"
        )

    try:
        delete_publisher(publisher_id)

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="This publisher cannot be deleted because they are linked to existing books."
        )

    return {"message": "Publisher deleted successfully"}
