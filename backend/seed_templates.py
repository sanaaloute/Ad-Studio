"""
Seed script to populate the database with banner templates.
Run this after the database is set up.
"""
import sys
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models.template import Template
from app.models import Base

# Create tables
Base.metadata.create_all(bind=engine)

db: Session = SessionLocal()


def seed_templates():
    templates = [
        {
            "name": "Modern Hero Banner",
            "width": 1200,
            "height": 600,
            "background_color": "#1a1a2e",
            "default_fonts": {
                "headline": {"size": 48, "weight": "bold"},
                "subheadline": {"size": 32, "weight": "normal"},
                "cta": {"size": 24, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "right"},
        },
        {
            "name": "Classic Business",
            "width": 1200,
            "height": 600,
            "background_color": "#ffffff",
            "default_fonts": {
                "headline": {"size": 52, "weight": "bold"},
                "subheadline": {"size": 28, "weight": "normal"},
                "cta": {"size": 22, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 300, "y": 180},
                "subheadline": {"x": 300, "y": 260},
                "cta": {"x": 300, "y": 380},
            },
            "layout_settings": {"text_align": "left", "image_position": "right"},
        },
        {
            "name": "Bold Gradient",
            "width": 1200,
            "height": 600,
            "background_color": "#667eea",
            "default_fonts": {
                "headline": {"size": 56, "weight": "bold"},
                "subheadline": {"size": 30, "weight": "normal"},
                "cta": {"size": 26, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 190},
                "subheadline": {"x": 600, "y": 270},
                "cta": {"x": 600, "y": 410},
            },
            "layout_settings": {"text_align": "center", "image_position": "left"},
        },
        {
            "name": "Minimal Clean",
            "width": 1200,
            "height": 600,
            "background_color": "#f8f9fa",
            "default_fonts": {
                "headline": {"size": 44, "weight": "bold"},
                "subheadline": {"size": 26, "weight": "normal"},
                "cta": {"size": 20, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "center"},
        },
        {
            "name": "Dark Premium",
            "width": 1200,
            "height": 600,
            "background_color": "#0f0f23",
            "default_fonts": {
                "headline": {"size": 50, "weight": "bold"},
                "subheadline": {"size": 28, "weight": "normal"},
                "cta": {"size": 24, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "right"},
        },
        {
            "name": "Vibrant Energy",
            "width": 1200,
            "height": 600,
            "background_color": "#ff6b6b",
            "default_fonts": {
                "headline": {"size": 54, "weight": "bold"},
                "subheadline": {"size": 30, "weight": "normal"},
                "cta": {"size": 26, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 180},
                "subheadline": {"x": 600, "y": 260},
                "cta": {"x": 600, "y": 420},
            },
            "layout_settings": {"text_align": "center", "image_position": "left"},
        },
        {
            "name": "Professional Blue",
            "width": 1200,
            "height": 600,
            "background_color": "#2c3e50",
            "default_fonts": {
                "headline": {"size": 48, "weight": "bold"},
                "subheadline": {"size": 32, "weight": "normal"},
                "cta": {"size": 24, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 300, "y": 200},
                "subheadline": {"x": 300, "y": 280},
                "cta": {"x": 300, "y": 400},
            },
            "layout_settings": {"text_align": "left", "image_position": "right"},
        },
        {
            "name": "Elegant White",
            "width": 1200,
            "height": 600,
            "background_color": "#ffffff",
            "default_fonts": {
                "headline": {"size": 46, "weight": "bold"},
                "subheadline": {"size": 28, "weight": "normal"},
                "cta": {"size": 22, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "center"},
        },
        {
            "name": "Tech Modern",
            "width": 1200,
            "height": 600,
            "background_color": "#0a0e27",
            "default_fonts": {
                "headline": {"size": 52, "weight": "bold"},
                "subheadline": {"size": 30, "weight": "normal"},
                "cta": {"size": 26, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 190},
                "subheadline": {"x": 600, "y": 270},
                "cta": {"x": 600, "y": 410},
            },
            "layout_settings": {"text_align": "center", "image_position": "right"},
        },
        {
            "name": "Warm Sunset",
            "width": 1200,
            "height": 600,
            "background_color": "#ff9a56",
            "default_fonts": {
                "headline": {"size": 50, "weight": "bold"},
                "subheadline": {"size": 28, "weight": "normal"},
                "cta": {"size": 24, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "left"},
        },
        {
            "name": "Cool Mint",
            "width": 1200,
            "height": 600,
            "background_color": "#4ecdc4",
            "default_fonts": {
                "headline": {"size": 48, "weight": "bold"},
                "subheadline": {"size": 32, "weight": "normal"},
                "cta": {"size": 24, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "right"},
        },
        {
            "name": "Sophisticated Gray",
            "width": 1200,
            "height": 600,
            "background_color": "#34495e",
            "default_fonts": {
                "headline": {"size": 46, "weight": "bold"},
                "subheadline": {"size": 28, "weight": "normal"},
                "cta": {"size": 22, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 300, "y": 200},
                "subheadline": {"x": 300, "y": 280},
                "cta": {"x": 300, "y": 400},
            },
            "layout_settings": {"text_align": "left", "image_position": "right"},
        },
        {
            "name": "Bright Yellow",
            "width": 1200,
            "height": 600,
            "background_color": "#f1c40f",
            "default_fonts": {
                "headline": {"size": 54, "weight": "bold"},
                "subheadline": {"size": 30, "weight": "normal"},
                "cta": {"size": 26, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 180},
                "subheadline": {"x": 600, "y": 260},
                "cta": {"x": 600, "y": 420},
            },
            "layout_settings": {"text_align": "center", "image_position": "left"},
        },
        {
            "name": "Ocean Blue",
            "width": 1200,
            "height": 600,
            "background_color": "#3498db",
            "default_fonts": {
                "headline": {"size": 50, "weight": "bold"},
                "subheadline": {"size": 28, "weight": "normal"},
                "cta": {"size": 24, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "right"},
        },
        {
            "name": "Forest Green",
            "width": 1200,
            "height": 600,
            "background_color": "#27ae60",
            "default_fonts": {
                "headline": {"size": 48, "weight": "bold"},
                "subheadline": {"size": 32, "weight": "normal"},
                "cta": {"size": 24, "weight": "bold"},
            },
            "text_positions": {
                "headline": {"x": 600, "y": 200},
                "subheadline": {"x": 600, "y": 280},
                "cta": {"x": 600, "y": 400},
            },
            "layout_settings": {"text_align": "center", "image_position": "left"},
        },
    ]

    for template_data in templates:
        existing = db.query(Template).filter(Template.name == template_data["name"]).first()
        if not existing:
            template = Template(**template_data)
            db.add(template)
            print(f"Added template: {template_data['name']}")
        else:
            print(f"Template already exists: {template_data['name']}")

    db.commit()
    print("Templates seeded successfully!")


if __name__ == "__main__":
    seed_templates()
    db.close()

