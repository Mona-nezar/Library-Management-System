from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.damaged import (
    add_damage,
    get_all_damaged,
    get_damage_by_id,
    update_damage,
    delete_damage,
    search_damaged
)


router = APIRouter(prefix="/damaged", tags=["Damaged"])


# =========================================================
# Schemas (Pydantic)
# =========================================================

class DamagedCreate(BaseModel):

    book_name: str
    employee_name: str
    damage_date: str
    cause_damage: str
    quantity: int


class DamagedUpdate(BaseModel):

    book_name: str
    employee_name: str
    damage_date: str
    cause_damage: str
    quantity: int


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_damaged():

    return get_all_damaged()


@router.get("/search")
def search_damaged_endpoint(title: str):

    return search_damaged(title)


@router.get("/{damage_id}")
def get_damage(damage_id: int):

    damage = get_damage_by_id(damage_id)

    if damage is None:
        raise HTTPException(
            status_code=404,
            detail="Damage record not found"
        )

    return damage


@router.post("", status_code=201)
def create_damage(damage: DamagedCreate, current_user: str = Depends(get_current_user)):

    success = add_damage(
        damage.book_name,
        damage.employee_name,
        damage.damage_date,
        damage.cause_damage,
        damage.quantity
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail="Failed: check that the book/employee names exist and stock is sufficient."
        )

    return {
        "book_name": damage.book_name,
        "employee_name": damage.employee_name,
        "damage_date": damage.damage_date,
        "cause_damage": damage.cause_damage,
        "quantity": damage.quantity
    }


@router.put("/{damage_id}")
def edit_damage(damage_id: int, damage: DamagedUpdate, current_user: str = Depends(get_current_user)):

    existing = get_damage_by_id(damage_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Damage record not found"
        )

    success = update_damage(
        damage_id,
        damage.book_name,
        damage.employee_name,
        damage.damage_date,
        damage.cause_damage,
        damage.quantity
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail="Update failed: check that the book/employee names exist and stock is sufficient."
        )

    return {
        "id": damage_id,
        "book_name": damage.book_name,
        "employee_name": damage.employee_name,
        "damage_date": damage.damage_date,
        "cause_damage": damage.cause_damage,
        "quantity": damage.quantity
    }


@router.delete("/{damage_id}")
def remove_damage(damage_id: int, current_user: str = Depends(get_current_user)):

    existing = get_damage_by_id(damage_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Damage record not found"
        )

    delete_damage(damage_id)

    return {"message": "Damage record deleted successfully"}
