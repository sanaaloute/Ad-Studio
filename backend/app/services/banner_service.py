from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
from typing import Optional
from app.models.template import Template
from sqlalchemy.orm import Session
import os


class BannerService:
    @staticmethod
    def create_banner(
        template: Template,
        headline: str,
        subheadline: Optional[str],
        cta: str,
        primary_color: str,
        secondary_color: str,
        product_image: Optional[BytesIO] = None,
    ) -> BytesIO:
        """
        Create a banner image using Pillow.
        Returns PNG bytes.
        """
        # Create base image
        img = Image.new("RGB", (template.width, template.height), template.background_color)
        draw = ImageDraw.Draw(img)

        # Try to load fonts, fallback to default if not available
        try:
            headline_font = ImageFont.truetype("arial.ttf", 48)
            subheadline_font = ImageFont.truetype("arial.ttf", 32)
            cta_font = ImageFont.truetype("arial.ttf", 24)
        except:
            try:
                headline_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
                subheadline_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
                cta_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
            except:
                headline_font = ImageFont.load_default()
                subheadline_font = ImageFont.load_default()
                cta_font = ImageFont.load_default()

        # Get text positions from template or use defaults
        positions = template.text_positions or {}
        headline_pos = positions.get("headline", {"x": template.width // 2, "y": template.height // 3})
        subheadline_pos = positions.get("subheadline", {"x": template.width // 2, "y": template.height // 2})
        cta_pos = positions.get("cta", {"x": template.width // 2, "y": int(template.height * 0.7)})

        # Draw product image if provided
        if product_image:
            try:
                product_img = Image.open(product_image)
                # Resize product image to fit (max 40% of banner width)
                max_width = int(template.width * 0.4)
                max_height = int(template.height * 0.6)
                product_img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
                
                # Position product image on the right side
                img_x = template.width - product_img.width - 40
                img_y = (template.height - product_img.height) // 2
                img.paste(product_img, (img_x, img_y), product_img if product_img.mode == "RGBA" else None)
            except Exception as e:
                print(f"Error processing product image: {e}")

        # Draw headline
        headline_bbox = draw.textbbox((0, 0), headline, font=headline_font)
        headline_width = headline_bbox[2] - headline_bbox[0]
        headline_x = headline_pos.get("x", template.width // 2) - headline_width // 2
        headline_y = headline_pos.get("y", template.height // 3)
        draw.text(
            (headline_x, headline_y),
            headline,
            fill=secondary_color,
            font=headline_font,
        )

        # Draw subheadline
        if subheadline:
            subheadline_bbox = draw.textbbox((0, 0), subheadline, font=subheadline_font)
            subheadline_width = subheadline_bbox[2] - subheadline_bbox[0]
            subheadline_x = subheadline_pos.get("x", template.width // 2) - subheadline_width // 2
            subheadline_y = subheadline_pos.get("y", template.height // 2)
            draw.text(
                (subheadline_x, subheadline_y),
                subheadline,
                fill=secondary_color,
                font=subheadline_font,
            )

        # Draw CTA button
        cta_bbox = draw.textbbox((0, 0), cta, font=cta_font)
        cta_width = cta_bbox[2] - cta_bbox[0] + 40
        cta_height = cta_bbox[3] - cta_bbox[1] + 20
        cta_x = cta_pos.get("x", template.width // 2) - cta_width // 2
        cta_y = cta_pos.get("y", int(template.height * 0.7))

        # Draw button background
        draw.rectangle(
            [(cta_x, cta_y), (cta_x + cta_width, cta_y + cta_height)],
            fill=primary_color,
            outline=secondary_color,
            width=2,
        )

        # Draw CTA text
        cta_text_x = cta_x + 20
        cta_text_y = cta_y + 10
        draw.text(
            (cta_text_x, cta_text_y),
            cta,
            fill=secondary_color,
            font=cta_font,
        )

        # Convert to bytes
        output = BytesIO()
        img.save(output, format="PNG")
        output.seek(0)
        return output

