from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    name: str | None = None
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    name: str | None = None

    class Config:
        orm_mode = True
