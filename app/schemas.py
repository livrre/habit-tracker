from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=4)

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str

class HabitCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    target_days: int = Field(default=21, ge=1)

class HabitOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    target_days: int
    is_done_today: bool
