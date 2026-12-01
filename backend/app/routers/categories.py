from fastapi import APIRouter, Depends, status

from app.dependencies import get_current_user
from app.schemas.category import CategoryCreate, CategoryUpdate
from app.services import crud

router = APIRouter(prefix="/api/categories", tags=["Categories"])
COLLECTION = "categories"


@router.get("")
async def list_categories(user: dict = Depends(get_current_user)):
    return await crud.list_items(COLLECTION, user["id"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_category(data: CategoryCreate, user: dict = Depends(get_current_user)):
    return await crud.create_item(COLLECTION, user["id"], data.model_dump())


@router.patch("/{category_id}")
async def update_category(category_id: str, data: CategoryUpdate, user: dict = Depends(get_current_user)):
    return await crud.update_item(COLLECTION, user["id"], category_id, data.model_dump(exclude_unset=True))


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(category_id: str, user: dict = Depends(get_current_user)):
    await crud.delete_item(COLLECTION, user["id"], category_id)