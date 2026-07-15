import streamlit as st
from components import ui

ui.load_css()

# ---------- Capa da apresentação ----------
st.markdown(
    """
    <div class="hero" style="text-align:center; padding: 4.2rem 3rem;">
        <div class="hero-eyebrow">UNIVERSIDADE FEDERAL DA PARAÍBA · PPGECAM</div>
        <h1 style="font-size: 3rem;">Streamlit, apresentado em Streamlit</h1>
        <p style="margin: 0 auto;">
            Linguagem de Programação 2026.1 — Programa de Pós-Graduação em
            Engenharia Civil e Ambiental (PPGECAM/UFPB).
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Informações do seminário ----------
c1, c2 = st.columns(2)
with c1:
    ui.info_card("📘", "Disciplina", "Linguagem de Programação 2026.1", "accent")
    st.write("")
    ui.info_card("👨‍🏫", "Professor", "Cristiano Almeida", "teal")
with c2:
    ui.info_card("🎓", "Programa", "PPGECAM — Pós-Graduação em Engenharia Civil e Ambiental, UFPB", "amber")
    st.write("")
    ui.info_card("🎈", "Biblioteca apresentada", "Streamlit", "accent")

st.write("")

# ---------- Integrantes ----------
st.markdown("<div class='foot-nav'></div>", unsafe_allow_html=True)
st.caption("Integrantes do grupo")
nomes = st.columns(3)
for col, nome in zip(nomes, ["Kamillo de Souza", "João Vitor Lima", "Alaine de S. Pereira"]):
    with col:
        st.markdown(f"<div class='info-card'><h4>{nome}</h4><p>PPGECAM/UFPB</p></div>", unsafe_allow_html=True)

ui.footer_nav(next_label="O que é o Streamlit", next_page="pages/02_o_que_e.py")
