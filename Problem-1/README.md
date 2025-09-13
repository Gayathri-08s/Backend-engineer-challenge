# Problem-1 Backend Challenge

## 📌 Prerequisites

Before starting, ensure you have the following installed:

- [Python 3.11+](https://www.python.org/downloads/)
- [pip](https://pip.pypa.io/en/stable/installation/)
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)
- [Git](https://git-scm.com/downloads)

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone <repo-url>
cd Problem-1
```

### 2. Create a Virtual Environment (if running without Docker)

```bash
python -m venv .venv
```

- **Windows (PowerShell):**

  ```bash
  .venv\Scripts\activate
  ```

- **Linux / macOS:**

  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Option 1: Run with Docker (Recommended)

1. Start the services:

   ```bash
   bash start-backend.sh
   ```

   This will:

   - Build the Docker image for the backend
   - Start the backend service
   - Start a PostgreSQL database container

2. Verify containers are running:

   ```bash
   docker ps
   ```

3. Access the backend at:

   ```
   http://localhost:8000
   ```

---

### Option 2: Run Locally without Docker

1. Make sure PostgreSQL is installed and running on your system.

2. Create a `.env` file in the project root with database credentials:

   ```env
   DATABASE_HOST=localhost
   DATABASE_PORT=5432
   DATABASE_USER=postgres
   DATABASE_PASSWORD=postgres
   DATABASE_NAME=problem1_db

   APP_PORT=8000
   APP_ENV=development
   ```

3. Run migrations (if applicable).

4. Start the backend:

   ```bash
   python main.py
   ```

   or (if using FastAPI + uvicorn)

   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

---

## 🛠️ Troubleshooting

- **Port Already in Use (5432 for PostgreSQL):**

  - Stop the local PostgreSQL service **OR**
  - Change the database port in `docker-compose.yml` from `5432:5432` → `5433:5432`.

- **Virtual Environment Activation Error (Windows):**

  - Use:

    ```bash
    .venv\Scripts\activate
    ```

    instead of

    ```bash
    source .venv/bin/activate
    ```

---

## ✅ Verification

After starting the backend, check:

- API docs (if FastAPI/Swagger):

  ```
  http://localhost:8000/docs
  ```

- Health check endpoint (if available):

  ```
  http://localhost:8000/health
  ```
