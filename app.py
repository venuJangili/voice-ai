import streamlit as st
import sounddevice as sd
from scipy.io.wavfile import write
import os

from stt import transcribe_audio
from intent import detect_intent
from tools import create_file, write_code, summarize_text, chat_response
from utils import generate_code

st.set_page_config(page_title="Voice AI Agent")

st.title("🎙️ Voice Controlled AI Agent")

# -------- SESSION STATE --------
if "audio_path" not in st.session_state:
    st.session_state.audio_path = None

if "history" not in st.session_state:
    st.session_state.history = []

# -------- MIC INPUT --------
if st.button("🎤 Record Audio"):
    duration = 5
    fs = 44100

    st.info("Recording... Speak now!")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=2)
    sd.wait()

    write("recorded.wav", fs, recording)

    st.success("Recording complete")

    # Save path in session
    st.session_state.audio_path = "recorded.wav"

# -------- FILE UPLOAD --------
uploaded_file = st.file_uploader("Upload Audio", type=["wav", "mp3"])

if uploaded_file is not None:
    with open("uploaded.wav", "wb") as f:
        f.write(uploaded_file.read())

    st.success("File uploaded successfully")

    # Save path in session
    st.session_state.audio_path = "uploaded.wav"

# -------- PROCESS --------
if st.session_state.audio_path:

    try:
        audio_path = st.session_state.audio_path

        # -------- STT --------
        text = transcribe_audio(audio_path)

        if not text.strip():
            st.error("❌ Could not understand audio")
            st.stop()

        st.subheader("📝 Transcription")
        st.write(text)

        st.session_state.history.append(text)

        # -------- INTENT --------
        intent = detect_intent(text)

        st.subheader("🧠 Intent")
        st.write(intent)

        # -------- CONFIRM --------
        if "create_file" in intent or "write_code" in intent:
            confirm = st.button("⚠️ Confirm Action")

            if not confirm:
                st.warning("Please confirm action")
                st.stop()

        st.subheader("⚙️ Action")

        # -------- CREATE FILE --------
        if "create_file" in intent:
            result = create_file("test_file.txt")
            st.success(result)

        # -------- WRITE CODE --------
        elif "write_code" in intent:
            code = generate_code(text)

            st.subheader("💻 Generated Code (Raw)")
            st.write(code)

            st.subheader("💻 Formatted Code")
            st.code(code, language="python")

            result = write_code("code.py", code)
            st.success(result)

        # -------- SUMMARIZE --------
        elif "summarize" in intent:
            result = summarize_text(text)
            st.success(result)

        # -------- CHAT --------
        else:
            result = chat_response(text)
            st.success(result)

        # -------- FILE DEBUG --------
        st.subheader("📂 Files in Output Folder")

        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        output_dir = os.path.join(base_dir, "output")

        if os.path.exists(output_dir):
            files = os.listdir(output_dir)
            st.write(files)
        else:
            st.error("Output folder not found")

    except Exception as e:
        st.error(f"❌ Error: {str(e)}")

# -------- MEMORY --------
st.subheader("🧠 Session History")

if st.session_state.history:
    for i, item in enumerate(st.session_state.history, 1):
        st.write(f"{i}. {item}")
else:
    st.write("No history yet")