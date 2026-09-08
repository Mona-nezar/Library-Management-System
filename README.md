# Library Management System

A full-stack **Library Management System** built with **Python**: a desktop application (**Tkinter**) and a **REST API** (**FastAPI**), both sharing the same **SQLite** database and business logic layer.

The system helps library staff manage books, authors, publishers, customers, employees, sales, purchases, rentals, and damaged book records — either through a desktop interface or programmatically through a secured API, making it easy to build additional clients (web, mobile) on top of the same backend.

## Features

* 📚 **Book Management**

  * Add, edit, delete, and search for books
  * Assign authors and publishers
  * Store book prices and descriptions

* ✍️ **Author Management**

  * Add, edit, delete, and search for authors
  * Store author nationality

* 🏢 **Publisher Management**

  * Manage publisher information

* 👥 **Customer Management**

  * Manage customer information

* 🧑‍💼 **Employee Management**

  * Add, edit, delete, and search for employees
  * Store job title, contact information, and hire date

* 💰 **Sales Management**

  * Record book sales
  * Connect sales with the corresponding books, employees, and customers

* 📦 **Purchase Management**

  * Record books purchased by the library
  * Automatically update book stock quantities

* 🔄 **Rental Management**

  * Manage book rental operations, including returns
  * Track active and completed rentals

* 🩹 **Damaged Books Management**

  * Record damaged book copies and the reason for the damage
  * Automatically adjust stock quantities accordingly

* 🗄️ **SQLite Database**

  * Store application data locally
  * Maintain relationships between books, authors, publishers, customers, employees, and transactions

* 🌐 **Multilingual Desktop Interface**

  * Supports English and Arabic

* 🖥️ **Desktop Application**

  * Built with Tkinter and ttk
  * Consistent and user-friendly interface

* 🔌 **REST API (FastAPI)**

  * Full CRUD coverage for every module above, organized into modular routers
  * Interactive, auto-generated documentation (Swagger UI at `/docs`)
  * Reuses the exact same business logic and validation rules as the desktop app

* 🔐 **JWT Authentication**

  * All write operations (create/update/delete) require a valid login token
  * Passwords are hashed with `bcrypt`, never stored in plain text
  * Read endpoints remain public, matching typical staff-tool access needs

## Technologies

* Python
* Tkinter / ttk
* SQLite
* FastAPI
* Pydantic
* Uvicorn
* python-jose (JWT)
* passlib / bcrypt
* Git & GitHub
* Inno Setup

## Screenshots

### Dashboard — English

![Dashboard English](screenshots/dashboard-en.png)

### Dashboard — Arabic

![Dashboard Arabic](screenshots/dashboard-ar.png)

### Books

![Books](screenshots/books.png)

### Purchases

![Purchases](screenshots/purchases.png)

### Rentals

![Rentals](screenshots/rentals.png)

### Sales

![Sales](screenshots/sales.png)

### REST API — Interactive Docs

![API Docs](screenshots/api-docs.png)

### REST API — JWT Login

![JWT Authorize](screenshots/jwt-authorize.png)

### REST API — Example Request

![API Request Example](screenshots/api-request-example.png)

## Project Structure

```text
Library-Management-System/
│
├── assets/
├── models/              # Shared business logic & database access (used by both interfaces)
├── views/               # Desktop UI screens (Tkinter)
├── api/                 # REST API
│   ├── main_api.py      # FastAPI app assembly
│   ├── auth.py          # JWT login & token verification
│   └── routers/         # One router per module (authors, books, sales, ...)
├── main.py              # Desktop application entry point
├── create_admin.py      # One-time script to create the first API user
├── styles.py
├── translations.py
├── Library.spec
├── Library_Setup.iss
├── .gitignore
├── README.md
└── screenshots/
```

> Note: `settings.json` (the user's saved language preference) is created automatically the first time the app runs and is intentionally excluded from version control (see `.gitignore`).

## Database

The application uses **SQLite** as its database engine.

The database is designed to manage information related to:

* Books
* Authors
* Publishers
* Customers
* Employees
* Sales
* Purchases
* Rentals
* Damaged books
* Users (API login credentials)

The application uses relationships between database tables so that users can work with meaningful information instead of manually entering database IDs.

## Installation

### Run the Desktop App from Source

Clone the repository:

```bash
git clone https://github.com/Mona-nezar/Library-Management-System.git
```

Open the project directory:

```bash
cd Library-Management-System
```

Then run:

```bash
python main.py
```

### Windows Installer

A Windows installer is also provided for users who want to install and run the desktop application without setting up the Python development environment.

### Run the REST API

Install the additional API dependencies:

```bash
pip install fastapi uvicorn python-jose[cryptography] passlib[bcrypt] python-multipart
```

Create your first login user (one-time step):

```bash
python create_admin.py
```

Start the API server:

```bash
uvicorn api.main_api:app --reload
```

Open the interactive documentation in your browser:

```
http://127.0.0.1:8000/docs
```

Use the **Authorize** button in `/docs` with the credentials created above to access protected (write) endpoints.

## Project Goals

This project was developed as a practical application to apply concepts in:

* Python programming
* Object-oriented programming
* GUI development
* REST API design (FastAPI)
* Authentication & authorization (JWT)
* Database design
* SQL
* CRUD operations
* Database relationships
* Git and GitHub
* Desktop application development

## Future Improvements

Possible future improvements include:

* Advanced reports and statistics
* Improved search and filtering
* Database backup and restore
* More granular role-based permissions (e.g., admin vs. staff scopes, beyond simple login)
* Migrating the API's database to PostgreSQL for production deployment
* More advanced transaction management

## Author

**Mona Nezar**

A backend & desktop developer building practical business applications using Python, Tkinter, FastAPI, and SQLite.
