from bson import ObjectId
from bson.errors import InvalidId
from fastapi import HTTPException, Request, status

from app.core.security import decode_access_token
from app.db.mongo import get_db
from app.models.common import serialize


async def get_current_user(request: Request) -> dict:
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated"
    )

    token = request.cookies.get("access_token")
    if not token:
        raise unauthorized

    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        raise unauthorized

    try:
        user_oid = ObjectId(payload["sub"])
    except (InvalidId, TypeError):
        raise unauthorized

    user = await get_db()["users"].find_one({"_id": user_oid})
    if user is None:
        raise unauthorized

    user.pop("password_hash", None)
    return serialize(user)