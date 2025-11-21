from pydantic import BaseModel
from typing import List


class AISuggestionRequest(BaseModel):
    product_description: str
    target_audience: str


class SuggestionItem(BaseModel):
    headline: str
    subheadline: str
    cta: str


class AISuggestionResponse(BaseModel):
    suggestions: List[SuggestionItem]

