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


# =========================================================
# Schemas (Pydantic)
# =========================================================
# تذكير: models/purchases.py يستقبل المعرّفات (IDs) مباشرة، وليس
# الأسماء كما في book.py أو sales.py - كل وحدة معاملات هنا لها
# تصميم مختلف قليلاً بحسب من كتبها سابقًا في مشروعك، لذا راجعي
# توقيع الدالة دائمًا قبل بناء الـ Schema، لا تفترضي نمطًا موحدًا.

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


# =========================================================
# Endpoints
# =========================================================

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
    """إضافة عملية شراء. add_purchase لا تتحقق بنفسها من وجود
    book_id/publisher_id/employee_id - قاعدة البيانات نفسها (عبر
    قيود Foreign Key) هي من ترفض المعرّف غير الموجود بخطأ
    IntegrityError، ونحن نلتقطه هنا ونحوّله لرسالة مفهومة.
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
    """تعديل عملية شراء.

    update_purchase تُرجع False تحديدًا عندما لا يكفي مخزون الكتاب
    القديم للتراجع عن الكمية القديمة (مثلًا: جزء منها بيع بالفعل).
    بما أننا تحققنا من وجود السجل أعلاه، False هنا تعني هذا السيناريو
    تحديدًا - لذا 409 (تعارض مع الحالة الحالية) هي الكود الأنسب،
    وليس 400.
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
