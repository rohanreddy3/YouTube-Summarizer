import streamlit as st
from transcript import get_transcript_from_url
from groq_helper import summarize_transcript

# ─── Page Config ──────────────────────────────────
st.set_page_config(
    page_title="YouTube Video Summarizer",
    page_icon="🎥",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ─── Session State ────────────────────────────────
if "summary" not in st.session_state:
    st.session_state.summary = None
if "transcript" not in st.session_state:
    st.session_state.transcript = None
if "error" not in st.session_state:
    st.session_state.error = None

# ─── Header ───────────────────────────────────────
st.title("🎥 YouTube Video Summarizer")
st.write("Paste any YouTube URL and get an AI-powered summary in seconds.")
st.write("Powered by **LLaMA3** via Groq API")
st.divider()

# ─── Input ────────────────────────────────────────
url = st.text_input(
    "YouTube URL:",
    placeholder="https://www.youtube.com/watch?v=..."
)

style = st.selectbox(
    "Summary Style:",
    ["Detailed", "Brief", "Bullet Points"]
)

summarize_clicked = st.button("🎬 Summarize Video", type="primary")

# ─── Processing ───────────────────────────────────
if summarize_clicked:
    st.session_state.summary = None
    st.session_state.transcript = None
    st.session_state.error = None

    if not url:
        st.session_state.error = "Please paste a YouTube URL first"

    elif "youtube.com" not in url and "youtu.be" not in url:
        st.session_state.error = "Please enter a valid YouTube URL"

    else:
        with st.spinner("Step 1/2 — Extracting transcript..."):
            transcript, error = get_transcript_from_url(url)

        if error:
            st.session_state.error = error
        else:
            st.session_state.transcript = transcript
            with st.spinner("Step 2/2 — AI is analyzing the video..."):
                summary, error = summarize_transcript(transcript, style)

            if error:
                st.session_state.error = error
            else:
                st.session_state.summary = summary

# ─── Error ────────────────────────────────────────
if st.session_state.error:
    st.error(f"✗ {st.session_state.error}")

# ─── Results ──────────────────────────────────────
if st.session_state.summary:
    data = st.session_state.summary
    st.divider()

    st.subheader(f"📹 {data.get('title', 'Video Summary')}")
    st.divider()

    # Summary
    st.subheader("📝 Summary")
    st.write(data.get("summary", ""))

    # Key Points
    if data.get("key_points"):
        st.subheader("🔑 Key Points")
        for point in data["key_points"]:
            st.write(f"• {point}")

    # Takeaways
    if data.get("takeaways"):
        st.subheader("💡 Main Takeaways")
        for takeaway in data["takeaways"]:
            st.write(f"→ {takeaway}")

    # Topics + Audience
    col1, col2 = st.columns(2)
    with col1:
        if data.get("topics_covered"):
            st.subheader("📚 Topics Covered")
            for topic in data["topics_covered"]:
                st.write(f"• {topic}")
    with col2:
        if data.get("target_audience"):
            st.subheader("👥 Target Audience")
            st.write(data["target_audience"])

    # Stats
    if st.session_state.transcript:
        st.divider()
        word_count = len(st.session_state.transcript.split())
        char_count = len(st.session_state.transcript)
        c1, c2 = st.columns(2)
        with c1:
            st.metric("Transcript Words", f"{word_count:,}")
        with c2:
            st.metric("Transcript Characters", f"{char_count:,}")

    # Download button
    output_text = f"""
VIDEO SUMMARY
=============
Title: {data.get('title', '')}

SUMMARY
-------
{data.get('summary', '')}

KEY POINTS
----------
{chr(10).join(f'• {p}' for p in data.get('key_points', []))}

TAKEAWAYS
---------
{chr(10).join(f'→ {t}' for t in data.get('takeaways', []))}

TOPICS COVERED
--------------
{chr(10).join(f'• {t}' for t in data.get('topics_covered', []))}
"""
    st.download_button(
        label="📥 Download Summary as .txt",
        data=output_text,
        file_name="video_summary.txt",
        mime="text/plain"
    )

    # Raw transcript
    with st.expander("Show raw transcript"):
        st.write(st.session_state.transcript[:2000] + "...")

# ─── Footer ───────────────────────────────────────
st.divider()
st.caption("Built with Python • Groq API • LLaMA3 • Streamlit")