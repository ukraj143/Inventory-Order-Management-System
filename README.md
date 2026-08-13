# Inventory & Order Management System

A backend REST API application built using **FastAPI, SQLAlchemy, PostgreSQL, Pydantic, JWT Authentication, and Alembic**.

The system provides secure inventory and order management functionality for **Admin, Staff, and Customer** users.

---

## 📌 Project Overview

The Inventory & Order Management System is designed to manage:

* User authentication and authorization
* Products and categories
* Inventory and stock management
* Customer orders
* Payments
* Product reviews and ratings
* Notifications
* Admin, Staff, and Customer dashboards
* Product and profile image uploads

The application follows a clean and scalable backend architecture with role-based access control, database relationships, validation, pagination, filtering, transaction management, and background processing.

---

## 🚀 Technologies Used

| Technology          | Purpose                            |
| ------------------- | ---------------------------------- |
| Python              | Backend programming language       |
| FastAPI             | REST API framework                 |
| SQLAlchemy          | ORM and database interaction       |
| PostgreSQL          | Relational database                |
| Pydantic            | Request/response validation        |
| JWT                 | Authentication                     |
| Alembic             | Database migrations                |
| Uvicorn             | ASGI server                        |
| BackgroundTasks     | Background notification processing |
| Multipart/Form Data | File upload handling               |
| Swagger UI          | API documentation and testing      |

---

## 👥 User Roles

The application supports three roles:

### Admin

Admin users can:

* Manage users
* Manage categories
* Manage products
* Manage inventory
* View and manage orders
* Manage payments
* View dashboards
* Manage system-level operations

### Staff

Staff users can:

* Manage products
* Manage inventory
* View customer orders
* Confirm orders
* Ship orders
* Deliver orders
* View staff dashboard

### Customer

Customers can:

* Register and login
* Manage their profile
* Browse products
* Search and filter products
* Place orders
* View order history
* Cancel eligible orders
* Make payments
* Review purchased products
* View notifications
* View customer dashboard

---

# 📂 Project Structure

```text
Inventory & Order Management System/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── dependencies.py
│   │
│   ├── database/
│   │   ├── database.py
│   │   └── base.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── inventory.py
│   │   ├── order.py
│   │   ├── order_item.py
│   │   ├── payment.py
│   │   ├── review.py
│   │   └── notification.py
│   │
│   ├── schemas/
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── category.py
│   │   ├── product.py
│   │   ├── inventory.py
│   │   ├── order.py
│   │   ├── payment.py
│   │   ├── review.py
│   │   └── notification.py
│   │
│   ├── repositories/
│   │   ├── user_repository.py
│   │   ├── category_repository.py
│   │   ├── product_repository.py
│   │   ├── inventory_repository.py
│   │   ├── order_repository.py
│   │   ├── payment_repository.py
│   │   ├── review_repository.py
│   │   └── notification_repository.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── product_service.py
│   │   ├── inventory_service.py
│   │   ├── order_service.py
│   │   ├── payment_service.py
│   │   ├── review_service.py
│   │   └── notification_service.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── categories.py
│   │   ├── products.py
│   │   ├── inventory.py
│   │   ├── orders.py
│   │   ├── payments.py
│   │   ├── reviews.py
│   │   ├── notifications.py
│   │   └── dashboard.py
│   │
│   ├── utils/
│   │   ├── file_upload.py
│   │   └── validators.py
│   │
│   └── uploads/
│       ├── products/
│       └── profiles/
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── tests/
│
├── .env
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

---

# 🔐 Authentication & Authorization

JWT-based authentication is implemented for securing the APIs.

Authentication flow:

```text
Register
   ↓
Login
   ↓
JWT Access Token
   ↓
Authorization Header
   ↓
