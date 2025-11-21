from pydantic import BaseModel
from typing import List, Dict, Any
from datetime import datetime


class TemplateResponse(BaseModel):
    id: int
    name: str
    width: int
    height: int
    background_color: str
    default_fonts: Dict[str, Any]
    text_positions: Dict[str, Any]
    layout_settings: Dict[str, Any]
    created_at: datetime

    class Config:
        from_attributes = True


class TemplateList(BaseModel):
    templates: List[TemplateResponse]

