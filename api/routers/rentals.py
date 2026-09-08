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


# =========================================================
# Schemas (Pydantic)
# =========================================================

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
    """Schema صغير مخصص فقط لإجراء الإرجاع - حقل واحد لأن هذا كل
    ما يحتاجه return_rental فعليًا، بخلاف Create/Update الكاملين.
    """

    return_date: str


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_completed_rentals():
    """الإيجارات المكتملة فقط (return_date ليس NULL)."""

    return get_all_rentals()


@router.get("/active")
def list_active_rentals():
    """الإيجارات النشطة فقط (return_date هو NULL).

    ملاحظة تصميم: لاحظي أن هذا المسار /rentals/active يجب أن
    يُعرَّف قبل /rentals/{rental_id} في الكود (كما هو مرتب هنا) -
    وإلا فإن FastAPI ستُطابق "active" على أنها rental_id وتحاول
    تحويلها لرقم صحيح فتفشل. ترتيب تعريف المسارات مهم.
    """

    return get_active_rentals()


@router.get("/search")
def search_rentals_endpoint(title: str):

    return search_rentals(title)


@router.get("/{rental_id}")
def get_rental(rental_id: int):

    rental = get_rental_by_id(rental_id)

    if rental is None:
        raise HTTPException(
            status_code=404,
            detail="Rental not found"
        )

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

    # تنبّهي هنا: add_rental تُرجع إما False (فشل) أو رقم lastrowid
    # الفعلي عند النجاح. لكن ماذا لو كان lastrowid يساوي صفرًا؟ في
    # الممارسة العملية هذا لن يحدث (SQLite تبدأ الترقيم من 1)، لكنها
    # نقطة يستحق الانتباه إليها: "if not result" تفشل بشكل خاطئ لو
    # كانت القيمة 0 تحديدًا. استخدمي "is False" هنا تحديدًا للدقة.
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
        raise HTTPException(
            status_code=404,
            detail="Rental not found"
        )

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
        raise HTTPException(
            status_code=404,
            detail="Rental not found"
        )

    delete_rental(rental_id)

    return {"message": "Rental deleted successfully"}


# =========================================================
# Action Endpoint (ليس CRUD قياسيًا)
# =========================================================
# لاحظي الفرق عن كل ما سبق: هذا ليس "تعديل بيانات" عامًا (PUT)
# بل تنفيذ إجراء محدد المعنى - "إرجاع هذا الإيجار". الاصطلاح
# الشائع لهذا النوع: POST على مسار فرعي يصف الفعل بوضوح
# (verb) تحت مسار المورد نفسه: /rentals/{id}/return

@router.post("/{rental_id}/return")
def return_rental_endpoint(rental_id: int, payload: RentalReturn, current_user: str = Depends(get_current_user)):

    existing = get_rental_by_id(rental_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Rental not found"
        )

    success = return_rental(rental_id, payload.return_date)

    if not success:
        # بما أن السجل موجود (تحققنا أعلاه)، False هنا تعني تحديدًا
        # أن هذا الإيجار مُرجَع بالفعل من قبل - تعارض حالة كلاسيكي.
        raise HTTPException(
            status_code=409,
            detail="This rental has already been returned."
        )

    return {"message": "Rental returned successfully"}
