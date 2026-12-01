from datetime import datetime, timezone

from fastapi import HTTPException, status
from pymongo import ReturnDocument

from app.db.mongo import get_db
from app.models.common import serialize, to_object_id


def _now() -> datetime:
    return datetime.now(timezone.utc)


async def list_items(collection: str, user_id: str, filters: dict | None = None) -> list[dict]:
    query = {"user_id": user_id, **(filters or {})}
    cursor = get_db()[collection].find(query).sort("created_at", -1)
    return [serialize(doc) async for doc in cursor]


async def create_item(collection: str, user_id: str, data: dict) -> dict:
    doc = {**data, "user_id": user_id, "created_at": _now(), "updated_at": _now()}
    result = await get_db()[collection].insert_one(doc)
    doc["_id"] = result.inserted_id
    return serialize(doc)


async def get_item(collection: str, user_id: str, item_id: str) -> dict:
    doc = await get_db()[collection].find_one(
        {"_id": to_object_id(item_id), "user_id": user_id}
    )
    if doc is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return serialize(doc)


async def update_item(collection: str, user_id: str, item_id: str, data: dict) -> dict:
    if not data:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No fields to update")
    updates = {**data, "updated_at": _now()}
    doc = await get_db()[collection].find_one_and_update(
        {"_id": to_object_id(item_id), "user_id": user_id},
        {"$set": updates},
        return_document=ReturnDocument.AFTER,
    )
    if doc is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return serialize(doc)


async def delete_item(collection: str, user_id: str, item_id: str) -> None:
    result = await get_db()[collection].delete_one(
        {"_id": to_object_id(item_id), "user_id": user_id}
    )
    if result.deleted_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")