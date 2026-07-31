from sqlalchemy import Column, INTEGER, String, Text
from database import Base

class blog(Base):
    __tablename__ = "blogs"
    id = Column(INTEGER, primary_key=True, index=True)
    title = Column(String)
    content = Column(Text)