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
