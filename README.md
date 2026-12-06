# CalcVault

## Secure Full-Stack Scientific Calculator & Encrypted History Portal

CalcVault is a Computer Networks project demonstrating secure client-server communication, REST API development, database connectivity, and user authentication.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- TCP Sockets
- JWT Authentication
- bcrypt Password Hashing
- Fernet Encryption

## Project Structure

```text
CalcVault/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── create_tables.py
│   └── routes/
├── sockets/
│   ├── server.py
│   └── client.py
├── requirements.txt
├── .gitignore
└── README.md

```

## Setup Instructions

1. Clone the repository.
2. Enter the project directory.
3. Create and activate a Python virtual environment.
4. Install dependencies using `uv pip install -r requirements.txt`.
5. Configure your local `.env` file and start PostgreSQL.

## API Documentation

After starting the backend, open http://127.0.0.1:8000/docs

## Socket Communication

The TCP socket server uses port 9000.

Run the server using `python sockets/server.py` and the client using `python sockets/client.py` in another terminal.

## Security Features

- JWT-based authentication
- HTTP-only authentication cookies
- Password hashing using bcrypt
- Phone number encryption using Fernet
- Role-based admin access
- Protected API endpoints

## Important Note

The `.env` file contains local configuration and secrets. Never upload it to GitHub.


## Phase 1 Architecture & Viva Q&A

### 1. Why use raw TCP sockets alongside the FastAPI backend?
Raw TCP sockets (`server.py` and `client.py` on port `9000`) demonstrate low-level transport behavior—binding (`127.0.0.1` vs `0.0.0.0`), connection acceptance, and distinguishing `LOCAL` vs `REMOTE` client IPs—while FastAPI (`uvicorn` on port `8000`) handles HTTP REST endpoints, authentication, and database access.

### 2. How are authentication tokens, passwords, and sensitive fields secured?
- **Passwords:** Hashed at rest using `bcrypt` with per-user salts (`hashpw` / `checkpw`).
- **Session token:** Signed JWT (`HS256` with expiry via `PyJWT`) sent in an `HttpOnly`, `SameSite=Strict` cookie (`COOKIE_SECURE=false` over plain HTTP in Phase 1).
- **Sensitive fields:** Encrypted at rest using symmetric encryption (`cryptography.fernet.Fernet`) with keys loaded from environment variables via `python-dotenv` (never committed to Git).

### 3. Why is PostgreSQL bound to `127.0.0.1:5432` instead of `0.0.0.0`?
Binding PostgreSQL strictly to `127.0.0.1` keeps database traffic local to the host machine so external clients on the LAN cannot connect directly to port `5432`; only the backend connects locally via SQLAlchemy (`DATABASE_URL`).

### 4. How are client connection origins classified (`LOCAL` vs `REMOTE`)?
Connections originating from loopback (`127.0.0.1`) or the server's own IP are classified as `LOCAL`, whereas connections coming from another machine's IP address on the network are classified as `REMOTE`.
