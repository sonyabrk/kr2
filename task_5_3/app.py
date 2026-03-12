from fastapi import FastAPI, Response, Request, HTTPException
from itsdangerous import Signer, BadSignature
import time
import json

app = FastAPI()
SECRET_KEY = "super_secret_key_5_3"
signer = Signer(SECRET_KEY)

VALID_USER = {"username": "user123", "password": "password123", "user_id": "uuid-1234"}
SESSION_DURATION = 300  # 5 минут
EXTEND_THRESHOLD = 180  # 3 минуты

def create_token(user_id: str, timestamp: int) -> str:
    payload = f"{user_id}.{timestamp}"
    return signer.sign(payload).decode('utf-8')

def verify_token(token: str) -> tuple[str, int]:
    try:
        data = signer.unsign(token).decode('utf-8')
        user_id, ts_str = data.split('.')
        return user_id, int(ts_str)
    except (BadSignature, ValueError):
        return None, None

@app.post("/login")
async def login(username: str, password: str, response: Response):
    if username == VALID_USER["username"] and password == VALID_USER["password"]:
        now = int(time.time())
        token = create_token(VALID_USER["user_id"], now)
        response.set_cookie(key="session_token", value=token, httponly=True, max_age=SESSION_DURATION)
        return {"message": "Login successful"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/profile")
async def get_profile(request: Request, response: Response):
    token = request.cookies.get("session_token")
    if not token:
        raise HTTPException(status_code=401, detail={"message": "Session expired"})

    user_id, last_activity = verify_token(token)
    if not user_id:
        raise HTTPException(status_code=401, detail={"message": "Invalid session"})

    now = int(time.time())
    elapsed = now - last_activity

    if elapsed > SESSION_DURATION:
        raise HTTPException(status_code=401, detail={"message": "Session expired"})

    if elapsed >= EXTEND_THRESHOLD:
        new_token = create_token(user_id, now)
        response.set_cookie(key="session_token", value=new_token, httponly=True, max_age=SESSION_DURATION)

    return {"user_id": user_id, "profile": "Active Session"}