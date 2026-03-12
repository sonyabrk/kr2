from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field
from typing import Optional 
app = FastAPI()

class UserCreate(BaseModel):
    name: str = Field(..., description="Имя пользователя")
    email: EmailStr = Field(..., description="Email адрес")
    age: Optional[int] = Field(None, ge=0, description="Возраст (необязательно)") 
    is_subscribed: bool = Field(False, description="Подписка на рассылку")

@app.post("/create_user")
async def create_user(user: UserCreate):
    return user.dict()