from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def parse_ai_json(raw_text):
    """Safely parse JSON from AI response"""
    try:
        cleaned = raw_text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        cleaned = cleaned.strip()
        return json.loads(cleaned), None
    except json.JSONDecodeError as e:
        return None, f"Failed to parse AI response: {e}"

def summarize_transcript(transcript, style="Detailed"):
    """Send transcript to Groq AI and get structured summary"""

    # Adjust prompt based on style
    if style == "Brief":
        format_instruction = """
{
  "title": "guessed video title",
  "summary": "1-2 sentence summary",
  "key_points": ["point 1", "point 2", "point 3"],
  "takeaways": ["takeaway 1", "takeaway 2"],
  "topics_covered": ["topic 1", "topic 2"]
}"""

    elif style == "Bullet Points":
        format_instruction = """
{
  "title": "guessed video title",
  "summary": "brief overview in 1 sentence",
  "key_points": ["point 1", "point 2", "point 3", "point 4", "point 5", "point 6", "point 7"],
  "takeaways": ["takeaway 1", "takeaway 2", "takeaway 3"],
  "topics_covered": ["topic 1", "topic 2", "topic 3", "topic 4"]
}"""

    else:    # Detailed
        format_instruction = """
{
  "title": "guessed video title",
  "summary": "comprehensive 3-4 sentence summary",
  "key_points": ["point 1", "point 2", "point 3", "point 4", "point 5"],
  "takeaways": ["takeaway 1", "takeaway 2", "takeaway 3"],
  "topics_covered": ["topic 1", "topic 2", "topic 3"],
  "target_audience": "who this video is for"
}"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": """You are an expert video content analyst.
Extract key information from video transcripts clearly and accurately.
Always respond with valid JSON only.
Never add markdown formatting or extra text outside the JSON."""
                },
                {
                    "role": "user",
                    "content": f"""Analyze this YouTube video transcript and return a structured summary.

Transcript:
{transcript}

Return ONLY this JSON structure (no extra text):
{format_instruction}"""
                }
            ],
            temperature=0.3,
            max_tokens=1000
        )

        raw = response.choices[0].message.content
        return parse_ai_json(raw)

    except Exception as e:
        return None, f"AI call failed: {e}"