import sqlite3
from typing import Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from models.book import (
    add_book,
    get_all_books,
    get_book_by_id,
    update_book,
    delete_book,
    search_books
)


router = APIRouter(prefix="/books", tags=["Books"])


# =========================================================
# Schemas (Pydantic)
# =========================================================
# تذكير مهم: models/book.py لا يستقبل author_id/publisher_id بل
# author_name/publisher_name كنصوص، ويبحث عن المعرّفات بنفسه
# داخليًا (عبر _resolve_author_and_publisher). لذا الحقول هنا
# تطابق هذا التصميم تمامًا - وليس تصميمًا اخترناه نحن من الصفر.

class BookCreate(BaseModel):
    """شكل البيانات المطلوبة لإنشاء كتاب جديد (POST)."""

    title: str
    author_name: str
    publisher_name: str
    sale_price: float
    about: Optional[str] = None


class BookUpdate(BaseModel):
    """شكل البيانات المطلوبة لتعديل كتاب موجود (PUT)."""

    title: str
    author_name: str
    publisher_name: str
    sale_price: float
    about: Optional[str] = None


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_books():
    """إرجاع كل الكتب مع اسم المؤلف والناشر والكمية."""

    return get_all_books()


@router.get("/search")
def search_books_endpoint(title: str):
    """البحث عن كتب بالعنوان."""

    return search_books(title)


@router.get("/{book_id}")
def get_book(book_id: int):
    """إرجاع كتاب واحد بمعرّفه."""

    book = get_book_by_id(book_id)

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book


@router.post("", status_code=201)
def create_book(book: BookCreate):
    """إنشاء كتاب جديد.

    add_book في طبقة models تُطلق ValueError في حالتين: المؤلف أو
    الناشر غير موجود بالاسم المُرسَل، أو وجود كتاب آخر بنفس العنوان
    تمامًا (بسبب الفهرس الفريد idx_books_title). كلا الحالتين هنا
    تُترجمان إلى كود 400 - "طلب غير صالح" لأن السبب في البيانات
    المُرسَلة نفسها، وليس تعارضًا مع سجل آخر مرتبط كما في الحذف.
    """

    try:
        new_id = add_book(
            book.title,
            book.author_name,
            book.publisher_name,
            book.sale_price,
            book.about or ""
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return {
        "id": new_id,
        "title": book.title,
        "author_name": book.author_name,
        "publisher_name": book.publisher_name,
        "sale_price": book.sale_price,
        "about": book.about
    }


@router.put("/{book_id}")
def edit_book(book_id: int, book: BookUpdate):
    """تعديل كتاب موجود. نفس منطق ValueError الموجود في create_book."""

    existing = get_book_by_id(book_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    try:
        update_book(
            book_id,
            book.title,
            book.author_name,
            book.publisher_name,
            book.sale_price,
            book.about or ""
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return {
        "id": book_id,
        "title": book.title,
        "author_name": book.author_name,
        "publisher_name": book.publisher_name,
        "sale_price": book.sale_price,
        "about": book.about
    }


@router.delete("/{book_id}")
def remove_book(book_id: int):
    """حذف كتاب. نفس منطق الحماية من حذف سجل مرتبط (409) الذي
    بنيناه في books_view.py لمنع تحطم البرنامج عند حذف كتاب له
    سجلات في المبيعات/المشتريات/الإيجارات/التوالف.
    """

    existing = get_book_by_id(book_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    try:
        delete_book(book_id)

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="This book cannot be deleted because it is linked to existing records (sales, purchases, rentals, or damage reports)."
        )

    return {"message": "Book deleted successfully"}
