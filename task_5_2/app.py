from fastapi import FastAPI, Response, Request, HTTPException
from itsdangerous import URLSafeTimedSerializer, BadSignature
import uuid

app = FastAPI()
SECRET_KEY = "super_secret_key"
serializer = URLSafeTimedSerializer(SECRET_KEY)

VALID_USER = {"username": "user123", "password": "password123", "user_id": str(uuid.uuid4())}

@app.post("/login")
async def login(username: str, password: str, response: Response):
    if username == VALID_USER["username"] and password == VALID_USER["password"]:
        # формат: <user_id>.<signature> (библиотека делает подпись автоматически)
        token = serializer.dumps(VALID_USER["user_id"])
        response.set_cookie(key="session_token", value=token, httponly=True, max_age=600)
        return {"message": "Login successful"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/profile")
async def get_profile(request: Request):
    token = request.cookies.get("session_token")
    if not token:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})
    
    try:
        user_id = serializer.loads(token, max_age=600)
        return {"user_id": user_id, "profile": "Secure Profile"}
    except BadSignature:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})