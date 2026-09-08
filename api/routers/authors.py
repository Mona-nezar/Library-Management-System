import sqlite3
from typing import Optional

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.authors import (
    add_author,
    get_all_authors,
    get_author_by_id,
    update_author,
    delete_author,
    search_authors
)


# router يحل هنا محل app - كل ما يخص المؤلفين فقط يُعرَّف عليه.
# prefix="/authors" يعني: لا حاجة لكتابة "/authors" في بداية كل
# مسار بالأسفل، فهي تُضاف تلقائيًا عند التركيب في main_api.py.
# tags=["Authors"] لا يؤثر على عمل الكود إطلاقًا - فقط يُنظّم
# صفحة /docs بتجميع هذه النقاط تحت عنوان "Authors".
router = APIRouter(prefix="/authors", tags=["Authors"])


# =========================================================
# Schemas (Pydantic)
# =========================================================

class AuthorCreate(BaseModel):
    """شكل البيانات المطلوبة لإنشاء مؤلف جديد (POST)."""

    name: str
    nationality: str
    about: Optional[str] = None


class AuthorUpdate(BaseModel):
    """شكل البيانات المطلوبة لتعديل مؤلف موجود (PUT)."""

    name: str
    nationality: str
    about: Optional[str] = None


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_authors():
    """إرجاع كل المؤلفين. يقابل show_authors_table() سابقًا."""

    return get_all_authors()


@router.get("/search")
def search_authors_endpoint(name: str):
    """البحث عن مؤلفين بالاسم."""

    return search_authors(name)


@router.get("/{author_id}")
def get_author(author_id: int):
    """إرجاع مؤلف واحد بمعرّفه."""

    author = get_author_by_id(author_id)

    if author is None:
        raise HTTPException(
            status_code=404,
            detail="Author not found"
        )

    return author


@router.post("", status_code=201)
def create_author(author: AuthorCreate, current_user: str = Depends(get_current_user)):
    """إنشاء مؤلف جديد.

    current_user: str = Depends(get_current_user) - هذا المعامل هو
    كل ما يلزم لحماية أي نقطة اتصال. لا نستخدم قيمته هنا فعليًا (لا
    نحتاج معرفة *من* أضاف المؤلف بعد)، لكن مجرد وجوده كافٍ لإجبار
    FastAPI على التحقق من Token صالح قبل تنفيذ أي سطر أدناه.
    """

    new_id = add_author(
        author.name,
        author.nationality,
        author.about or ""
    )

    return {
        "id": new_id,
        "name": author.name,
        "nationality": author.nationality,
        "about": author.about
    }


@router.put("/{author_id}")
def edit_author(author_id: int, author: AuthorUpdate, current_user: str = Depends(get_current_user)):
    """تعديل مؤلف موجود. محمي بنفس طريقة create_author أعلاه."""

    existing = get_author_by_id(author_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Author not found"
        )

    update_author(
        author_id,
        author.name,
        author.nationality,
        author.about or ""
    )

    return {
        "id": author_id,
        "name": author.name,
        "nationality": author.nationality,
        "about": author.about
    }


@router.delete("/{author_id}")
def remove_author(author_id: int, current_user: str = Depends(get_current_user)):
    """حذف مؤلف. محمي بنفس طريقة create_author أعلاه.

    لاحظي: GET (list_authors, search, get_author) تركناها بلا حماية
    عمدًا - قرار شائع أن تكون القراءة عامة والتعديل محميًا فقط، لكنه
    قرار وليس قاعدة ثابتة. لو أردتِ حماية القراءة أيضًا لاحقًا، نفس
    السطر current_user: str = Depends(get_current_user) يُضاف بنفس
    الطريقة تمامًا لأي دالة GET.
    """

    existing = get_author_by_id(author_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Author not found"
        )

    try:
        delete_author(author_id)

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="This author cannot be deleted because they are linked to existing books."
        )

    return {"message": "Author deleted successfully"}
