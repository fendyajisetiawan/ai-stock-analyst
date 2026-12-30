import streamlit as st

st.set_page_config(
    page_title="AI Stock Analyst",
    page_icon="📈",
    layout="wide"
)

st.title("📈 AI Stock Analyst")
st.subheader("Personal Global Stock & ETF Analysis")

st.write(
    "Selamat datang di aplikasi AI saham pribadi kita!"
)

ticker = st.text_input(
    "Masukkan kode saham atau ETF",
    value="NVDA"
)

if st.button("Analisis Saham"):
    st.success(f"Siap menganalisis {ticker}!")
