from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)

    date_of_birth = Column(Date, nullable=False)
    retirement_age = Column(Integer, nullable=False)

    risk_profile = Column(String, nullable=False)  # conservative / moderate / aggressive
    city = Column(String, nullable=False)

    # relationship back to User (optional but clean)
    user = relationship("User", backref="profile")
