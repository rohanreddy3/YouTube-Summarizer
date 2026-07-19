# YouTube Video Summarizer

An AI-powered web app that generates structured summaries
of any YouTube video using LLaMA3 via Groq API.

## Features
- Paste any YouTube URL and get an instant summary
- 3 summary styles — Brief, Detailed, Bullet Points
- Extracts key points, takeaways, and topics covered
- Download summary as a .txt file
- Handles errors gracefully

## Tech Stack
- Python
- Groq API (LLaMA3)
- youtube-transcript-api
- Streamlit
- python-dotenv

## Setup

1. Clone the repo:
   git clone https://github.com/yourusername/youtube-summarizer

2. Install dependencies:
   pip install -r requirements.txt

3. Create a .env file:
   GROQ_API_KEY=your_groq_api_key_here
   Get your free key at: console.groq.com

4. Run the app:
   streamlit run app.py

## How it works
1. User pastes a YouTube URL
2. App extracts the video transcript using youtube-transcript-api
3. Transcript is sent to LLaMA3 via Groq API with a structured prompt
4. AI returns JSON with summary, key points, and takeaways
5. Streamlit displays everything in a clean browser UI

## What I learned
- AI API integration using Groq and LLaMA3
- Prompt engineering for structured JSON output
- Building browser UIs with Streamlit
- Session state management in Streamlit
- YouTube transcript extraction and text processing
- Error handling for real-world API calls