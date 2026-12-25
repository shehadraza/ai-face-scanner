import streamlit as st
import random, time
from PIL import Image

st.set_page_config(page_title="AI Face Scanner", page_icon="🧬", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=Inter:wght@300;400;600;800&display=swap');

.stApp {
 background: radial-gradient(ellipse at 50% 0%,#25205a 0%,#101020 45%,#080812 100%);
 color:#fff;
 font-family:Inter,sans-serif;
}
header, footer {visibility:hidden}
.block-container {max-width:850px;padding-top:3rem}
.hero {text-align:center;padding:35px 10px}
.hero h1 {
 font-family:Orbitron,sans-serif;font-size:clamp(30px,7vw,58px);
 font-weight:800;letter-spacing:3px;
 background:linear-gradient(90deg,#fff,#9c8bff,#5deaff);
 -webkit-background-clip:text;-webkit-text-fill-color:transparent;
}
.hero p {color:#aaa9d2;letter-spacing:4px;font-size:11px}
.glass {
 background:linear-gradient(135deg,#ffffff12,#ffffff05);
 border:1px solid #ffffff20;border-radius:25px;
 padding:28px;backdrop-filter:blur(18px);
 box-shadow:0 15px 60px #0005;
}
.scan {
 border:1px solid #7d6bff;border-radius:20px;
 box-shadow:0 0 25px #7665ff55;
 animation:pulse 2s infinite alternate;
}
@keyframes pulse {
 from {box-shadow:0 0 10px #7665ff44}
 to {box-shadow:0 0 35px #7665ffbb}
}
.stButton>button {
 width:100%;border:0;border-radius:14px;padding:17px;
 background:linear-gradient(100deg,#7457ff,#24c8e8);
 color:white;font-weight:800;letter-spacing:2px;
 transition:all .3s;
}
.stButton>button:hover {
 transform:translateY(-4px) scale(1.015);
 box-shadow:0 10px 30px #7457ff77;
 color:white;
}
.result {
 text-align:center;padding:38px 20px;border-radius:25px;
 background:linear-gradient(140deg,#24205b,#512c82,#123d62);
 border:1px solid #a99aff66;
 box-shadow:0 0 45px #7657ff33;
 animation:reveal 1s ease-out;
}
@keyframes reveal {
 from {opacity:0;transform:translateY(30px) scale(.96)}
 to {opacity:1;transform:translateY(0) scale(1)}
}
.result h1 {
 font-family:Orbitron,sans-serif;font-size:clamp(24px,6vw,38px);
 color:#b9b1ff;
}
.tag {
 display:inline-block;background:#ffffff18;
 border:1px solid #ffffff30;border-radius:30px;
 padding:8px 15px;margin:5px;color:#d9d4ff;
}
div[data-testid="stFileUploader"] {
 background:#ffffff08;border:1px dashed #887aff;
 border-radius:18px;padding:15px;
}
.caption {text-align:center;color:#777899;font-size:11px}
</style>
""",unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>AI FACE SCANNER</h1>
<p>DISCOVER YOUR FICTIONAL PERSONALITY</p>
</div>
""",unsafe_allow_html=True)

st.markdown('<div class="glass">',unsafe_allow_html=True)
st.markdown("### ◈ ENTER THE SCANNER")
st.caption("Upload your portrait and unlock a fun personality card.")

file=st.file_uploader("UPLOAD YOUR PORTRAIT",type=["jpg","jpeg","png"])

if file:
    img=Image.open(file).convert("RGB")
    st.image(img,use_container_width=True)
    if st.button("✦ INITIATE FACE SCAN"):
        progress=st.progress(0)
        status=st.empty()
        for i in range(101):
            progress.progress(i)
            status.markdown(f"<p style='text-align:center;color:#aaaaff'>SCANNING... {i}%</p>",unsafe_allow_html=True)
            time.sleep(.015)
        status.empty()
        progress.empty()
        result=random.choice([
          ("DREAM CHASER","Creative mind. Big dreams. Unlimited imagination.",["CREATIVE","DREAMER","VISIONARY"]),
          ("MYSTERY SOUL","Quiet vibes. Interesting imagination.",["MYSTERIOUS","THOUGHTFUL","UNIQUE"]),
          ("ENERGY MASTER","Full of enthusiasm and positive vibes.",["ENERGETIC","BOLD","OPTIMISTIC"]),
          ("THE EXPLORER","Curious mind. Always ready for adventure.",["CURIOUS","ADVENTUROUS","FEARLESS"])
        ])
        st.session_state.result=result
        st.balloons()

if "result" in st.session_state:
    name,desc,tags=st.session_state.result
    st.markdown(f"""
    <div class="result">
    <p style="letter-spacing:4px;color:#aaaaff">✦ SCAN COMPLETE ✦</p>
    <h1>{name}</h1>
    <p style="font-size:17px;color:#e3e0ff">{desc}</p>
    <br>
    {" ".join(f'<span class="tag">{t}</span>' for t in tags)}
    <br><br><p style="color:#aaaaff;letter-spacing:3px">AI PERSONALITY LAB</p>
    </div>
    """,unsafe_allow_html=True)

    st.download_button("↓ DOWNLOAD PERSONALITY CARD",f"{name}\\n{desc}\\n{' | '.join(tags)}","personality-card.txt")

    st.caption("Share your result with your friends!")

st.markdown("</div>",unsafe_allow_html=True)
st.markdown('<p class="caption">FOR ENTERTAINMENT ONLY • NOT A REAL PSYCHOLOGICAL ASSESSMENT</p>',unsafe_allow_html=True)