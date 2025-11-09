from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_session import create_session
from app.db.clothes import ClothingItem
from app.schemas.clothes import ClothingCreate, ClothingOut

router = APIRouter(prefix="/clothes", tags=["Clothes"])

async def get_db():
    async with create_session() as session:
        yield session


@router.post("/", response_model=ClothingOut)
async def create_clothing_item(data: ClothingCreate, db: AsyncSession = Depends(get_db)):
    item = ClothingItem(**data.dict())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.get("/", response_model=list[ClothingOut])
async def list_clothes(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ClothingItem))
    return result.scalars().all()


@router.delete("/{item_id}", status_code=204)
async def delete_clothing_item(item_id: int, db: AsyncSession = Depends(get_db)):
    item = await db.get(ClothingItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    await db.delete(item)
    await db.commit()
