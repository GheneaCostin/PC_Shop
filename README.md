 PC Shop Management System

A simple database-driven management system built in Python for simulating the operations of a PC shop.
Users can log in as customers or employees, each having distinct permissions and functionalities.

 Features
 Authentication & Roles

Separate login system for customers and employees.

Role-based access control:

Customers: browse products, view details, and place orders.

Employees: manage inventory, update stock, and view sales reports.

 Database Integration

Persistent data storage using SQLite.

Tables for users, products, and transactions.

Safe and efficient data queries using parameterized SQL statements.

🛒 Shop Operations

Product catalog with categories and availability status.

Order creation, updating, and summary tracking.

Automatic price calculations and order logging.

 Technical Design

Modular structure for easier maintenance and testing.

Backend focused; clean logic separation for authentication, product, and order handling.

Built fully in Python, using standard libraries only.

 Tech Stack

Language: Python

Database: SQLite

Paradigm: Object-Oriented Programming

Focus: Backend logic, role-based access, data persistence

Future Improvements

Add a graphical (Tkinter / PyQt) or web interface.

Implement password hashing and user registration.

Include analytics dashboard for sales and inventory trends.
