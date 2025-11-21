from sqlalchemy import Column, Integer, String, JSON, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Template(Base):
    __tablename__ = "templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    width = Column(Integer, nullable=False)
    height = Column(Integer, nullable=False)
    background_color = Column(String, default="#ffffff")
    default_fonts = Column(JSON, default={})
    text_positions = Column(JSON, default={})
    layout_settings = Column(JSON, default={})
    created_at = Column(DateTime(timezone=True), server_default=func.now())

