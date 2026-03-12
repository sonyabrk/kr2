from fastapi import FastAPI, Response, Request, HTTPException
from typing import Optional

app = FastAPI()

VALID_USER = {"username": "user123", "password": "password123"}

@app.post("/login")
async def login(username: str, password: str, response: Response):
    if username == VALID_USER["username"] and password == VALID_USER["password"]:
        response.set_cookie(key="session_token", value="abc123xyz456", httponly=True)
        return {"message": "Login successful"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/user")
async def get_user(request: Request):
    token = request.cookies.get("session_token")
    if token == "abc123xyz456":
        return {"username": "user123", "profile": "Active User"}
    raise HTTPException(status_code=401, detail={"message": "Unauthorized"})