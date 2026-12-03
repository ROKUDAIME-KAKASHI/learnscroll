import streamlit as st
from pathlib import Path
from engine.rendering.pipeline import run_pipeline

st.set_page_config(page_title="Free Local AI Explainer Engine", page_icon="🎬", layout="centered")
st.title("Free Local AI Explainer Video Engine")
st.caption("100% local · Kokoro-82M TTS · Procedural Music · 1080×1920 30fps MP4")

topic = st.text_input("Topic", value="How Does the Human Brain Store Memories?")
col1, col2 = st.columns(2)
with col1:
    duration = st.selectbox("Duration (sec)", [30, 45, 60, 90], index=1)
    voice = st.selectbox("Kokoro Voice", ["af_heart", "af_bella", "am_adam", "am_michael"])
with col2:
    mood = st.selectbox("Music Mood", ["curiosity", "scientific", "ambient", "educational", "documentary"])
    prefer_kokoro = st.checkbox("Use Kokoro-82M (uncheck for fast SAPI)", value=True)
    engine = st.selectbox("Visual engine", ["hyperframes", "pillow"],
                          help="pillow: fast Python renderer. hyperframes: HTML/GSAP/Three.js scenes in headless Chrome (slower, best looking).")

if st.button("Generate 1080×1920 Explainer Video", type="primary"):
    log_box = st.empty()
    logs = []

    def on_progress(msg: str):
        logs.append(msg)
        log_box.code("\n".join(logs))

    with st.spinner("Rendering scenes locally..."):
        res = run_pipeline(
            topic=topic,
            duration_target=duration,
            voice=voice,
            mood=mood,
            prefer_kokoro=prefer_kokoro,
            progress_cb=on_progress,
            engine=engine,
        )

    st.success(f"Exported: {res['mp4_path']} ({res['qc']['duration_sec']}s, {res['qc']['size_kb']} KB)")
    st.video(res["mp4_path"])
    srt_text = Path(res["srt_path"]).read_text(encoding="utf-8")
    st.download_button("Download .srt Subtitles", srt_text, file_name=Path(res["srt_path"]).name)
