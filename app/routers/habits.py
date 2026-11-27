from fastapi import APIRouter, Depends
from sqlalchemy import select, insert
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Habit
from app.schemas import HabitCreate, HabitOut
from app.deps import get_current_user

router = APIRouter(prefix="/api/habits", tags=["habits"])

@router.get("", response_model=list[HabitOut])
def list_habits(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    stmt = select(Habit).where(Habit.owner_id == user.id)
    return db.execute(stmt).scalars().all()

@router.post("", response_model=HabitOut, status_code=201)
def create_habit(data: HabitCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    habit = db.execute(
        insert(Habit)
        .values(**data.model_dump(), owner_id=user.id)
        .returning(Habit)
    ).scalar_one()
    db.commit()
    return habit
