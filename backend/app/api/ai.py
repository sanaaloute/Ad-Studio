from fastapi import APIRouter, Depends
from app.schemas.ai import AISuggestionRequest, AISuggestionResponse
from app.services.ai_service import AIService
from app.utils.auth import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/suggestions", response_model=AISuggestionResponse)
async def get_ai_suggestions(
    request: AISuggestionRequest,
    current_user: User = Depends(get_current_user),
):
    suggestions = await AIService.generate_suggestions(
        request.product_description, request.target_audience
    )
    return AISuggestionResponse(suggestions=suggestions)

