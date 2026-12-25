import streamlit as st
import random
import time
import io
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.lib.utils import simpleSplit

st.set_page_config(
    page_title="AI Face Scanner",
    page_icon="🧬",
    layout="centered"
)

# PDF GENERATOR
def create_pdf(name, desc, tags, photo):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=(420, 595))

    cream = HexColor("#F8F3E9")
    purple = HexColor("#39265E")
    accent = HexColor("#8065A8")
    muted = HexColor("#756B80")

    c.setFillColor(cream)
    c.rect(0, 0, 420, 595, fill=1, stroke=0)

    c.setStrokeColor(accent)
    c.setLineWidth(2)
    c.roundRect(18, 18, 384, 559, 20, fill=0, stroke=1)

    c.setFillColor(purple)
    c.setFont("Helvetica-Bold", 19)
    c.drawCentredString(210, 535, "PERSONALITY CARD")

    c.setFillColor(muted)
    c.setFont("Helvetica", 8)
    c.drawCentredString(210, 516, "AI PERSONALITY LAB  •  SCAN COMPLETE")

    # Uploaded photo
    if photo:
        img = Image.open(io.BytesIO(photo)).convert("RGB")
        img.thumbnail((300, 230))

        image_buffer = io.BytesIO()
        img.save(image_buffer, format="JPEG", quality=90)
        image_buffer.seek(0)

        iw, ih = img.size
        max_w, max_h = 250, 210
        scale = min(max_w / iw, max_h / ih)
        draw_w, draw_h = iw * scale, ih * scale

        c.drawImage(
            ImageReader(image_buffer),
            (420 - draw_w) / 2,
            285,
            width=draw_w,
            height=draw_h,
            preserveAspectRatio=True,
            mask="auto"
        )

    c.setFillColor(purple)
    c.setFont("Helvetica-Bold", 21)
    c.drawCentredString(210, 250, name)

    c.setFillColor(muted)
    c.setFont("Helvetica", 10)

    lines = simpleSplit(desc, "Helvetica", 10, 330)
    y = 222

    for line in lines:
        c.drawCentredString(210, y, line)
        y -= 16

    y -= 12

    for tag in tags:
        width = c.stringWidth(tag, "Helvetica-Bold", 8) + 24
        c.setFillColor(HexColor("#E9DFF2"))
        c.roundRect((420 - width) / 2, y - 3, width, 23, 10, fill=1, stroke=0)
        c.setFillColor(purple)
        c.setFont("Helvetica-Bold", 8)
        c.drawCentredString(210, y + 5, tag)
        y -= 32

    c.setFillColor(accent)
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString(210, 65, "DISCOVER • DREAM • EXPLORE")

    c.setFillColor(muted)
    c.setFont("Helvetica", 7)
    c.drawCentredString(210, 43, "FOR ENTERTAINMENT ONLY • NOT A REAL PSYCHOLOGICAL ASSESSMENT")
    c.drawCentredString(210, 30, "DEVELOPED BY SHEHAD RAZA")

    c.save()
    buffer.seek(0)
    return buffer.getvalue()


# DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(circle at 10% 5%, #E9DDF1 0%, transparent 32%),
        radial-gradient(circle at 90% 90%, #E9E0D2 0%, transparent 35%),
        #F8F4EC;
    color: #39265E;
    font-family: 'DM Sans', sans-serif;
}

header, footer {visibility:hidden}

.block-container {
    max-width: 780px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    text-align: center;
    padding: 35px 10px;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(35px, 7vw, 58px);
    font-weight: 800;
    letter-spacing: 1px;
    color: #39265E;
    margin-bottom: 5px;
}

.hero p {
    color: #8065A8;
    font-size: 11px;
    letter-spacing: 4px;
    font-weight: 700;
}

.glass {
    background: rgba(255,255,255,0.68);
    border: 1px solid rgba(128,101,168,0.2);
    border-radius: 25px;
    padding: 28px;
    box-shadow: 0 15px 45px rgba(57,38,94,0.08);
    backdrop-filter: blur(18px);
}

h3 {
    color: #39265E !important;
    font-family: 'Playfair Display', serif !important;
}

.stMarkdown p, .stCaption {
    color: #756B80;
}

