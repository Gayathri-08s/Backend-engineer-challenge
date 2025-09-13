# **Ecommerce Microservices**

This is a backend microservices project implementing an Ecommerce system using **FastAPI**, **PostgreSQL**, **RabbitMQ**, **Redis**, and **Docker**. The project consists of three services:

- **User Service** – manages users
- **Product Service** – manages products
- **Order Service** – manages orders and handles async events

All services are containerized with **Docker** and communicate via **HTTP + RabbitMQ**.

---

## **Tech Stack**

| Component        | Tech/Version               |
| ---------------- | -------------------------- |
| Backend          | Python 3.11, FastAPI       |
| Database         | PostgreSQL 15              |
| Message Queue    | RabbitMQ 3 + Management UI |
| Cache            | Redis 7 (optional)         |
| Containerization | Docker & docker-compose    |
| Testing          | Postman / Swagger          |

---

## **Prerequisites**

Make sure the following are installed:

- **Docker** (Docker Desktop for Windows/Mac/Linux)
  [Download Docker](https://www.docker.com/get-started)

- **Docker Compose** (comes with Docker Desktop)

  ```bash
  docker-compose --version
  ```

- **Postman** (for API testing)
  [Download Postman](https://www.postman.com/downloads/)

- Optional: **Python 3.11 + pip** if you want to run scripts outside Docker

---

## **Project Structure**

```
PROBLEM-2
│── docker-compose.yml
│── README.md
│── requirements.txt
│── .env
├── services
│   ├── user-service
│   │   ├── app/
│   │   │   ├── main.py
│   │   │   ├── models.py
│   │   │   ├── routes.py
│   │   │   ├── schemas.py
│   │   │   └── database.py
│   │   └── Dockerfile
│   ├── product-service
│   │   └── similar structure as above
│   ├── order-service
│       └── similar structure as above
├── tests
│   ├── test_users.py
│   ├── test_products.py
│   └── ecommerce-microservice.http
```

---

## **Setup & Run**

### 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd PROBLEM-2
```

### 2️⃣ Create Environment Variables

Create a `.env` file in the project root:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
```

Optional: Add `DATABASE_URL` for each service if not hardcoded.

### 3️⃣ Initialize Databases

The `init.sql` file will auto-create databases when Postgres container starts:

```sql
CREATE DATABASE user_db;
CREATE DATABASE product_db;
CREATE DATABASE order_db;
```

### 4️⃣ Build & Start Containers

```bash
docker-compose up --build
```

This starts:

- postgres-db
- redis
- rabbitmq
- user-service → [http://localhost:8001](http://localhost:8001)
- product-service → [http://localhost:8002](http://localhost:8002)
- order-service → [http://localhost:8003](http://localhost:8003)

Check logs to ensure services start successfully:

```bash
docker logs -f user-service
docker logs -f product-service
docker logs -f order-service
```

### 5️⃣ Test APIs

- **User Service**
  Swagger: [http://localhost:8001/docs](http://localhost:8001/docs)
  Postman: `POST /users/`

  ```json
  {
    "username": "demo_user",
    "password": "secret123"
  }
  ```

- **Product Service**
  Swagger: [http://localhost:8002/docs](http://localhost:8002/docs)
  Postman: `POST /products/`

  ```json
  {
    "name": "Laptop",
    "price": 1000
  }
  ```

  `GET /products/{id}` → fetch a product

- **Order Service**
  Swagger: [http://localhost:8003/docs](http://localhost:8003/docs)
  Postman: `POST /orders/`

  ```json
  {
    "product_id": 1,
    "quantity": 2
  }
  ```

  `GET /orders/{id}` → fetch an order

### 6️⃣ RabbitMQ Management

Access RabbitMQ UI: [http://localhost:15672](http://localhost:15672)

- Username: `admin`
- Password: `admin123`

Check message queues for async events (e.g., `order_created`).

### 7️⃣ Optional: Run Tests

```bash
pytest tests/
```

Verify all APIs and database operations are working.

---

## **Notes & Best Practices**

- Avoid duplicate usernames/products → triggers **400 Bad Request**
- All services use environment variables for DB connections
- Always use host ports when testing APIs from Postman/Swagger
- To reset the DB and start fresh:

  ```bash
  docker-compose down -v
  docker-compose up --build
  ```
