from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.template import Template
from app.schemas.banner import BannerExportRequest
from app.services.banner_service import BannerService
from app.utils.auth import get_current_user
from app.models.user import User
from io import BytesIO

router = APIRouter()


@router.post("/export")
async def export_banner(
    template_id: int,
    headline: str,
    subheadline: str = None,
    cta: str = "Get Started",
    primary_color: str = "#ffffff",
    secondary_color: str = "#000000",
    image_file: UploadFile = File(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    # Get template
    template = db.query(Template).filter(Template.id == template_id).first()
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Template not found",
        )

    # Process image if provided
    product_image = None
    if image_file:
        image_bytes = await image_file.read()
        product_image = BytesIO(image_bytes)

    # Create banner
    banner_bytes = BannerService.create_banner(
        template=template,
        headline=headline,
        subheadline=subheadline,
        cta=cta,
        primary_color=primary_color,
        secondary_color=secondary_color,
        product_image=product_image,
    )

    return StreamingResponse(
        banner_bytes,
        media_type="image/png",
        headers={"Content-Disposition": "attachment; filename=banner.png"},
    )

