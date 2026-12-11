import json
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import GeneratedContent, TONE_GUIDES, build_prompt

load_dotenv()

st.set_page_config(
    page_title="Reusable Prompt Content Generator",
    page_icon="✍️",
    layout="centered",
)
st.title("✍️ Content Generator with Reusable Prompt Templates")
st.caption(
    "Generate structured marketing copy (JSON + formatted view) across"
    " reusable brand tones."
)

api_key = os.getenv("GEMINI_API_KEY") or st.text_input(
    "Gemini API Key", type="password"
)

col1, col2 = st.columns(2)
with col1:
  content_type = st.selectbox(
      "Content Type",
      ["social_caption", "blog_post", "email"],
  )
with col2:
  brand_tone = st.selectbox(
      "Brand Tone",
      list(TONE_GUIDES.keys()),
  )

topic = st.text_area(
    "Topic / Core Message",
    placeholder=(
        "e.g., Launching a curated collection with a limited early-reader"
        " bundle..."
    ),
    height=100,
)
extra_notes = st.text_input(
    "Optional Constraints / Audience Notes",
    placeholder="e.g., Keep under 120 words, mention launch discount",
)

if st.button("Generate Content", type="primary"):
  if not api_key:
    st.error("Please provide a GEMINI_API_KEY in .env or above.")
  elif not topic.strip():
    st.warning("Please enter a topic first.")
  else:
    prompt_text = build_prompt(
        content_type, brand_tone, topic.strip(), extra_notes.strip()
    )
    with st.spinner("Generating structured content..."):
      client = genai.Client(api_key=api_key)
      response = client.models.generate_content(
          model="gemini-3.5-flash-lite",
          contents=prompt_text,
          config=types.GenerateContentConfig(
              response_mime_type="application/json",
              response_schema=GeneratedContent,
              temperature=0.7,
          ),
      )
    raw_json = json.loads(response.text)
    st.subheader(raw_json.get("headline_or_subject", ""))
    st.write(raw_json.get("body", ""))
    st.info(f"**CTA:** {raw_json.get('call_to_action', '')}")
    st.json(raw_json)