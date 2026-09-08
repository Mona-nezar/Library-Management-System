import sqlite3
from typing import Optional

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.book import (
    add_book,
    get_all_books,
    get_book_by_id,
    update_book,
    delete_book,
    search_books
)


router = APIRouter(prefix="/books", tags=["Books"])


class BookCreate(BaseModel):
    title: str
    author_name: str
    publisher_name: str
    sale_price: float
    about: Optional[str] = None


class BookUpdate(BaseModel):
    title: str
    author_name: str
    publisher_name: str
    sale_price: float
    about: Optional[str] = None


@router.get("")
def list_books():
    return get_all_books()


@router.get("/search")
def search_books_endpoint(title: str):
    return search_books(title)


@router.get("/{book_id}")
def get_book(book_id: int):
    book = get_book_by_id(book_id)

    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return book


@router.post("", status_code=201)
def create_book(book: BookCreate, current_user: str = Depends(get_current_user)):
    try:
        new_id = add_book(
            book.title,
            book.author_name,
            book.publisher_name,
            book.sale_price,
            book.about or ""
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    return {
        "id": new_id,
        "title": book.title,
        "author_name": book.author_name,
        "publisher_name": book.publisher_name,
        "sale_price": book.sale_price,
        "about": book.about
    }


@router.put("/{book_id}")
def edit_book(book_id: int, book: BookUpdate, current_user: str = Depends(get_current_user)):
    existing = get_book_by_id(book_id)

    if existing is None:
        raise HTTPException(status_code=404, detail="Book not found")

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
        raise HTTPException(status_code=400, detail=str(error))

    return {
        "id": book_id,
        "title": book.title,
        "author_name": book.author_name,
        "publisher_name": book.publisher_name,
        "sale_price": book.sale_price,
        "about": book.about
    }


@router.delete("/{book_id}")
def remove_book(book_id: int, current_user: str = Depends(get_current_user)):
    existing = get_book_by_id(book_id)

    if existing is None:
        raise HTTPException(status_code=404, detail="Book not found")

    try:
        delete_book(book_id)

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="This book cannot be deleted because it is linked to existing records (sales, purchases, rentals, or damage reports)."
        )

    return {"message": "Book deleted successfully"}
