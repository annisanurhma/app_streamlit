import streamlit as st

# ------------------ CUSTOM CSS AESTHETIC ------------------
st.markdown("""
    <style>
    body {
        background-color: #FFF6F9;
    }
    .main {
        background-color: #FFF6F9;
    }
    .title {
        font-family: 'Poppins', sans-serif;
        font-size: 36px;
        font-weight: 700;
        color: #FF7DAE;
        text-align: center;
        margin-bottom: -5px;
    }
    .subtitle {
        font-family: 'Poppins', sans-serif;
        font-size: 16px;
        color: #E07A9E;
        text-align: center;
        margin-bottom: 30px;
    }
    .section-title {
        font-family: 'Poppins', sans-serif;
        font-size: 22px;
        font-weight: 600;
        color: #FF8CBF;
        margin-top: 20px;
    }
    .box {
        padding: 15px;
        background-color: #FFE9F0;
        border-radius: 15px;
        margin-bottom: 15px;
        border: 2px solid #FFB9D9;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------ SIDEBAR NAVIGATION ------------------
st.sidebar.title("🌸 Menu")
page = st.sidebar.radio("Pilih Halaman:", 
                        ["Home – Acara & Outfit", 
                         "Cuaca & Outfit", 
                         "Kombinasi Warna"])

# ------------------ PAGE 1: HOME ------------------
if page == "Home – Acara & Outfit":
    st.markdown("<div class='title'>Referensi Outfit Wanita</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>💗 Outfit harian berdasarkan acara yang kamu pilih</div>", unsafe_allow_html=True)

    acara = st.selectbox("✨ Pilih Acara Kamu Hari Ini:", 
                         ["Hangout", "Kuliah", "Kerja", "Kondangan", "Date", "Olahraga"])

    st.markdown("<div class='section-title'>Rekomendasi Outfit:</div>", unsafe_allow_html=True)

    if acara == "Hangout":
        st.markdown("""
        <div class='box'>
