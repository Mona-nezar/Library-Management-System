from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.sales import (
    add_sale,
    get_all_sales,
    get_sale_by_id,
    update_sale,
    delete_sale,
    search_sales
)


router = APIRouter(prefix="/sales", tags=["Sales"])


# =========================================================
# Schemas (Pydantic)
# =========================================================

class SaleCreate(BaseModel):

    book_name: str
    employee_name: str
    customer_name: str
    sold_price: float
    sale_date: str
    quantity: int


class SaleUpdate(BaseModel):

    book_name: str
    employee_name: str
    customer_name: str
    sold_price: float
    sale_date: str
    quantity: int


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_sales():

    return get_all_sales()


@router.get("/search")
def search_sales_endpoint(title: str):

    return search_sales(title)


@router.get("/{sale_id}")
def get_sale(sale_id: int):

    sale = get_sale_by_id(sale_id)

    if sale is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    return sale


@router.post("", status_code=201)
def create_sale(sale: SaleCreate, current_user: str = Depends(get_current_user)):
    """إضافة عملية بيع.

    add_sale لا تُطلق أي استثناء إطلاقًا - كل أسباب الفشل (اسم كتاب/
    موظف/عميل غير موجود، كمية <= 0، أو مخزون غير كافٍ) تُرجع False
    فقط دون تمييز بينها. لذا رسالة الخطأ هنا عامة بالضرورة - هذا
    قيد حقيقي في تصميم طبقة models الحالية، وليس تقصيرًا في كود
    الـ API.
    """

    success = add_sale(
        sale.book_name,
        sale.employee_name,
        sale.customer_name,
        sale.sold_price,
        sale.sale_date,
        sale.quantity
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail="Sale failed: check that the book/employee/customer names exist, quantity is positive, and stock is sufficient."
        )

    return {
        "book_name": sale.book_name,
        "employee_name": sale.employee_name,
        "customer_name": sale.customer_name,
        "sold_price": sale.sold_price,
        "sale_date": sale.sale_date,
        "quantity": sale.quantity
    }


@router.put("/{sale_id}")
def edit_sale(sale_id: int, sale: SaleUpdate, current_user: str = Depends(get_current_user)):

    existing = get_sale_by_id(sale_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    success = update_sale(
        sale_id,
        sale.book_name,
        sale.employee_name,
        sale.customer_name,
        sale.sold_price,
        sale.sale_date,
        sale.quantity
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail="Update failed: check that the book/employee/customer names exist, quantity is positive, and stock is sufficient."
        )

    return {
        "id": sale_id,
        "book_name": sale.book_name,
        "employee_name": sale.employee_name,
        "customer_name": sale.customer_name,
        "sold_price": sale.sold_price,
        "sale_date": sale.sale_date,
        "quantity": sale.quantity
    }


@router.delete("/{sale_id}")
def remove_sale(sale_id: int, current_user: str = Depends(get_current_user)):

    existing = get_sale_by_id(sale_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    delete_sale(sale_id)

    return {"message": "Sale deleted successfully"}
