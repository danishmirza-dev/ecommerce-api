# E-Commerce API

Backend REST API for an E-Commerce platform built with Flask and PostgreSQL, featuring JWT authentication, role-based access (RBAC), shopping cart and order workflows. Includes Swagger API documentation, automated testing with Pytest, Docker Compose setup, and production deployment on Render.

## Features

- User, Category, and Product CRUD operations
- Shopping Cart and Order management
- PostgreSQL database
- SQLAlchemy ORM
- JWT access and refresh token authentication
- Password hashing
- Role-based access control (Admin / Customer)
- Input validation
- Category-Product and User-Cart-Order relationships
- Swagger API documentation
- Isolated automated test suite with Pytest
- Multi-container orchestration with Docker and Docker Compose
- Deployed PostgreSQL database on Neon
- Production deployment with Gunicorn on Render

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-JWT-Extended
- PostgreSQL
- Neon
- Psycopg
- Flasgger
- Gunicorn
- Docker & Docker Compose
- Pytest
- Render

## Project Structure

```text
ecommerce_api/
  - config/
    - config.py
    - database.py
  - models/
    - user.py
    - category.py
    - product.py
    - cart.py
    - cart_item.py
    - order.py
    - order_item.py
  - routes/
  - services/
  - utils/
    - validation.py
  - .dockerignore
  - .gitignore
  - Dockerfile
  - docker-compose.yml
  - README.md
  - requirements.txt
  - server.py
```

## Authentication

The API uses JWT authentication.

- Login generates an access token and refresh token.
- Protected endpoints require a valid access token.
- Refresh token can be used to obtain a new access token.
- Passwords are securely hashed before being stored.

## Role-Based Access Control

The API support two roles:

- **Admin:** Has administrative permissions for managing users, categories, products, and other resources.
- **Customer:** Has access to customer-specific operations such as browse products, manage their own cart and orders.

Access to different operations is controlled according to the authenticated user's role.

## API Documentation

Swagger documentation is avaialable at:

```text
/apidocs/
```

You can use Swagger UI to authenticate and test the API endpoints.

## Database

The application uses PostgreSQL with SQLAlchemy.

The production database is hosted on Neon.

## Deployment

The application is deployed on Render using Gunicorn.

Production start command:

```bash
gunicorn server:app
```

## Running Locally

### Option 1: Using Docker Compose

1. Clone the repository and start all services:
   ```bash
   git clone https://github.com/danishmirza-dev/ecommerce-api.git
   cd ecommerce-api
   docker compose up --build -d

2. To stop and remove containers:
   ```bash
   docker compose down
   ```

### Option 2: Manual Local Setup

1. Clone the repository and create a virtual environment:

```bash
git clone https://github.com/danishmirza-dev/ecommerce-api.git
cd ecommerce-api
python3 -m venv venv
```
2. Activate the virtual environment:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Linux / WSL:**
  ```bash
  source venv/bin/activate
  ```
  
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Set the required environment variables:

- **Linux / WSL:**
```bash
export DATABASE_URI="your_postgresql_database_uri"
export JWT_SECRET_KEY="your_jwt_secret_key"
```
- **Windows (PowerShell):**
```powershell
$env:DATABASE_URI="your_postgresql_database_uri"
$env:JWT_SECRET_KEY="your_jwt_secret_key"
```

5. Run the application:

```bash
python server.py
```

The API will then be available locally at `http://127.0.0.1:5000`

Swagger Documentation: `http://127.0.0.1:5000/apidocs/`

## Running Tests

```bash
python -m pytest -v
```

## Live API

- Open the deployed API: https://ecommerce-api-ckuv.onrender.com/
- Swagger documentation: https://ecommerce-api-ckuv.onrender.com/apidocs/

> **Note:** Hosted on Render's free tier; the first request after inactivity may take ~20-30 seconds to wake up.

## Author

Danish Beg
