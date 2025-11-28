from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
import os


# Load environment variables
load_dotenv()

app = FastAPI()

# Connect to PostgreSQL
def get_db_connection():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )
    return conn



# Temporary "in-memory" database
#  users = []

# Pydantic model for incoming JSON
class UserRegister(BaseModel):
    username: str
    password: str

@app.get("/")
def home():
    return {"message": "Auth backend running with PostgreSQL"}


@app.post("/register")
def register_user(user: UserRegister):
    conn = get_db_connection()
    cur = conn.cursor()

    # check if user exists
    cur.execute("SELECT * FROM users WHERE username = %s", (user.username,))
    existing = cur.fetchone()

    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    # insert new user
    cur.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (user.username, user.password)
    )
    conn.commit()

    cur.close()
    conn.close()

    return {"message": "User registered", "user": user.username}

    

    # users.append({"username": user.username, "password": user.password})
    # return {"message": "User registered", "user": user.username}

@app.post("/login")
def login_user(user: UserRegister):  # ✅ colon added
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("SELECT * FROM users WHERE username = %s", (user.username,))
    db_user = cur.fetchone()

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    if db_user["password"] != user.password:
        raise HTTPException(status_code=401, detail="Incorrect password")

    cur.close()
    conn.close()

    return {"message": "Login OK", "user": user.username}