# 💰 Financial API System

A secure and scalable RESTful REST API built with Django and Django REST Framework for managing personal financial transactions, user accounts, and financial reporting using JWT authentication.

---

# 🎯 Project Overview

The **Financial Management System API** is a backend service designed to help users manage and track their financial activities efficiently.

It allows users to:

* Track income and expense transactions
* Manage personal financial data securely
* View financial summaries and analytics
* Integrate with web or mobile applications

The system is designed with scalability, security, and clean architecture principles in mind.

---

# 🚀 Purpose of the Project

This project was developed to demonstrate:

* Building production-ready REST APIs
* Implementing JWT Authentication & Authorization
* Designing financial database structures
* Applying Django REST Framework best practices
* Handling API testing and integration workflows

---

# ⚙️ Features

## 🔐 Authentication System

* User registration
* JWT-based login system (Access & Refresh tokens)
* Secure token-protected endpoints

---

## 💰 Transactions Management

* Create income/expense transactions
* Retrieve all user transactions
* View single transaction details
* User-specific data isolation

---

## 👤 User Management

* List all users
* Retrieve user-related financial data

---

## 📊 Financial Reports

* Summary report endpoint
* Total income calculation
* Total expenses calculation
* Net balance computation
* Transaction analytics

---

# 🧱 System Design

The project follows a **modular layered architecture**:

* API Layer (Views)
* Business Logic Layer
* Data Layer (Models)
* Authentication Layer (JWT)

---

# 🛠 Tech Stack

* Python
* Django 6+
* Django REST Framework
* SimpleJWT Authentication
* Django Filter
* SQLite (development database)

---

# 📡 API Structure

## 🔐 Authentication Endpoints

| Method | Endpoint              | Description       |
| ------ | --------------------- | ----------------- |
| POST   | `/api/auth/login/`    | User login        |
| POST   | `/api/auth/refresh/`  | Refresh JWT token |
| POST   | `/api/auth/register/` | Create new user   |

---

## 💰 Transactions Endpoints

| Method | Endpoint                  | Description                  |
| ------ | ------------------------- | ---------------------------- |
| GET    | `/api/transactions/`      | Retrieve all transactions    |
| POST   | `/api/transactions/`      | Create new transaction       |
| GET    | `/api/transactions/<id>/` | Retrieve transaction details |

---

## 👤 User Endpoints

| Method | Endpoint                        | Description           |
| ------ | ------------------------------- | --------------------- |
| GET    | `/api/users/`                   | List users            |
| GET    | `/api/users/<id>/transactions/` | Get user transactions |

---

## 📊 Reports Endpoint

| Method | Endpoint                       | Description              |
| ------ | ------------------------------ | ------------------------ |
| GET    | `/api/reports/?period=summary` | Financial summary report |

---

# 🔐 Authentication Flow

1. User logs in using credentials
2. Server returns JWT tokens:
   * Access Token
   * Refresh Token
3. Access token is used for all protected API requests

---

# 📊 Example API Response

## Financial Summary

```json
{
  "period": "summary",
  "total_income": 15000,
  "total_expense": 0,
  "net_balance": 15000,
  "income_transactions": 3,
  "expense_transactions": 0,
  "total_transactions": 3
}
```

---

# 🔒 Security Highlights

* JWT-based authentication system
* Protected API endpoints
* User-level data isolation
* Secure token validation

---

# 🧪 API Testing Tools Used

* Postman
* PowerShell (Invoke-RestMethod)
* Manual HTTP requests (curl-style testing)

---

## 🔐 Example Request (Authorization Header)

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/transactions/" `
-Headers @{ "Authorization"="Bearer <access_token>" }
```

---

# 📁 Project Structure

```
financial_api/
│
├── financial_project/   # Django settings & configuration
├── api/                 # Core application logic
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│
├── manage.py
└── requirements.txt
```

---

# 💡 Key Learning Outcomes

* Designing scalable REST APIs
* Structuring Django projects professionally
* Implementing JWT authentication securely
* Building financial data models
* Testing APIs using real-world tools

---

# 🚀 Future Improvements

* Add interactive frontend dashboard (React / Vue)
* Advanced analytics & charts
* Export reports as PDF
* Email notifications system
* Deploy on cloud platforms (AWS / Render / Railway)

---

# 👨‍💻 Author

**Mohamed Sayed**
Full Stack Developer (Django / React)