Protected API
```

Example:

```text
Authorization: Bearer <access_token>
```

Role-based access control ensures that users can access only the APIs permitted for their role.

---

# 🔑 Authentication APIs

```http
POST /auth/register
POST /auth/login
GET /auth/profile
PUT /auth/profile
PUT /auth/change-password
```

---

# 📦 Product Management

Products contain:

* Product Name
* Description
* Category
* Price
* SKU
* Stock Quantity
* Status
* Product Image

Supported operations:

```http
POST /products
GET /products
GET /products/{id}
PUT /products/{id}
DELETE /products/{id}
```

Product listing supports:

* Pagination
* Search
* Category filtering
* Price filtering
* Status filtering

---

# 🗂️ Category Management

Categories contain:

* Category Name
* Description
* Status

APIs:

```http
POST /categories
GET /categories
GET /categories/{id}
PUT /categories/{id}
DELETE /categories/{id}
```

Duplicate category names are prevented using validation and database-level unique constraints.

---

# 📊 Inventory Management

Inventory management provides:

* Current stock
* Minimum stock level
* Maximum stock level
* Last updated date

APIs:

```http
POST /inventory
GET /inventory
GET /inventory/{product_id}
PUT /inventory/{product_id}
POST /inventory/{product_id}/add-stock
POST /inventory/{product_id}/remove-stock
```

### Inventory Business Rules

* Stock cannot become negative.
* Stock cannot exceed configured maximum stock where applicable.
* Low-stock products can be identified using the minimum stock level.
* Inventory changes are performed through transactional database operations.

---

# 🛒 Order Management

Customers can create orders for available products.

Order information includes:

* Order ID
* Customer
* Order Items
* Quantity
* Total Amount
* Order Date
* Order Status

Order statuses:

```text
Pending
   ↓
Confirmed
   ↓
Shipped
   ↓
Delivered
```

Cancellation is allowed only when the business rules permit it.

APIs:

```http
POST /orders
GET /orders
GET /orders/{id}

PUT /orders/{id}/confirm
PUT /orders/{id}/ship
PUT /orders/{id}/deliver
PUT /orders/{id}/cancel
```

### Order Validation

The system ensures that:

* Product must be active.
* Quantity must be greater than zero.
* Requested quantity must not exceed available stock.
* Backend calculates the order total.
* Stock is reduced after successful order creation.
* Customers cannot order unavailable products.
* Invalid order status transitions are rejected.
* Cancelled orders cannot be delivered.
* Delivered orders cannot be cancelled.

---

# 💳 Payment Management

A basic payment simulation is implemented without integrating any external payment gateway.

Payment details include:

* Payment ID
* Order ID
* Amount
* Payment Method
* Payment Date
* Payment Status

Payment statuses:

```text
Pending
Paid
Failed
Refunded
```

APIs:

```http
POST /payments
GET /payments/{id}
POST /payments/{id}/refund
```

### Payment Rules

* Duplicate payments for the same order are prevented.
* Refund cannot be performed more than once.
* Payment amount is associated with the corresponding order.
* Payment status is validated before refund processing.

---

# ⭐ Product Reviews & Ratings

Customers can review products they have purchased.

Review information:

* Product
* Customer
* Order
* Rating
* Review
* Created Date

Rating range:

```text
1 - 5
```

APIs:

```http
POST /reviews
GET /reviews/product/{product_id}
PUT /reviews/{id}
DELETE /reviews/{id}
```

The system ensures:

* Customer must have purchased the product.
* The related order must be completed/delivered.
* Customer cannot submit duplicate reviews for the same product and order.
* Rating must be between 1 and 5.
* Product average rating can be calculated from customer reviews.

---

# 🔔 Notifications

Notifications are generated for important system events:

* Order created
* Order confirmed
* Order shipped
* Order delivered
* Order cancelled
* Low stock
* Payment completed

Notification processing uses FastAPI background tasks.

APIs:

```http
GET /notifications
PUT /notifications/{id}/read
```

---

# 📈 Dashboards

## Admin Dashboard

```http
GET /dashboard/admin
```

Displays:

* Total Customers
* Total Staff
* Total Products
* Total Categories
* Total Orders
* Pending Orders
* Completed Orders
* Cancelled Orders
* Low Stock Products
* Total Revenue

---

## Staff Dashboard

```http
GET /dashboard/staff
```

Displays:

* Total Products
* Low Stock Products
* Today's Orders
* Pending Orders
* Completed Orders

---

## Customer Dashboard

```http
GET /dashboard/customer
```

Displays:

* Total Orders
* Pending Orders
* Completed Orders
* Cancelled Orders
* Total Amount Spent

---

# 📁 File Upload

The system supports file uploads for:

### Product Images

Allowed for:

* Admin
* Staff

### Profile Images

Allowed for authenticated users.

File validation includes:

* File type validation
* File size validation

Uploaded file information is stored in the database.

---

# 🗄️ Database Design

The application uses PostgreSQL with SQLAlchemy ORM.

Main entities:

```text
Users
Categories
Products
Inventory
Orders
Order Items
Payments
Reviews
Notifications
```

Relationships include:

```text
User
 ├── Orders
 ├── Reviews
 └── Notifications

