from typing import Optional

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.rentals import (
    add_rental,
    get_all_rentals,
    get_active_rentals,
    get_rental_by_id,
    return_rental,
    update_rental,
    delete_rental,
    search_rentals
)


router = APIRouter(prefix="/rentals", tags=["Rentals"])


class RentalCreate(BaseModel):

    book_name: str
    employee_name: str
    customer_name: str
    borrow_date: str
    due_date: str
    borrow_price: float
    quantity: int


class RentalUpdate(BaseModel):

    book_name: str
    employee_name: str
    customer_name: str
    borrow_date: str
    due_date: str
    borrow_price: float
    quantity: int


class RentalReturn(BaseModel):
    return_date: str


@router.get("")
def list_completed_rentals():
    return get_all_rentals()


# Must be defined before /{rental_id}, or FastAPI would try to parse
# "active" as a rental_id.
@router.get("/active")
def list_active_rentals():
    return get_active_rentals()


@router.get("/search")
def search_rentals_endpoint(title: str):
    return search_rentals(title)


@router.get("/{rental_id}")
def get_rental(rental_id: int):
    rental = get_rental_by_id(rental_id)

    if rental is None:
        raise HTTPException(status_code=404, detail="Rental not found")

    return rental


@router.post("", status_code=201)
def create_rental(rental: RentalCreate, current_user: str = Depends(get_current_user)):
    result = add_rental(
        rental.book_name,
        rental.employee_name,
        rental.customer_name,
        rental.borrow_date,
        rental.due_date,
        rental.borrow_price,
        rental.quantity
    )

    # add_rental returns False on failure or the new row's id on
    # success; "is False" avoids misfiring if that id were ever 0.
    if result is False:
        raise HTTPException(
            status_code=400,
            detail="Rental failed: check that the book/employee/customer names exist, quantity is positive, and stock is sufficient."
        )

    return {
        "id": result,
        "book_name": rental.book_name,
        "employee_name": rental.employee_name,
        "customer_name": rental.customer_name,
        "borrow_date": rental.borrow_date,
        "due_date": rental.due_date,
        "borrow_price": rental.borrow_price,
        "quantity": rental.quantity
    }


@router.put("/{rental_id}")
def edit_rental(rental_id: int, rental: RentalUpdate, current_user: str = Depends(get_current_user)):
    existing = get_rental_by_id(rental_id)

    if existing is None:
        raise HTTPException(status_code=404, detail="Rental not found")

    success = update_rental(
        rental_id,
        rental.book_name,
        rental.employee_name,
        rental.customer_name,
        rental.borrow_date,
        rental.due_date,
        rental.borrow_price,
        rental.quantity
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail="Update failed: check that the book/employee/customer names exist, quantity is positive, and stock is sufficient."
        )

    return {
        "id": rental_id,
        "book_name": rental.book_name,
        "employee_name": rental.employee_name,
        "customer_name": rental.customer_name,
        "borrow_date": rental.borrow_date,
        "due_date": rental.due_date,
        "borrow_price": rental.borrow_price,
        "quantity": rental.quantity
    }


@router.delete("/{rental_id}")
def remove_rental(rental_id: int, current_user: str = Depends(get_current_user)):
    existing = get_rental_by_id(rental_id)

    if existing is None:
        raise HTTPException(status_code=404, detail="Rental not found")

    delete_rental(rental_id)

    return {"message": "Rental deleted successfully"}


@router.post("/{rental_id}/return")
def return_rental_endpoint(rental_id: int, payload: RentalReturn, current_user: str = Depends(get_current_user)):
    existing = get_rental_by_id(rental_id)

    if existing is None:
        raise HTTPException(status_code=404, detail="Rental not found")

    success = return_rental(rental_id, payload.return_date)

    if not success:
        raise HTTPException(status_code=409, detail="This rental has already been returned.")

    return {"message": "Rental returned successfully"}
