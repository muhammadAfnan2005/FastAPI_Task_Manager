from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class db_task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key = True, index = True)
    title = Column(String, index = True)
    description = Column(String, nullable = True)
    is_completed = Column(Boolean, default = False)
