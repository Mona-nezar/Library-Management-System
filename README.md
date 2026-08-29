# Library Management System

A desktop-based **Library Management System** built with **Python, Tkinter, and SQLite**.

The application is designed to help library staff manage books, authors, publishers, customers, sales, purchases, rentals, and other library operations through a simple desktop interface.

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

* 💰 **Sales Management**

  * Record book sales
  * Connect sales with the corresponding books and customers

* 📦 **Purchase Management**

  * Record books purchased by the library

* 🔄 **Rental Management**

  * Manage book rental operations

* 🗄️ **SQLite Database**

  * Store application data locally
  * Maintain relationships between books, authors, publishers, customers, and transactions

* 🌐 **Multilingual Interface**

  * Supports English and Arabic

* 🖥️ **Desktop Application**

  * Built with Tkinter and ttk
  * Consistent and user-friendly interface

## Technologies

* Python
* Tkinter / ttk
* SQLite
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

### Add Book Confirmation

![Add Book Success](screenshots/add-book-success.png)

## Project Structure

```text
Library-Management-System/
│
├── assets/
├── models/
├── views/
├── main.py
├── styles.py
├── translations.py
├── settings.json
├── Library.spec
├── Library_Setup.iss
├── .gitignore
├── README.md
└── screenshots/
```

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

The application uses relationships between database tables so that users can work with meaningful information instead of manually entering database IDs.

## Installation

### Run from Source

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

A Windows installer is also provided for users who want to install and run the application without setting up the Python development environment.

## Project Goals

This project was developed as a practical application to apply concepts in:

* Python programming
* Object-oriented programming
* GUI development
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
* Additional employee management features
* More advanced transaction management

## Author

**Mona Nezar**

A practical desktop application developed using Python, Tkinter, and SQLite.
