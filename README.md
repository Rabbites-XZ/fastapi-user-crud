# FastAPI User CRUD API

## Overview

A simple REST API built with FastAPI, SQLAlchemy and MySQL 8.0. The application supports creating, retrieving, updating and deleting users.

User data is stored in MySQL instead of an in-memory Python dictionary, allowing data to persist after the API service restarts.

## Technologies

- Python
- FastAPI
- SQLAlchemy
- PyMySQL
- MySQL 8.0
- Docker
- Python-dotenv

## Installation and Setup

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Start the MySQL container

Ensure Docker is running and start the existing MySQL container:

```bash
docker start mysql80
```

### 3. Initialise the database

Copy the SQL script into the MySQL container:

```bash
docker cp init.sql mysql80:/tmp/init.sql
```

Log in to MySQL:

```bash
docker exec -it mysql80 mysql -u root -p
```

Execute the SQL script:

```sql
SOURCE /tmp/init.sql;
```

### 4. Configure environment variables

Create a local environment configuration file:

```bash
cp .env.example .env
```

Configure the following variables in `.env`:

| Variable | Description | Example |
|---|---|---|
| DB_HOST | Database host | 127.0.0.1 |
| DB_PORT | Database port | 3308 |
| DB_USER | Database username | root |
| DB_PASSWORD | Database password | Your password |
| DB_NAME | Database name | testdb |

The `.env` file is excluded from Git to protect database credentials.

### 5. Start the API

```bash
fastapi dev main.py
```

Swagger UI is available at:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /users | Create a user |
| GET | /users/{user_id} | Retrieve a user |
| PUT | /users/{user_id} | Update a user |
| DELETE | /users/{user_id} | Delete a user |

## Data Persistence

User information is stored in the MySQL `user` table. Each user has an automatically generated ID, a name and an email address.

Data persistence can be verified by creating a user, restarting the FastAPI service and retrieving the same user through the GET endpoint.

The stored data can also be verified directly in MySQL:

```sql
USE testdb;
SELECT * FROM `user`;
```

