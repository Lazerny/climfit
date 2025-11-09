from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_session import create_session
from app.db.wear_events import WearEvent, WearEventItem
from app.schemas.wear_events import WearEventCreate, WearEventOut

router = APIRouter(prefix="/wear-events", tags=["Wear Events"])

async def get_db():
    async with create_session() as session:
        yield session


@router.post("/", response_model=WearEventOut)
async def create_wear_event(data: WearEventCreate, db: AsyncSession = Depends(get_db)):
    event = WearEvent(
        user_id=data.user_id,
        date_worn=data.date_worn,
        outfit_id=data.outfit_id,
        city=data.city,
        temperature_c=data.temperature_c,
        condition=data.condition,
        wind_ms=data.wind_ms,
        notes=data.notes
    )
    db.add(event)
    await db.flush()

    for item_id in data.items:
        link = WearEventItem(event_id=event.id, item_id=item_id)
        db.add(link)

    await db.commit()
    await db.refresh(event)
    return event


@router.get("/", response_model=list[WearEventOut])
async def list_wear_events(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(WearEvent).where(WearEvent.user_id == user_id))
    return result.scalars().all()


@router.delete("/{event_id}", status_code=204)
async def delete_wear_event(event_id: int, db: AsyncSession = Depends(get_db)):
    event = await db.get(WearEvent, event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    await db.delete(event)
    await db.commit()
