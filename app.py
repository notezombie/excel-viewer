import pandas as pd
import streamlit as st

st.title("ดูข้อมูล Excel")
file = st.file_uploader("เลือกไฟล์ Excel", type=["xlsx"])

if file:
    book = pd.ExcelFile(file)
    sheet = st.selectbox("เลือกชีต", book.sheet_names)
    df = book.parse(sheet)

    word = st.text_input("ค้นหา")
    if word:
        match = df.astype(str).apply(
            lambda col: col.str.contains(word, case=False, regex=False)
        )
        df = df[match.any(axis=1)]

    st.write(f"พบ {len(df)} แถว")
    st.dataframe(df)
