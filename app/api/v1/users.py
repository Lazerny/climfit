from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_session import create_session
from app.db.users import User
from app.schemas.users import UserCreate, UserOut
from app.core.security import hash_password

router = APIRouter(prefix="/users", tags=["Users"])

async def get_db():
    async with create_session() as session:
        yield session


@router.post("/register", response_model=UserOut)
async def register_user(data: UserCreate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == data.email))
    exists = result.scalar_one_or_none()

    if exists:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        email=data.email,
        name=data.name,
        password_hash=hash_password(data.password),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
