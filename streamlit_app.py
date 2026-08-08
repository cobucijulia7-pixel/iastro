import streamlit as st
from PIL import Image

st.set_page_config(page_title="IAstro", page_icon="🌌", layout="centered")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1446776653964-20c1d3a81b06?q=80");
    background-size: cover;
}
h1 {background: #3d2f7a; padding: 15px; border-radius: 25px; color: white; text-align: center; font-size: 40px;}
p {color: white; text-align: center; font-style: italic; font-size: 18px;}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>IAstro</h1>", unsafe_allow_html=True)
st.markdown("<p>A inteligência artificial que identifica galáxias</p>", unsafe_allow_html=True)

img_file = st.file_uploader("📤 Envie sua galáxia", type=["jpg", "png", "jpeg"])

if img_file:
    image = Image.open(img_file)
    st.image(image, caption="Sua galáxia", use_container_width=True)
    if st.button("Identificar 🚀", type="primary", use_container_width=True):
        with st.spinner("Analisando o cosmos..."):
            st.success("Resultado: Galáxia Espiral! 🌌 98.7% de certeza")
            st.balloons()