from fastapi import APIRouter, Depends, status

from app.dependencies import get_current_user
from app.schemas.note import NoteCreate, NoteUpdate
from app.services import crud

router = APIRouter(prefix="/api/notes", tags=["Notes"])
COLLECTION = "notes"


@router.get("")
async def list_notes(user: dict = Depends(get_current_user)):
    return await crud.list_items(COLLECTION, user["id"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_note(data: NoteCreate, user: dict = Depends(get_current_user)):
    return await crud.create_item(COLLECTION, user["id"], data.model_dump())


@router.get("/{note_id}")
async def get_note(note_id: str, user: dict = Depends(get_current_user)):
    return await crud.get_item(COLLECTION, user["id"], note_id)


@router.patch("/{note_id}")
async def update_note(note_id: str, data: NoteUpdate, user: dict = Depends(get_current_user)):
    return await crud.update_item(COLLECTION, user["id"], note_id, data.model_dump(exclude_unset=True))


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note(note_id: str, user: dict = Depends(get_current_user)):
    await crud.delete_item(COLLECTION, user["id"], note_id)