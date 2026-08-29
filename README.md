# Library Management System

A desktop-based Library Management System built with **Python, Tkinter, and SQLite**.

This application is designed to help library staff manage books, authors, publishers, customers, sales, purchases, rentals, and other library operations through a simple desktop interface.

## Features

* 📚 **Book Management**

  * Add, edit, delete, and search for books
  * Assign authors and publishers
  * Store book prices and descriptions

* ✍️ **Author Management**

  * Add, edit, and delete authors
  * Store author nationality

* 🏢 **Publisher Management**

  * Manage publisher information

* 👥 **Customer Management**

  * Store and manage customer information

* 💰 **Sales Management**

  * Record book sales
  * Automatically connect sales with the corresponding book and customer

* 📦 **Purchase Management**

  * Record books purchased by the library

* 🔄 **Rental Management**

  * Manage book rental operations

* 🗄️ **SQLite Database**

  * Local database for storing application data
  * Relational connections between books, authors, publishers, customers, and transactions

* 🖥️ **Desktop Application**

  * Built with Tkinter and ttk
  * Clean and consistent user interface

## Technologies

* **Python**
* **Tkinter / ttk**
* **SQLite**
* **Git & GitHub**

## Project Structure

```text
Library_Management_System/
│
├── main.py
├── database.py
├── models/
│   ├── books.py
│   ├── authors.py
│   ├── publishers.py
│   ├── customers.py
│   └── ...
│
├── views/
│   ├── books_view.py
│   ├── authors_view.py
│   ├── publishers_view.py
│   ├── customers_view.py
│   └── ...
│
├── data/
│   └── library.db
│
└── README.md
```

## Database

The application uses **SQLite** as its database engine.

The database stores information related to:

* Books
* Authors
* Publishers
* Customers
* Employees
* Sales
* Purchases
* Rentals
* Damaged books

The application uses database relationships to connect related records instead of requiring users to manually enter database IDs.

## Installation

### Run from Source

Make sure Python is installed, then clone the repository:

```bash
git clone https://github.com/Mona-nezar/Library-Management-System.git
```

Open the project folder:

```bash
cd Library-Management-System
```

Then run:

```bash
python main.py
```

### Windows Installer

A Windows installer is also available for users who want to install the application without setting up the Python development environment.

## Screenshots

### Dashboard

![Dashboard English](screenshots/dashboard-en.png)

![Dashboard Arabic](screenshots/dashboard-ar.png)

### Books

![Books](screenshots/books.png)

### Purchases

![Purchases](screenshots/purchases.png)

### Rentals

![Rentals](screenshots/rentals.png)

### Sales

![Sales](screenshots/sales.png)

### Add Book Confirmation

![Add Book Success](screenshots/add-book-success.png)

## Project Goals

This project was created as a practical desktop application to apply concepts learned in:

* Python programming
* Object-oriented programming
* GUI development
* Database design
* SQL
* CRUD operations
* Data relationships
* Git and GitHub

## Future Improvements

Possible future improvements include:

* Advanced reporting and statistics
* Improved search and filtering
* Database backup and restore
* Additional user and employee management features
* More advanced transaction management

## Author

**Mona Nezar**

This project was developed as a practical software development project using Python and SQLite.
