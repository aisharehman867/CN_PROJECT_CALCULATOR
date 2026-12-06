# Phase 1 Documentation: Project Overview, Dependencies & Viva Q&A

## 1. Project Overview (What Happens in Phase 1)

CalcVault Phase 1 builds a secure backend API, links it to a local PostgreSQL database, and uses raw TCP sockets to test local vs. remote network connections:

- **TCP Sockets (`sockets/server.py` & `sockets/client.py`):** A TCP server listens on port `9000` and checks the IP address of every connecting client. If the client connects from `127.0.0.1` or the server's own IP, it replies `LOCAL`. If the client connects from another device on the Wi-Fi/LAN, it replies `REMOTE`.
- **FastAPI Backend (`backend/main.py` & `backend/routes/auth.py`):** Runs on port `8000` using Uvicorn and provides versioned REST API endpoints (`/api/v1/...`):
  - `GET /api/v1/health`: Checks if the PostgreSQL database is reachable and returns the server hostname and IP.
  - `GET /api/v1/whoami`: Shows the client's IP address, server IP address, and whether the request is `LOCAL` or `REMOTE`.
  - `POST /api/v1/validation-check`: Validates input fields with Pydantic and returns HTTP `400` (instead of `422`) when validation fails.
  - `POST /api/v1/auth/register` & `POST /api/v1/auth/login`: Registers users and logs them in by issuing an `HS256` JWT token inside an `HttpOnly`, `SameSite=Strict` cookie.
  - `GET /api/v1/auth/me`, `POST /api/v1/auth/logout`, `POST /api/v1/auth/change-password`, & `GET /api/v1/auth/admin`: Protected routes enforcing `401` (not logged in) and `403` (admin-only access).
- **Database & Data Protection (`backend/database.py` & `backend/models.py`):** Connects to PostgreSQL on `127.0.0.1:5432` via SQLAlchemy ORM. Passwords are hashed with `bcrypt`, and phone numbers are encrypted at rest using `Fernet`.

---

## 2. Installed Tools & Libraries (Purpose)

- **Python 3.12 & `.venv`:** Runs the backend and socket scripts inside an isolated virtual environment.
- **FastAPI:** Builds the REST API endpoints and automatic `/docs` interface.
- **Uvicorn:** ASGI web server that runs the FastAPI application on port `8000`.
- **Pydantic & `email-validator`:** Validates incoming JSON request data and email formats.
- **PostgreSQL 16:** Stores user accounts and encrypted records locally on `127.0.0.1:5432`.
- **SQLAlchemy & `psycopg2-binary`:** Connects Python to PostgreSQL using ORM models without raw SQL string concatenation.
- **`python-dotenv`:** Loads secret keys and configuration values (`DATABASE_URL`, `SERVER_IP`, `JWT_SECRET`, `FERNET_KEY`, `COOKIE_SECURE`) from `.env`.
- **`PyJWT`:** Creates and verifies signed `HS256` authentication tokens.
- **`bcrypt`:** Hashes passwords securely before saving them to the database.
- **`cryptography` (Fernet):** Encrypts and decrypts sensitive fields like user phone numbers.
- **Python `socket` (Built-in):** Handles low-level TCP socket connections between `server.py` and `client.py`.

---

## 3. Project Viva Q&A

### Q1. Why do we use both raw TCP sockets and FastAPI in this project?
Raw TCP sockets (`port 9000`) demonstrate how low-level network binding (`127.0.0.1` vs `0.0.0.0`) and client IP detection (`LOCAL` vs `REMOTE`) work at the transport layer, while FastAPI (`port 8000`) handles HTTP REST endpoints, authentication, and database operations.

### Q2. What is the difference between binding to `127.0.0.1` and `0.0.0.0`?
Binding to `127.0.0.1` (loopback) only accepts connections from the same laptop. Binding to `0.0.0.0` listens on all network interfaces (localhost and Wi-Fi/LAN IP), allowing another laptop on the same network to connect.

### Q3. Why was Test 2 refused while Test 4 succeeded?
In Test 2, `server.py` was bound only to `127.0.0.1`, so nothing was listening on the laptop's LAN IP (`172.16.23.72`) and the partner's connection was refused. In Test 4, `server.py` was bound to `0.0.0.0`, so the partner's laptop (`172.27.96.1`) connected successfully and received `REMOTE`.

### Q4. Why is PostgreSQL restricted to `127.0.0.1:5432`?
Keeping PostgreSQL on `127.0.0.1` blocks direct database access from external devices on the network. All outside requests must pass through the FastAPI backend's validation and authentication checks first.

### Q5. How does the backend protect passwords, tokens, and sensitive fields?
- **Passwords** are one-way hashed using `bcrypt` (`hashpw` / `checkpw`).
- **JWT tokens** are signed with `HS256` and stored in an `HttpOnly` and `SameSite=Strict` cookie so browser scripts cannot steal them.
- **Phone numbers** are encrypted with `Fernet` before saving in PostgreSQL and decrypted only when returned by `/api/v1/auth/me`.