Category
 └── Products

Product
 ├── Inventory
 ├── Order Items
 └── Reviews

Order
 ├── Order Items
 ├── Payment
 └── Reviews
```

Foreign keys, relationships, unique constraints, and indexes are used to maintain data integrity.

---

# 🔄 Transaction Management

Database transactions are used for critical operations such as:

* Creating orders
* Reducing stock
* Adding stock
* Removing stock
* Payment processing
* Refund processing

Order creation and inventory reduction are handled as a transactional operation to avoid inconsistent stock data.

---

# 🧩 Repository Pattern

The application follows the Repository Pattern.

Repositories are responsible for database operations while service layers contain business logic.

Example:

```text
Router
   ↓
Service
   ↓
Repository
   ↓
SQLAlchemy ORM
   ↓
PostgreSQL
```

This separation improves:

* Maintainability
* Testability
* Code organization
* Scalability

---

# 💉 Dependency Injection

FastAPI dependency injection is used for:

* Database sessions
* Current authenticated user
* JWT authentication
* Role validation
* Authorization checks

This reduces code duplication and provides clean dependency management.

---

# 📄 Pagination, Search & Filtering

List APIs support pagination wherever applicable.

Example:

```text
GET /products?page=1&limit=10
```

Product filtering can include:

```text
GET /products?search=phone
GET /products?category_id=1
GET /products?min_price=100
GET /products?max_price=1000
GET /products?status=active
```

---

# 🛡️ Exception Handling & Validation

The application implements proper exception handling for:

* Invalid credentials
* Unauthorized access
* Forbidden role access
* Resource not found
* Duplicate records
* Invalid input
* Insufficient stock
* Invalid order status transition
* Invalid payment operation
* Invalid review submission
* Invalid file uploads

Pydantic schemas are used to validate request and response data.

---

# 🧰 Installation & Setup

## 1. Clone Repository

```bash
git clone <your-github-repository-url>
cd "Inventory & Order Management System"
```

---

## 2. Create Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment.

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🐘 PostgreSQL Setup

Create a PostgreSQL database:

```sql
CREATE DATABASE inventory_order_db;
```

Update the database connection in `.env`.

Example:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/inventory_order_db
```

---

# 🔐 Environment Variables

Create a `.env` file in the project root.

Example:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/inventory_order_db

SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

MAX_FILE_SIZE=5242880
```

Do not commit the actual `.env` file to GitHub.

Use `.env.example` for sharing configuration structure.

---

# 🗃️ Alembic Migrations

Initialize/update database schema using Alembic.

Create migration:

```bash
alembic revision --autogenerate -m "create inventory order tables"
```

Apply migration:

```bash
alembic upgrade head
```

To rollback the latest migration:

```bash
alembic downgrade -1
```

---

# ▶️ Running the Application

Start the FastAPI server using Uvicorn:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

---

# 📚 API Documentation

FastAPI automatically provides Swagger UI.

Open:

```text
http://127.0.0.1:8000/docs
```

Alternative ReDoc documentation:

```text
http://127.0.0.1:8000/redoc
```

Swagger UI can be used to:

* Authenticate users
* Test APIs
* Send request data
* Check responses
* Validate role-based access
* Test business rules

---

# 🧪 API Testing

The project includes a Postman collection covering the major APIs.

Testing includes:

* Authentication
* User profile
* Categories
* Products
* Inventory
* Orders
* Payments
* Reviews
* Notifications
* Dashboards

The Postman collection can be imported into Postman and executed against the local FastAPI server.

---

# 🔄 Typical Application Flow

```text
User Registration
       ↓