.stButton > button, .stDownloadButton > button {
    width: 100%;
    min-height: 52px;
    border: 0;
    border-radius: 14px;
    background: linear-gradient(110deg, #39265E, #8065A8);
    color: white;
    font-weight: 800;
    letter-spacing: 1px;
    transition: all .3s ease;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 28px #8065A855;
    color: white;
    border: 0;
}

div[data-testid="stFileUploader"] {
    background: #F3EBDD;
    border: 1px solid #D8C8B5;
    border-radius: 18px;
    padding: 18px;
}

div[data-testid="stFileUploader"]:hover {
    background: #EDE1CF;
    border-color: #8065A8;
}

div[data-testid="stFileUploader"] button {
    background: #E8DCC9 !important;
    color: #39265E !important;
    border: 1px solid #CDBBDA !important;
    border-radius: 10px !important;
}

.result {
    text-align: center;
    padding: 35px 20px;
    border-radius: 25px;
    background: linear-gradient(140deg, #FFFFFF, #F0E8F4);
    border: 1px solid #D8C8E4;
    box-shadow: 0 15px 40px #39265E12;
    animation: reveal 1s ease-out;
}

.result h1 {
    font-family: 'Playfair Display', serif;
    color: #39265E;
    font-size: clamp(25px, 6vw, 38px);
}

.result p {
    color: #756B80;
}

.tag {
    display: inline-block;
    background: #E9DFF2;
    border: 1px solid #D6C5E5;
    border-radius: 30px;
    padding: 8px 15px;
    margin: 5px;
    color: #39265E;
    font-size: 12px;
    font-weight: 700;
}

.caption {
    text-align: center;
    color: #958A9D;
    font-size: 10px;
    letter-spacing: 1px;
}

@keyframes reveal {
    from {
        opacity: 0;
        transform: translateY(25px) scale(.97);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
    }
}

@keyframes glow {
    from { box-shadow: 0 0 8px #8065A833; }
    to { box-shadow: 0 0 25px #8065A877; }
}

.scan-text {
    text-align: center;
    color: #8065A8;
    font-weight: 700;
    animation: glow 1s infinite alternate;
}

[data-testid="stProgress"] > div > div {
    background: #8065A8;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero">
    <h1>AI FACE SCANNER</h1>
    <p>DISCOVER YOUR FICTIONAL PERSONALITY</p>
</div>
""", unsafe_allow_html=True)


# MAIN CARD
st.markdown('<div class="glass">', unsafe_allow_html=True)

st.markdown("### ◈ ENTER THE SCANNER")
st.caption("Upload your portrait and unlock a fun personality card.")

file = st.file_uploader(
    "UPLOAD YOUR PORTRAIT",
    type=["jpg", "jpeg", "png"]
)

if file:
    try:
        img = Image.open(file).convert("RGB")
        st.image(img, use_container_width=True)

        if st.button("✦ INITIATE FACE SCAN"):
            progress = st.progress(0)
            status = st.empty()

            for i in range(101):
                progress.progress(i)
                status.markdown(
                    f'<p class="scan-text">SCANNING... {i}%</p>',
                    unsafe_allow_html=True
                )
                time.sleep(0.015)

            status.empty()
            progress.empty()

            result = random.choice([
                (
                    "DREAM CHASER",
                    "Creative mind. Big dreams. Unlimited imagination.",
                    ["CREATIVE", "DREAMER", "VISIONARY"]
                ),
                (
                    "MYSTERY SOUL",
                    "Quiet vibes. Interesting imagination.",
                    ["MYSTERIOUS", "THOUGHTFUL", "UNIQUE"]
                ),
                (
                    "ENERGY MASTER",
                    "Full of enthusiasm and positive vibes.",
                    ["ENERGETIC", "BOLD", "OPTIMISTIC"]
                ),
                (
                    "THE EXPLORER",
                    "Curious mind. Always ready for adventure.",
                    ["CURIOUS", "ADVENTUROUS", "FEARLESS"]
                )
            ])

            st.session_state.result = result
            st.session_state.photo = file.getvalue()
            st.balloons()

    except Exception:
        st.error("Could not read this image. Please upload a valid JPG or PNG.")

if "result" in st.session_state:
    name, desc, tags = st.session_state.result

    st.markdown(f"""
    <div class="result">
        <p style="letter-spacing:4px;color:#8065A8;font-weight:700">
            ✦ SCAN COMPLETE ✦
        </p>
        <h1>{name}</h1>
        <p style="font-size:16px">{desc}</p>
        <br>
        {" ".join(f'<span class="tag">{t}</span>' for t in tags)}
        <br><br>
        <p style="color:#8065A8;letter-spacing:3px;font-size:11px">
            AI PERSONALITY LAB
        </p>
    </div>
    """, unsafe_allow_html=True)

    pdf_file = create_pdf(
        name,
        desc,
        tags,
        st.session_state.get("photo")
    )

    st.download_button(
        label="↓ DOWNLOAD PERSONALITY CARD (PDF)",
        data=pdf_file,
        file_name="AI-Personality-Card.pdf",
        mime="application/pdf"
    )

    st.caption("Your personality card is ready to share!")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<p class="caption">
FOR ENTERTAINMENT ONLY • NOT A REAL PSYCHOLOGICAL ASSESSMENT<br>
DEVELOPED BY SHEHAD RAZA
</p>
""", unsafe_allow_html=True)