from sqlalchemy import Column, Integer, String, Text
from app.database import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    target_language = Column(String(50), nullable=False)
    status = Column(String(20), default="pending")