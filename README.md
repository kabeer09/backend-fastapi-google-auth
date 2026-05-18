# 🚀 FastAPI Backend with Google OAuth + PostgreSQL + Docker

## 📌 Project Overview

This is a production-style backend built using **FastAPI**, integrated with:

* PostgreSQL database (via Docker)
* Google OAuth login (Authlib)
* JWT-ready authentication structure
* Dockerized environment
* RESTful APIs

It demonstrates how modern backend systems handle:

* Authentication (Google Login)
* Database persistence
* Containerized deployment
* Clean API architecture

---

# 🏗️ Tech Stack

* **Backend:** FastAPI
* **Database:** PostgreSQL
* **Auth:** Google OAuth (Authlib)
* **ORM:** SQLAlchemy
* **Server:** Uvicorn
* **Containerization:** Docker + Docker Compose
* **Security:** OAuth2 + Session Middleware

---

# 📁 Project Structure

```
backend/
│── main.py
│── google_auth.py
│── auth.py
│── database.py
│── models.py
│── schemas.py
│── requirements.txt
│── Dockerfile
│── docker-compose.yml
│── .env
│── .gitignore
│── README.md
```

---

# ⚙️ Features

## 🔐 Authentication

* Google OAuth Login
* Secure redirect callback
* User data retrieval (email, name)

## 🗄️ Database

* PostgreSQL integration
* SQLAlchemy ORM models
* Persistent user storage ready

## 🐳 Docker Setup

* Fully containerized backend
* PostgreSQL + FastAPI running together

## 🌐 API Design

* RESTful endpoints
* Expandable architecture

---

# 🔐 Google OAuth Flow

### Step 1: User Login Request

```
GET /login/google
```

➡ Redirects user to Google login page

---

### Step 2: Google Authentication

User:

* selects Google account
* grants permissions (email, profile)

---

### Step 3: Callback

```
GET /auth/google/callback
```

Backend:

* receives authorization code
* exchanges token with Google
* fetches user profile

---

### Step 4: Response

```json
{
  "email": "user@gmail.com",
  "name": "User Name"
}
```

---

# 🐳 Docker Workflow

## Build and Run Project

```bash
docker-compose up --build
```

---

## Stop Containers

```bash
docker-compose down
```

---

## Services Running

| Service    | URL                   |
| ---------- | --------------------- |
| FastAPI    | http://localhost:8000 |
| PostgreSQL | localhost:5432        |

---

# 🧪 API Endpoints

## 🟢 Health Check

```
GET /
```

Response:

```json
{"message": "Backend Running"}
```

---

## 🔵 Google Login

```
GET /login/google
```

Redirects to Google OAuth screen

---

## 🔵 OAuth Callback

```
GET /auth/google/callback
```

Returns user information

---

# 🧠 System Architecture

```
Client Browser
     ↓
FastAPI Server
     ↓
Google OAuth (Authlib)
     ↓
PostgreSQL Database
     ↓
Response (User Data / JWT)
```

---

# 🔧 Environment Variables (.env)

```
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
SECRET_KEY=your_secret_key
DATABASE_URL=postgresql://postgres:postgres@db:5432/postgres
```

---

# 🚀 How to Run Locally

## 1. Clone Repo

```bash
git clone https://github.com/your-username/backend-fastapi-google-auth.git
cd backend-fastapi-google-auth
```

---

## 2. Add Environment Variables

Create `.env` file and add credentials

---

## 3. Build & Run

```bash
docker-compose up --build
```

---

## 4. Open API

```
http://localhost:8000
```

---

## 5. Test Google Login

```
http://localhost:8000/login/google
```

---

# 🔄 Full Development Workflow (Git)

## Initialize Repo

```bash
git init
```

## Add files

```bash
git add .
```

## Commit changes

```bash
git commit -m "initial backend setup with Google OAuth"
```

## Create branch

```bash
git checkout -b feature/google-auth
```

## Push to GitHub

```bash
git push origin main
```

---

# 🧠 Key Learning Outcomes

After building this project, you learn:

* FastAPI backend architecture
* OAuth2 authentication flow
* Google API integration
* PostgreSQL with SQLAlchemy
* Docker container orchestration
* Git workflow (branching + commits)

---

# 🔥 Future Improvements

* JWT authentication system
* Role-based access control (Admin/User)
* Refresh tokens
* Alembic migrations
* CI/CD pipeline (GitHub Actions)
* Frontend integration (React / Next.js)

---

# 👨‍💻 Author

**Kabeer Ahmed**
Backend Developer | AI/ML Engineer

---

# 📌 License

This project is for educational and development use.
