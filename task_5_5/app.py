from fastapi import FastAPI, Header, HTTPException, Response, Depends
from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional
import re

app = FastAPI()


class CommonHeaders(BaseModel):
    """Модель для извлечения и валидации общих заголовков"""
    user_agent: str
    accept_language: str

    @field_validator('accept_language')
    @classmethod
    def validate_accept_language(cls, v: str) -> str:
    
        pattern = r'^[a-zA-Z-]+(,[a-zA-Z-]+(;q=[0-9.]+)?)*$'
        if not re.match(pattern, v):
            raise ValueError('Invalid Accept-Language format')
        return v


def get_common_headers(
    user_agent: Optional[str] = Header(None),
    accept_language: Optional[str] = Header(None)
) -> CommonHeaders:
    """Dependency-функция для извлечения и проверки заголовков"""
    if not user_agent or not accept_language:
        raise HTTPException(
            status_code=400,
            detail="Missing required headers: User-Agent and Accept-Language"
        )
    return CommonHeaders(user_agent=user_agent, accept_language=accept_language)


@app.get("/headers")
async def get_headers_data(headers: CommonHeaders = Depends(get_common_headers)):
    """Возвращает извлечённые заголовки в формате JSON"""
    return {
        "User-Agent": headers.user_agent,
        "Accept-Language": headers.accept_language
    }


@app.get("/info")
async def get_info(
    response: Response,
    headers: CommonHeaders = Depends(get_common_headers)
):
    """
    Возвращает приветственное сообщение + заголовки,
    а также добавляет кастомный заголовок ответа X-Server-Time
    """
    now = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    response.headers["X-Server-Time"] = now
    
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": headers.user_agent,
            "Accept-Language": headers.accept_language
        }
    }