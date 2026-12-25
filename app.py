import streamlit as st
import cv2, random
from PIL import Image

st.set_page_config(page_title="AI Face Scanner", page_icon="🧬")
st.markdown("<h1 style='text-align:center'>🧬 AI FACE SCANNER</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center'>Discover your fictional personality</p>", unsafe_allow_html=True)

file = st.file_uploader("Upload your face", type=["jpg","png","jpeg"])

if file:
    img = Image.open(file).convert("RGB")
    st.image(img, use_container_width=True)
    if st.button("⚡ SCAN MY FACE"):
        face = random.choice([
            ("DREAM CHASER", "Creative mind. Big dreams. Unlimited imagination."),
            ("MYSTERY SOUL", "Quiet vibes. Interesting imagination."),
            ("ENERGY MASTER", "Full of enthusiasm and positive vibes."),
            ("THE EXPLORER", "Curious mind. Always ready for adventure.")
        ])
        st.balloons()
        st.markdown(f"""
        <div style="background:linear-gradient(135deg,#17152f,#542b83);
        padding:35px;border-radius:25px;text-align:center;color:white">
        <h2>✨ YOUR PERSONALITY</h2>
        <h1>{face[0]}</h1><p>{face[1]}</p>
        <h3>AI PERSONALITY LAB</h3></div>
        """, unsafe_allow_html=True)