User Login
       ↓
JWT Access Token
       ↓
Browse Products
       ↓
Select Product
       ↓
Create Order
       ↓
Stock Validation
       ↓
Order Created
       ↓
Stock Reduced
       ↓
Payment
       ↓
Notification
       ↓
Order Confirmation
       ↓
Shipment
       ↓
Delivery
       ↓
Product Review
```

---

# 🔒 Security Considerations

The application follows basic backend security practices:

* JWT-based authentication
* Password hashing
* Role-based authorization
* Protected endpoints
* Input validation
* Database constraints
* Environment-based secret configuration
* File type validation
* File size validation
* Transaction management
* Prevention of unauthorized resource access

---

# 📊 Important Business Rules

The following rules are enforced:

1. Product stock cannot become negative.
2. Customers cannot order inactive products.
3. Customers cannot order more than available stock.
4. Order total is calculated by the backend.
5. Invalid order status transitions are rejected.
6. Cancelled orders cannot be delivered.
7. Delivered orders cannot be cancelled.
8. Payments cannot be duplicated.
9. Payments cannot be refunded twice.
10. Only customers who purchased a product can review it.
11. Customers cannot submit duplicate reviews for the same product and order.
12. Category names must be unique.
13. Order quantity must be greater than zero.
14. Product rating must be between 1 and 5.

---

# 📌 API Endpoint Summary

## Authentication

```text
POST   /auth/register
POST   /auth/login
GET    /auth/profile
PUT    /auth/profile
PUT    /auth/change-password
```

## Categories

```text
POST   /categories
GET    /categories
GET    /categories/{id}
PUT    /categories/{id}
DELETE /categories/{id}
```

## Products

```text
POST   /products
GET    /products
GET    /products/{id}
PUT    /products/{id}
DELETE /products/{id}
```

## Inventory

```text
POST /inventory
GET  /inventory
GET  /inventory/{product_id}
PUT  /inventory/{product_id}

POST /inventory/{product_id}/add-stock
POST /inventory/{product_id}/remove-stock
```

## Orders

```text
POST /orders
GET  /orders
GET  /orders/{id}

PUT /orders/{id}/confirm
PUT /orders/{id}/ship
PUT /orders/{id}/deliver
PUT /orders/{id}/cancel
```

## Payments

```text
POST /payments
GET  /payments/{id}
POST /payments/{id}/refund
```

## Reviews

```text
POST   /reviews
GET    /reviews/product/{product_id}
PUT    /reviews/{id}
DELETE /reviews/{id}
```

## Notifications

```text
GET /notifications
PUT /notifications/{id}/read
```

## Dashboard

```text
GET /dashboard/admin
GET /dashboard/staff
GET /dashboard/customer
```

---

# 📦 Deliverables

The project includes:

* GitHub Repository
* Complete Source Code
* SQLAlchemy Database Models
* Alembic Migrations
* FastAPI Swagger Documentation
* Postman Collection
* Database Schema Design
* `.env.example`
* README Documentation

---

# 🌱 Future Enhancements

Possible future improvements include:

* Email notifications
* CSV order export
* Soft delete
* Redis caching
* Docker deployment
* Refresh token authentication
* Low-stock email alerts
* Coupon and discount system
* Advanced reporting
* Automated testing and CI/CD

---

# 👨‍💻 Author

**Uday Kiran**

Inventory & Order Management System
Backend Engineering Assignment

---

# 📄 License

This project was developed as part of a backend engineering evaluation assignment.
