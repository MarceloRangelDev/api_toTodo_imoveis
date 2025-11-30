from fastapi import APIRouter, Depends, status, HTTPException
from schemas.task import TaskCreate, TaskResponse, TaskUpdate
from database import get_db
from service.task_service import TaskService
from sqlalchemy.orm import Session
from typing import List
from uitls.auth import get_current_user
from models.user import User


router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/create", response_model= TaskResponse, status_code=status.HTTP_201_CREATED, description="Cria uma novo registro de imóveis")
def create_task(task: TaskCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = TaskService.create_task(task, db, current_user.id)
    return task


@router.get("/", response_model= List[TaskResponse], status_code=status.HTTP_200_OK, description="Lista todos imóveis")
def list_all(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return TaskService.list_all(db, current_user.id)


@router.get("/{task_id}", response_model= TaskResponse, status_code=status.HTTP_200_OK, description="Obtém um imóvel pelo ID")
def get_task_by_id(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = TaskService.get_task_by_id(task_id, db, current_user.id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
     

@router.delete("/{task_id}", status_code=status.HTTP_200_OK, description="Deleta um imóveis pelo ID")
def delete_task(task_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = TaskService.delete_task(task_id, db, current_user.id)
    if result is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Imóvel deletada com sucesso", "task": result}


@router.put("/{task_id}", response_model= TaskResponse, status_code=status.HTTP_200_OK, description="Atualiza um imóvel pelo ID")
def update_task(task_id: int, updates: TaskUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = TaskService.get_task_by_id(task_id, db, current_user.id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    updated_task = TaskService.update_task(task, db, updates.dict(exclude_unset=True))
    return updated_task