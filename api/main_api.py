from fastapi import FastAPI

from models.database import initialize_database
from . import auth
from .routers import authors, books, publishers, employees, customers, purchases, rentals, sales, damaged


app = FastAPI(title="Library Management API")


@app.on_event("startup")
def on_startup():
    initialize_database()


# تركيب كل جزء على التطبيق الرئيسي. بهذا السطر وحده، كل نقاط
# الاتصال المُعرَّفة في authors.router تصبح جزءًا فعليًا من الـ API
# (بنفس مسارات /authors السابقة تمامًا - لا شيء تغيّر من منظور
# من يستخدم الـ API، التغيير في التنظيم الداخلي فقط).
app.include_router(auth.router)
app.include_router(authors.router)
app.include_router(books.router)
app.include_router(publishers.router)
app.include_router(employees.router)
app.include_router(customers.router)
app.include_router(purchases.router)
app.include_router(rentals.router)
app.include_router(sales.router)
app.include_router(damaged.router)
