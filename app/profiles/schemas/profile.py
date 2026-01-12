from datetime import date
from pydantic import BaseModel


class UserProfileCreate(BaseModel):
    date_of_birth: date
    retirement_age: int
    risk_profile: str  # conservative / moderate / aggressive
    city: str


class UserProfileResponse(UserProfileCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True
