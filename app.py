import streamlit as st
from llm import generate_story
from tts import text_to_speech

st.set_page_config(page_title="AI Storytelling Bot", layout="centered")

st.title("📖 AI Storytelling Bot")
st.write("Describe your story idea, characters, and setting.")

user_input = st.text_area(
    "Story Description",
    height=200,
    placeholder="A magical village, a brave girl, an ancient secret..."
)

if st.button("Generate Story"):
    if user_input.strip() == "":
        st.warning("Please enter a story description.")
    else:
        with st.spinner("Creating your story..."):
            story = generate_story(user_input)
            audio_file = text_to_speech(story)

        st.subheader("📜 Story Text")
        st.write(story)

        st.subheader("🔊 Story Audio")
        st.audio(audio_file)
