import io
import pdfplumber
import streamlit as st
from gtts import gTTS

st.title("แอปอ่าน PDF")
file = st.file_uploader("เลือกไฟล์ PDF", type=["pdf"])

if file:
    with pdfplumber.open(file) as pdf:
        total = len(pdf.pages)
        page = st.number_input(f"หน้า (1-{total})", 1, total, 1)
        raw = pdf.pages[page - 1].extract_text() or ""

    text = st.text_area("ข้อความในหน้านี้", raw, height=300)

    if not raw:
        st.warning("ไม่พบข้อความ อาจเป็น PDF แบบสแกน")

    if st.button("อ่านออกเสียง") and text.strip():
        with st.spinner("กำลังสร้างเสียง..."):
            audio = io.BytesIO()
            gTTS(text, lang="th").write_to_fp(audio)
        st.audio(audio.getvalue(), format="audio/mp3")
        st.download_button("ดาวน์โหลด MP3", audio.getvalue(), f"page{page}.mp3", "audio/mp3")
