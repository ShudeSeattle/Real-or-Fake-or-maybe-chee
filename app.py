import streamlit as st
import time
import random

# --- PAGE CONFIG ---
st.set_page_config(page_title="Real or Fake", page_icon="😎")

# --- STYLE ---
st.title("😎 チー脱却プロジェクト：Real or Fake")
st.markdown("### Level 1: Train Mission (English Brain)")
st.write("---")

cliches = [
    "The grass is always greener on the other side.",
    "Better late than never.",
    "No pain, no gain.",
    "Actions speak louder than words.",
    "When in Rome, do as the Romans do.",
    "Don't judge a book by its cover."
]

# --- 1. PHOTO MISSION (TRAIN FRIENDLY) ---
st.header("📸 Photo Mission")
st.write("Upload a photo from your gallery. Is your life Real or Fake?")

# This replaces the camera so Hayato doesn't have to show his face on the train
img_file = st.file_uploader("Choose a photo", type=['png', 'jpg', 'jpeg'])

if img_file:
    with st.spinner(f"Analyzing... '{random.choice(cliches)}'"):
        time.sleep(1)
    st.image(img_file, caption="Your Reality", use_container_width=True)
    st.info("💡 Describe this scene in English. No Japanese allowed.")
    user_thought = st.text_input("Your English output:")
    if user_thought:
        st.success(f"Feedback: '{random.choice(cliches)}'")

st.write("---")

# --- 2. MENTAL CHECK ---
st.header("💭 Mental Check")
status = st.select_slider("Choose your vibe:", options=["Average", "Chasing", "Grinding", "Winning", "Real"])

if st.button("Message from Seattle"):
    st.write(f"🔊 『Yo. Remember... {random.choice(cliches)}』")

if st.button("Complete Today's Task"):
    st.balloons()
    st.write("### Mission Accomplished.")

st.write("---")
st.caption("Nexus Seattle | For Hayato on the go")