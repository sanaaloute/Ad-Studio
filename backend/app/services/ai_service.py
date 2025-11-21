from typing import List
from app.schemas.ai import SuggestionItem
import os
import openai
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", ""))


class AIService:
    @staticmethod
    async def generate_suggestions(
        product_description: str, target_audience: str
    ) -> List[SuggestionItem]:
        """
        Generate 3 ad banner suggestions using OpenAI.
        Returns headline, subheadline, and CTA for each suggestion.
        """
        try:
            prompt = f"""Generate 3 different ad banner suggestions for a product.

Product Description: {product_description}
Target Audience: {target_audience}

For each suggestion, provide:
1. A compelling headline (max 10 words)
2. A supporting subheadline (max 15 words)
3. A clear call-to-action (CTA) button text (max 3 words)

Format your response as JSON with this structure:
{{
  "suggestions": [
    {{
      "headline": "...",
      "subheadline": "...",
      "cta": "..."
    }},
    {{
      "headline": "...",
      "subheadline": "...",
      "cta": "..."
    }},
    {{
      "headline": "...",
      "subheadline": "...",
      "cta": "..."
    }}
  ]
}}

Make the headlines catchy, the subheadlines informative, and the CTAs action-oriented."""

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert copywriter specializing in creating compelling ad banners. Always respond with valid JSON only.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.8,
                max_tokens=500,
            )

            import json

            content = response.choices[0].message.content
            # Try to extract JSON from the response
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()

            data = json.loads(content)
            suggestions = [
                SuggestionItem(**item) for item in data.get("suggestions", [])
            ]

            # Ensure we have exactly 3 suggestions
            while len(suggestions) < 3:
                suggestions.append(
                    SuggestionItem(
                        headline="Amazing Product",
                        subheadline="Discover the difference",
                        cta="Shop Now",
                    )
                )

            return suggestions[:3]

        except Exception as e:
            # Fallback suggestions if AI fails
            print(f"AI Service Error: {e}")
            return [
                SuggestionItem(
                    headline="Transform Your Business",
                    subheadline="Experience the power of innovation",
                    cta="Get Started",
                ),
                SuggestionItem(
                    headline="Unlock Your Potential",
                    subheadline="Join thousands of satisfied customers",
                    cta="Learn More",
                ),
                SuggestionItem(
                    headline="Quality You Can Trust",
                    subheadline="Built for professionals like you",
                    cta="Try Free",
                ),
            ]

