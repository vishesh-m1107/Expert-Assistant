from fastapi import APIRouter, Depends, Query, status

from app.dependencies import get_current_user
from app.schemas.task import TaskCreate, TaskUpdate
from app.services import crud

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])
COLLECTION = "tasks"


@router.get("")
async def list_tasks(
    task_status: str | None = Query(default=None, alias="status"),
    user: dict = Depends(get_current_user),
):
    filters = {"status": task_status} if task_status else None
    return await crud.list_items(COLLECTION, user["id"], filters)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_task(data: TaskCreate, user: dict = Depends(get_current_user)):
    return await crud.create_item(COLLECTION, user["id"], data.model_dump())


@router.get("/{task_id}")
async def get_task(task_id: str, user: dict = Depends(get_current_user)):
    return await crud.get_item(COLLECTION, user["id"], task_id)


@router.patch("/{task_id}")
async def update_task(task_id: str, data: TaskUpdate, user: dict = Depends(get_current_user)):
    return await crud.update_item(COLLECTION, user["id"], task_id, data.model_dump(exclude_unset=True))


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: str, user: dict = Depends(get_current_user)):
    await crud.delete_item(COLLECTION, user["id"], task_id)