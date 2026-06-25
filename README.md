# FastAPI User Management API

A RESTful User Management API built with FastAPI, SQLAlchemy, MySQL, Pydantic, and BCrypt password hashing.

## Features

* User Registration
* Password Hashing using BCrypt
* Get User by ID
* Get All Users
* Update Password and Age
* Delete User by ID
* Input Validation using Pydantic
* MySQL Database Integration
* Layered Architecture (API → Service → Database)

---

## Tech Stack

### Backend

* FastAPI
* Uvicorn

### Database

* MySQL
* SQLAlchemy ORM
* PyMySQL

### Security

* Passlib
* BCrypt

### Validation

* Pydantic


---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/fastapi-user-management.git
cd fastapi-user-management
```

### Create Virtual Environment

```bash
python -m venv myvenv
```

```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python main.py
```

or

```bash
uvicorn server.api:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Create User

```http
POST /user
```

Request Body:

```json
{
  "name": "Vinay",
  "email": "vinay@gmail.com",
  "age": 24,
  "password": "password123",
  "confirm_password": "password123"
}
```

---

### Get User By ID

```http
GET /user/{user_id}
```

Example:

```http
GET /user/1
```

---

### Get All Users

```http
GET /all
```

---

### Update Password and Age

```http
PUT /update?user_id=1
```

Request Body:

```json
{
  "old_password": "password123",
  "new_password": "newpassword123",
  "age": 25
}
```

---

### Delete User

```http
DELETE /id?user_id=1
```

---

## Password Security

Passwords are never stored in plain text.

The application uses:

* BCrypt Hashing
* Passlib CryptContext
* Secure Password Verification

Example Hashed Password:

```text
$2b$12$...
```

---

## Validation Rules

### User Registration

| Field            | Validation                 |
| ---------------- | -------------------------- |
| Name             | 3-40 characters, no digits |
| Email            | Valid email format         |
| Age              | Between 18 and 60          |
| Password         | 8-20 characters            |
| Confirm Password | Must match Password        |

### Update Password

| Field        | Validation        |
| ------------ | ----------------- |
| Old Password | Required          |
| New Password | 8-30 characters   |
| Age          | Between 18 and 60 |

---

## Example Response

```json
{
  "message": "Fields updated Successfull"
}
```

---

## Future Improvements

* JWT Authentication
* Login Endpoint
* Role Based Access Control (RBAC)
* Pagination
* Docker Support
* Unit Testing
* Logging
* Exception Handling Middleware

---

## Author

Vinay Goud

Built using FastAPI, SQLAlchemy, MySQL and BCrypt Security.

```
```
