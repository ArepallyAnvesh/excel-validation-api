from pydantic import BaseModel, EmailStr, Field
from datetime import date


class ValidRecordCreate(BaseModel):
    upload_id: int
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    phone: str = Field(pattern=r"^\d{10}$")
    date: date