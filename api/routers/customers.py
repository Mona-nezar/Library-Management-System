import sqlite3

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.customers import (
    add_customer,
    get_all_customers,
    get_customer_by_id,
    update_customer,
    delete_customer,
    search_customers
)


router = APIRouter(prefix="/customers", tags=["Customers"])


# =========================================================
# Schemas (Pydantic)
# =========================================================

class CustomerCreate(BaseModel):

    name: str
    phone_number: str
    email: str
    address: str


class CustomerUpdate(BaseModel):

    name: str
    phone_number: str
    email: str
    address: str


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_customers():

    return get_all_customers()


@router.get("/search")
def search_customers_endpoint(name: str):

    return search_customers(name)


@router.get("/{customer_id}")
def get_customer(customer_id: int):

    customer = get_customer_by_id(customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


@router.post("", status_code=201)
def create_customer(customer: CustomerCreate, current_user: str = Depends(get_current_user)):

    # تنبيه: رتّبي المعاملات هنا تمامًا كما هي معرَّفة في
    # add_customer داخل models/customers.py - لاحظي أن الترتيب هناك
    # (name, phone_number, email, address) قد لا يطابق ترتيب
    # الحقول في Schema أعلاه حرفيًا، فتأكدي بنفسك من التطابق.
    new_id = add_customer(
        customer.name,
        customer.phone_number,
        customer.email,
        customer.address
    )

    return {
        "id": new_id,
        "name": customer.name,
        "phone_number": customer.phone_number,
        "email": customer.email,
        "address": customer.address
    }


@router.put("/{customer_id}")
def edit_customer(customer_id: int, customer: CustomerUpdate, current_user: str = Depends(get_current_user)):

    existing = get_customer_by_id(customer_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    update_customer(
        customer_id,
        customer.name,
        customer.phone_number,
        customer.email,
        customer.address
    )

    return {
        "id": customer_id,
        "name": customer.name,
        "phone_number": customer.phone_number,
        "email": customer.email,
        "address": customer.address
    }


@router.delete("/{customer_id}")
def remove_customer(customer_id: int, current_user: str = Depends(get_current_user)):

    existing = get_customer_by_id(customer_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    try:
        delete_customer(customer_id)

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="This customer cannot be deleted because they are linked to existing records (sales or rentals)."
        )

    return {"message": "Customer deleted successfully"}
