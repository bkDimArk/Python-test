# ChessAI BFF – QA Tester Instructions

## 1. Prerequisites
Before testing, ensure the following are installed:
- Docker Desktop
- Postman or VS Code Thunder Client
- Access to the ChessAI BFF repository

No coding or configuration is required.

---

## 2. Starting the System (Docker + Database + Backend)

### Step 1 — Navigate to the project folder
```bash
cd chessai/bff
```

### Step 2 — Start Docker services
```bash
docker-compose up --build
```
This command launches:
- **bff-backend** (FastAPI service)
- **postgres-db** (PostgreSQL database)

### Step 3 — Verify services
Open:
```
http://localhost:8000/docs
```
If Swagger UI loads, the backend is running.

---

## 3. Endpoints to Test
The following endpoints do **not** use tokens or password hashing.

### ✔ Test 1 — Health Check
**GET** `http://localhost:8000/health`

**Expected Response:**
```json
{
  "status": "ok"
}
```

---

### ✔ Test 2 — Register New User
**POST** `http://localhost:8000/auth/register`

**Request Body:**
```json
{
  "username": "testuser",
  "password": "1234"
}
```

**Expected Response:**
```json
{
  "message": "user created",
  "user_id": 1
}
```

**Possible Error:**
```json
{ "error": "username already exists" }
```

---

### ✔ Test 3 — Login
**POST** `http://localhost:8000/auth/login`

**Request Body:**
```json
{
  "username": "testuser",
  "password": "1234"
}
```

**Expected Response:**
```json
{
  "message": "login ok",
  "user_id": 1
}
```

**If wrong password:**
```json
{ "error": "invalid credentials" }
```

---

### ✔ Test 4 — Get Profile (no-token version)
**GET** `http://localhost:8000/auth/profile?user_id=1`

**Expected Response:**
```json
{
  "user_id": 1,
  "username": "testuser"
}
```

---

## 4. Reporting Issues
If a test fails, QA should collect:
1. Screenshot of request + response
2. Backend logs (Docker or terminal)
3. A short issue report:
```
Test: Login
Steps: Sent username=testuser, password=1234
Expected: login ok
Received: 500 error
Logs: <paste>
```

---

## 5. Stopping the System
To shut down Docker containers:
```bash
docker-compose down
```

