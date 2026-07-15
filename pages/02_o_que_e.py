import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "CONCEITO",
    "O que é o Streamlit?",
    "Um framework Python de código aberto para transformar scripts em aplicações web de dados — sem HTML, CSS ou JavaScript.",
)

st.markdown(
    """
**Streamlit** é uma biblioteca Python de código aberto voltada para times de ciência de
dados e machine learning que precisam transformar um script de análise em uma
**aplicação web interativa**, sem escrever front-end tradicional.
    """
)
st.markdown(
    ui.pill("Código aberto") + ui.pill("Python puro", "teal") + ui.pill("Sem front-end", "slate"),
    unsafe_allow_html=True,
)

tab1, tab2, tab3 = st.tabs(["📜 História", "🏢 Empresa & aquisição", "🔢 Principais versões"])

with tab1:
    st.markdown("<div class='timeline'>", unsafe_allow_html=True)
    ui.timeline_item("2018", "O início", "Adrien Treuille, Amanda Kelly e Thiago Teixeira começam a desenvolver o Streamlit para resolver um problema pessoal: prototipar interfaces de machine learning rapidamente.")
    ui.timeline_item("2018–2019", "Desenvolvimento fechado", "Cerca de um ano dedicado a simplificar a criação de apps de dados em Python, testado internamente com times de ML.")
    ui.timeline_item("Out/2019", "Lançamento público", "O Streamlit é lançado publicamente para a comunidade de dados, com forte adoção entre cientistas de dados.")
    ui.timeline_item("2020–2021", "Crescimento da comunidade", "Explosão de uso durante a pandemia — dashboards de COVID-19 feitos em Streamlit se tornaram populares. Surge o Community Cloud para deploy gratuito.")
    ui.timeline_item("Mar/2022", "Aquisição pela Snowflake", "A Snowflake adquire o Streamlit por cerca de US$ 800 milhões, integrando-o à sua plataforma de dados na nuvem.")
    ui.timeline_item("2023–2026", "Maturidade", "Chegada de recursos nativos como st.navigation, st.dialog, st.fragment e melhor suporte a apps multipágina — o próprio motor usado nesta apresentação.")
    st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    c1, c2 = st.columns(2)
    with c1:
        ui.info_card("🏢", "Streamlit Inc.", "Empresa fundada pelos criadores em San Francisco, EUA, para sustentar o desenvolvimento da biblioteca open source.", "accent")
    with c2:
        ui.info_card("❄️", "Snowflake", "Desde 2022, o Streamlit faz parte do ecossistema Snowflake, permitindo publicar apps de dados diretamente sobre dados corporativos na nuvem.", "teal")
    ui.callout("A biblioteca em si continua open source (licença Apache 2.0) — a aquisição financiou o time, não fechou o código.", "good")

with tab3:
    import pandas as pd
    versoes = pd.DataFrame({
        "Versão": ["0.x (2019)", "1.0 (2021)", "1.20+ (2023)", "1.30+ (2024)", "1.4x–1.5x (2025-26)"],
        "Destaque": [
            "Primeiras APIs públicas: st.write, st.slider, cache básico",
            "API estável, session_state consolidado",
            "st.data_editor, layout com colunas avançado, temas",
            "st.dialog, st.fragment, reatividade parcial (sem rerun total)",
            "st.navigation / st.Page nativos — apps multipágina profissionais",
        ],
    })
    st.dataframe(versoes, hide_index=True, width='stretch')

ui.footer_nav("Início", "pages/01_inicio.py", "Por que foi criado", "pages/03_por_que_criado.py")
