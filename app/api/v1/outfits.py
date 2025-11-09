from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_session import create_session
from app.db.outfits import Outfit, OutfitItem
from app.schemas.outfits import OutfitCreate, OutfitOut, OutfitItemIn

router = APIRouter(prefix="/outfits", tags=["Outfits"])

async def get_db():
    async with create_session() as session:
        yield session


@router.post("/", response_model=OutfitOut)
async def create_outfit(data: OutfitCreate, db: AsyncSession = Depends(get_db)):
    outfit = Outfit(
        user_id=data.user_id,
        name=data.name,
        category=data.category,
        weather_hints=data.weather_hints or [],
        is_generated=data.is_generated or False,
        rating=data.rating,
    )
    db.add(outfit)
    await db.flush()

    for item in data.items:
        outfit_item = OutfitItem(
            outfit_id=outfit.id,
            item_id=item.item_id,
            layer=item.layer,
            position=item.position or 0
        )
        db.add(outfit_item)

    await db.commit()
    await db.refresh(outfit)
    return outfit


@router.get("/", response_model=list[OutfitOut])
async def list_outfits(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Outfit).where(Outfit.user_id == user_id))
    return result.scalars().all()


@router.delete("/{outfit_id}", status_code=204)
async def delete_outfit(outfit_id: int, db: AsyncSession = Depends(get_db)):
    outfit = await db.get(Outfit, outfit_id)
    if not outfit:
        raise HTTPException(status_code=404, detail="Outfit not found")
    await db.delete(outfit)
    await db.commit()
