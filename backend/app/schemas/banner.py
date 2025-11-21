from pydantic import BaseModel
from typing import Optional


class BannerExportRequest(BaseModel):
    template_id: int
    headline: str
    subheadline: Optional[str] = None
    cta: str
    primary_color: str = "#ffffff"
    secondary_color: str = "#000000"

