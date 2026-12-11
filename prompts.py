from pydantic import BaseModel, Field


class GeneratedContent(BaseModel):
    content_type: str = Field(
        description="e.g., blog_post, social_caption, or email"
    )
    brand_tone: str = Field(description="The selected tone of voice")
    headline_or_subject: str = Field(
        description="Catchy title, hook, or email subject line"
    )
    body: str = Field(description="The main generated marketing copy")
    call_to_action: str = Field(
        description="Clear next step or CTA for the reader"
    )
    hashtags_or_keywords: list[str] = Field(
        default_factory=list, description="Relevant tags or keywords"
    )


TONE_GUIDES = {
    "Minimalist & Editorial": (
        "Use crisp, uncluttered language. Avoid hype or exclamation marks. "
        "Let every sentence earn its place with calm confidence."
    ),
    "Warm & Community-Focused": (
        "Sound welcoming, thoughtful, and conversational, like a trusted"
        " friend sharing a meaningful recommendation."
    ),
    "Bold & Promotional": (
        "Use energetic, action-oriented phrasing with a clear sense of"
        " momentum and a direct call to action."
    ),
}

FEW_SHOT_EXAMPLES = """
### Example 1 (social_caption | Minimalist & Editorial)
Input Topic: New release focused on calm reading and thoughtful design.
JSON Output:
{
  "content_type": "social_caption",
  "brand_tone": "Minimalist & Editorial",
  "headline_or_subject": "Quiet hours, revisited.",
  "body": "Some releases are meant for unhurried moments. Clean structure and calm prose come together for readers who value clarity.",
  "call_to_action": "Explore the latest edition online.",
  "hashtags_or_keywords": ["editorial", "minimalist", "newrelease"]
}
"""


def build_prompt(
    content_type: str, brand_tone: str, topic: str, extra_notes: str = ""
) -> str:
  tone_instruction = TONE_GUIDES.get(
      brand_tone, "Keep the tone clear, engaging, and on-brand."
  )
  return f"""You are an expert marketing copywriter using reusable prompt templates.

### Brand Tone Rule
Tone: {brand_tone}
Guidance: {tone_instruction}

### Few-Shot Reference Examples
{FEW_SHOT_EXAMPLES}

### Current Task
Generate a **{content_type}** in the **{brand_tone}** tone.
Topic: {topic}
Additional Context / Constraints: {extra_notes if extra_notes else "None"}

Return ONLY valid JSON matching the requested schema."""

