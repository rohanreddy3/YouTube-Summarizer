from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)

def extract_video_id(url):
    """Extract video ID from any YouTube URL format"""
    try:
        if "youtu.be/" in url:
            video_id = url.split("youtu.be/")[1]
            return video_id.split("?")[0]
        elif "watch?v=" in url:
            video_id = url.split("watch?v=")[1]
            return video_id.split("&")[0]
        else:
            return None
    except Exception:
        return None

def get_transcript(video_id, max_length=8000):
    from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)

def get_transcript(video_id, max_length=8000):
    try:
        ytt = YouTubeTranscriptApi()
        fetched = ytt.fetch(video_id)
        full_text = " ".join(snippet.text for snippet in fetched)

        if len(full_text) > max_length:
            full_text = full_text[:max_length]

        return full_text

    except TranscriptsDisabled:
        return None, "Transcripts are disabled for this video"
    except NoTranscriptFound:
        return None, "No transcript found for this video"
    except VideoUnavailable:
        return None, "This video is unavailable"
    except Exception as e:
        return None, f"Unexpected error: {e}"
    
def get_transcript_from_url(url):
    """Main function — URL in, transcript text out"""
    video_id = extract_video_id(url)

    if not video_id:
        return None, "Could not extract video ID — check the URL format"

    result = get_transcript(video_id)

    # Handle both return formats
    if isinstance(result, tuple):
        return result    # (None, error_message)
    else:
        return result, None    # (transcript_text, None)