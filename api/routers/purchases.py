import sqlite3

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.purchases import (
    add_purchase,
    get_all_purchases,
    get_purchase_by_id,
    update_purchase,
    delete_purchase,
    search_purchases
)


router = APIRouter(prefix="/purchases", tags=["Purchases"])


class PurchaseCreate(BaseModel):

    book_id: int
    publisher_id: int
    employee_id: int
    quantity: int
    purchase_date: str
    purchase_price: float


class PurchaseUpdate(BaseModel):

    book_id: int
    publisher_id: int
    employee_id: int
    quantity: int
    purchase_date: str
    purchase_price: float


@router.get("")
def list_purchases():

    return get_all_purchases()


@router.get("/search")
def search_purchases_endpoint(title: str):

    return search_purchases(title)


@router.get("/{purchase_id}")
def get_purchase(purchase_id: int):

    purchase = get_purchase_by_id(purchase_id)

    if purchase is None:
        raise HTTPException(
            status_code=404,
            detail="Purchase not found"
        )

    return purchase


@router.post("", status_code=201)
def create_purchase(purchase: PurchaseCreate, current_user: str = Depends(get_current_user)):
    """add_purchase relies on foreign key constraints to reject an
    invalid book_id/publisher_id/employee_id, raised as IntegrityError.
    """

    try:
        new_id = add_purchase(
            purchase.book_id,
            purchase.publisher_id,
            purchase.employee_id,
            purchase.quantity,
            purchase.purchase_date,
            purchase.purchase_price
        )

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Invalid book_id, publisher_id, or employee_id."
        )

    return {
        "id": new_id,
        "book_id": purchase.book_id,
        "publisher_id": purchase.publisher_id,
        "employee_id": purchase.employee_id,
        "quantity": purchase.quantity,
        "purchase_date": purchase.purchase_date,
        "purchase_price": purchase.purchase_price
    }


@router.put("/{purchase_id}")
def edit_purchase(purchase_id: int, purchase: PurchaseUpdate, current_user: str = Depends(get_current_user)):
    """update_purchase returns False when current stock is not enough
    to reverse the old quantity (e.g. part of it was already sold).
    """

    existing = get_purchase_by_id(purchase_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Purchase not found"
        )

    try:
        success = update_purchase(
            purchase_id,
            purchase.book_id,
            purchase.publisher_id,
            purchase.employee_id,
            purchase.quantity,
            purchase.purchase_date,
            purchase.purchase_price
        )

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Invalid book_id, publisher_id, or employee_id."
        )

    if not success:
        raise HTTPException(
            status_code=409,
            detail="Cannot update: reversing the old quantity would leave stock negative."
        )

    return {
        "id": purchase_id,
        "book_id": purchase.book_id,
        "publisher_id": purchase.publisher_id,
        "employee_id": purchase.employee_id,
        "quantity": purchase.quantity,
        "purchase_date": purchase.purchase_date,
        "purchase_price": purchase.purchase_price
    }


@router.delete("/{purchase_id}")
def remove_purchase(purchase_id: int, current_user: str = Depends(get_current_user)):

    existing = get_purchase_by_id(purchase_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Purchase not found"
        )

    success = delete_purchase(purchase_id)

    if not success:
        raise HTTPException(
            status_code=409,
            detail="Cannot delete: current stock is not enough to reverse this purchase."
        )

    return {"message": "Purchase deleted successfully"}
