import streamlit as st
from utils.file_handler import save_audio
from utils.transcriber import transcribe_audio
from utils.semantic import calculate_similarity
from utils.audio_features import extract_audio_features

st.title("Voice-Based Concept Understanding Analyser (VBCUA)")

uploaded_file = st.file_uploader(
    "Upload an audio file",
    type=["wav", "mp3", "m4a"]
)

reference_text = st.text_area("Enter the Reference Concept")

if uploaded_file is not None:

    # Save uploaded audio
    audio_path = save_audio(uploaded_file)

    st.success("Audio uploaded successfully!")

    # Play audio
    st.audio(uploaded_file)

    # Transcribe
    transcript = transcribe_audio(audio_path)

    st.subheader("Transcript")
    st.write(transcript)

    # Audio Features
    features = extract_audio_features(audio_path)

    st.subheader("Audio Features")
    st.write(features)

    # Semantic Similarity
    if reference_text:
        similarity = calculate_similarity(reference_text, transcript)

        st.subheader("Semantic Similarity")
        st.write(f"{similarity * 100:.2f}%")