import sqlite3
from typing import Optional

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from ..auth import get_current_user
from models.employees import (
    add_employee,
    get_all_employees,
    get_employee_by_id,
    update_employee,
    delete_employee,
    search_employees
)


router = APIRouter(prefix="/employees", tags=["Employees"])


# =========================================================
# Schemas (Pydantic)
# =========================================================

class EmployeeCreate(BaseModel):

    name: str
    job_title: str
    phone_number: str
    address: str
    email: str
    # في views/employees_view.py جعلنا حقل تاريخ التوظيف اختياريًا -
    # لذا نطابق نفس القرار هنا بجعله Optional.
    hire_date: Optional[str] = None


class EmployeeUpdate(BaseModel):

    name: str
    job_title: str
    phone_number: str
    address: str
    email: str
    hire_date: Optional[str] = None


# =========================================================
# Endpoints
# =========================================================

@router.get("")
def list_employees():

    return get_all_employees()


@router.get("/search")
def search_employees_endpoint(name: str):

    return search_employees(name)


@router.get("/{employee_id}")
def get_employee(employee_id: int):

    employee = get_employee_by_id(employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


@router.post("", status_code=201)
def create_employee(employee: EmployeeCreate, current_user: str = Depends(get_current_user)):

    new_id = add_employee(
        employee.name,
        employee.job_title,
        employee.phone_number,
        employee.address,
        employee.email,
        employee.hire_date or ""
    )

    return {
        "id": new_id,
        "name": employee.name,
        "job_title": employee.job_title,
        "phone_number": employee.phone_number,
        "address": employee.address,
        "email": employee.email,
        "hire_date": employee.hire_date
    }


@router.put("/{employee_id}")
def edit_employee(employee_id: int, employee: EmployeeUpdate, current_user: str = Depends(get_current_user)):

    existing = get_employee_by_id(employee_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    update_employee(
        employee_id,
        employee.name,
        employee.job_title,
        employee.phone_number,
        employee.address,
        employee.email,
        employee.hire_date or ""
    )

    return {
        "id": employee_id,
        "name": employee.name,
        "job_title": employee.job_title,
        "phone_number": employee.phone_number,
        "address": employee.address,
        "email": employee.email,
        "hire_date": employee.hire_date
    }


@router.delete("/{employee_id}")
def remove_employee(employee_id: int, current_user: str = Depends(get_current_user)):

    existing = get_employee_by_id(employee_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    try:
        delete_employee(employee_id)

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="This employee cannot be deleted because they are linked to existing records (sales, rentals, or damage reports)."
        )

    return {"message": "Employee deleted successfully"}
