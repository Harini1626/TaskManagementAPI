# 🚀 Task Management REST API

A RESTful Task Management API developed using **Django REST Framework** with JWT Authentication. This project allows users to register, log in, and securely manage their personal tasks through CRUD operations.

## 📌 Project Overview

The Task Management API provides a secure backend system where users can:
- Create new tasks.
- View their tasks.
- Update existing tasks.
- Delete tasks.
- Authenticate using JWT tokens.

## 🛠️ Technologies Used

- Python 3.11
- Django 5.2.19
- Django REST Framework 3.18.3
- Simple JWT
- SQLite Database
- Visual Studio Code
- Postman / Django REST Framework Browsable API

## ✨ Key Features

- User Registration
- Secure Password Hashing
- JWT Authentication (Access & Refresh Tokens)
- Protected API Endpoints
- Create, Read, Update and Delete (CRUD) Operations
- Task Status Management
- Input Validation
- HTTP Status Code Handling
- SQLite Database Integration

## 📂 Project Structure

```text
TaskManagementAPI/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── tests.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## 🔗 API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/register/` | Register a new user |
| POST | `/api/login/` | Obtain JWT tokens |
| POST | `/api/token/refresh/` | Refresh access token |

### Task Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/` | Retrieve all tasks |
| POST | `/api/tasks/` | Create a new task |
| GET | `/api/tasks/1/` | Retrieve a specific task |
| PUT | `/api/tasks/1/` | Update a task |
| DELETE | `/api/tasks/1/` | Delete a task |

*Task endpoints require JWT authentication.*

## 🔐 Authentication

This project uses JSON Web Token (JWT) authentication.

Authorization header:

```text
Authorization: Bearer <access_token>
```

Users must provide a valid access token to access protected task endpoints.

## 📊 HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd TaskManagementAPI
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

## 🧪 Testing

The following API operations were tested successfully:

- User Registration – 201 Created
- JWT Login – 200 OK
- Create Task – 201 Created
- Retrieve Tasks – 200 OK
- Update Task – 200 OK
- Delete Task – 204 No Content
- Unauthorized Request – 401 Unauthorized

## 🗄️ Database

SQLite is used as the database for storing user accounts and task information.

## 👩‍💻 Developer

**Harini S**

B.Tech – Artificial Intelligence and Data Science

## 🎯 Project Objective

To develop a secure and efficient REST API using Django REST Framework, implementing user authentication, database management, and CRUD functionality.

---

⭐ If you find this project useful, feel free to explore the repository!
