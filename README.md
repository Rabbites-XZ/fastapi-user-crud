# FastAPI User CRUD API

## Overview

A REST API built with FastAPI, SQLAlchemy and MySQL 8.0. The application supports user registration, login, and authenticated user management.

Passwords are securely hashed using Argon2, and JWT authentication is used to identify the current user without requiring a user ID in the request URL.

## Technologies

- Python
- FastAPI
- SQLAlchemy
- PyMySQL
- MySQL 8.0
- Docker
- Python-dotenv
- PyJWT
- Pwdlib / Argon2

## Installation and Setup

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Start the MySQL container

Ensure Docker is running:

```bash
docker start mysql80
```

### 3. Initialise or migrate the database

For a new database, use `init.sql`:

```bash
docker cp init.sql mysql80:/tmp/init.sql
docker exec -it mysql80 mysql -u root -p
```

```sql
SOURCE /tmp/init.sql;
```

For an existing database with the original user table, use `migration.sql` instead:

```bash
docker cp migration.sql mysql80:/tmp/migration.sql
docker exec -it mysql80 mysql -u root -p
```

```sql
SOURCE /tmp/migration.sql;
```

The migration adds a password hash column and a unique constraint on email addresses. It only needs to be executed once on the original table structure.

Existing users without password hashes cannot log in.

### 4. Configure environment variables

If `.env` does not already exist, create it:

```bash
cp .env.example .env
```

Configure the following variables:

| Variable | Description | Example |
|---|---|---|
| DB_HOST | Database host | 127.0.0.1 |
| DB_PORT | Database port | 3308 |
| DB_USER | Database username | root |
| DB_PASSWORD | Database password | Your password |
| DB_NAME | Database name | testdb |
| JWT_SECRET_KEY | JWT signing key | Random secret |
| JWT_EXPIRE_MINUTES | Token expiration time | 30 |

Generate a random signing key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Save the generated key in `.env`. Database passwords and JWT signing keys must not be committed to Git.

### 5. Start the API

```bash
fastapi dev main.py
```

Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | /register | Register a new user | No |
| POST | /login | Log in and obtain a JWT | No |
| GET | /users/me | Retrieve current user information | Yes |
| PUT | /users/me | Update current user information | Yes |
| DELETE | /users/me | Delete the current user account | Yes |

## Authentication

### 1. Register

Send a POST request to `/register`:

```json
{
  "name": "Test User",
  "email": "test@example.com",
  "password": "ExamplePassword123!"
}
```

### 2. Login

Send a POST request to `/login`:

```json
{
  "email": "test@example.com",
  "password": "ExamplePassword123!"
}
```

Copy the returned `access_token`.

### 3. Access protected endpoints

Click **Authorize** in Swagger UI and enter the access token.

Alternatively, include the token in the HTTP request header:

```http
Authorization: Bearer YOUR_ACCESS_TOKEN
```

The `/users/me` endpoints identify the current user through the validated JWT instead of a user ID provided by the client.

## Security

- Passwords are hashed using Argon2 and never stored as plaintext.
- Email addresses must be unique.
- Password hashes are excluded from API responses.
- JWT signatures and expiration times are validated.
- Missing, modified or expired tokens return HTTP 401.
- Database credentials and signing keys are stored in `.env`.

## Database Verification

Stored password hashes can be verified directly in MySQL:

```sql
USE testdb;

SELECT id, name, email,
       LEFT(password_hash, 35) AS hash_preview
FROM `user`;
```

User data is stored persistently in MySQL and remains available after the API service restarts.