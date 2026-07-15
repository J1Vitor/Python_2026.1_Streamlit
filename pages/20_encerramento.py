import streamlit as st
from components import ui
from utils.qr import gerar_qrcode_base64

ui.load_css()

st.markdown(
    """
    <div class="hero" style="text-align:center; padding: 3.6rem 3rem;">
        <div class="hero-eyebrow">FIM DO SEMINÁRIO</div>
        <h1>Obrigado! 🎈</h1>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2 = st.columns(2)
with c1:
    st.markdown("**📘 Documentação**")
    qr_docs = gerar_qrcode_base64("https://docs.streamlit.io")
    st.markdown(f'<img src="data:image/png;base64,{qr_docs}" width="180"/>', unsafe_allow_html=True)
    st.caption("docs.streamlit.io")
    
with c2:
    st.markdown("**💻 Repositório oficial**")
    qr_git = gerar_qrcode_base64("https://github.com/streamlit/streamlit")
    st.markdown(f'<img src="data:image/png;base64,{qr_git}" width="180"/>', unsafe_allow_html=True)
    st.caption("github.com/streamlit/streamlit")


st.write("")
if st.button("🎈 Comemorar o fim do seminário", type="primary"):
    st.balloons()

ui.footer_nav("Referências", "pages/19_referencias.py")
