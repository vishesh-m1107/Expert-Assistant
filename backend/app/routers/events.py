from fastapi import APIRouter, Depends, status

from app.dependencies import get_current_user
from app.schemas.event import EventCreate, EventUpdate
from app.services import crud

router = APIRouter(prefix="/api/events", tags=["Events"])
COLLECTION = "events"


@router.get("")
async def list_events(user: dict = Depends(get_current_user)):
    return await crud.list_items(COLLECTION, user["id"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_event(data: EventCreate, user: dict = Depends(get_current_user)):
    return await crud.create_item(COLLECTION, user["id"], data.model_dump())


@router.get("/{event_id}")
async def get_event(event_id: str, user: dict = Depends(get_current_user)):
    return await crud.get_item(COLLECTION, user["id"], event_id)


@router.patch("/{event_id}")
async def update_event(event_id: str, data: EventUpdate, user: dict = Depends(get_current_user)):
    return await crud.update_item(COLLECTION, user["id"], event_id, data.model_dump(exclude_unset=True))


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(event_id: str, user: dict = Depends(get_current_user)):
    await crud.delete_item(COLLECTION, user["id"], event_id)