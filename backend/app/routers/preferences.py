from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from app.db.mongo import get_db
from app.dependencies import get_current_user
from app.schemas.preference import PreferencesUpdate

router = APIRouter(prefix="/api/preferences", tags=["Preferences"])

DEFAULTS = {"theme": "system", "notifications": True, "language": "en"}


async def _load(user_id: str) -> dict:
    doc = await get_db()["preferences"].find_one({"user_id": user_id}) or {}
    return {key: doc.get(key, default) for key, default in DEFAULTS.items()}


@router.get("")
async def get_preferences(user: dict = Depends(get_current_user)):
    return await _load(user["id"])


@router.put("")
async def update_preferences(data: PreferencesUpdate, user: dict = Depends(get_current_user)):
    updates = data.model_dump(exclude_unset=True, exclude_none=True)
    updates["updated_at"] = datetime.now(timezone.utc)
    await get_db()["preferences"].update_one(
        {"user_id": user["id"]}, {"$set": updates}, upsert=True
    )
    return await _load(user["id"])