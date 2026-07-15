"""
Ponto de entrada da apresentação "Streamlit em Streamlit".
Centraliza st.set_page_config (deve ser a 1a chamada Streamlit do processo)
e registra a navegação nativa (st.navigation / st.Page) em seções agrupadas.
"""
import streamlit as st

st.set_page_config(
    page_title="Streamlit em Streamlit · PPGECAM/UFPB",
    page_icon="🎈",
    layout="wide",
    initial_sidebar_state="expanded",
)

paginas = {
    "Abertura": [
        st.Page("pages/01_inicio.py", title="Início", icon="🏠", default=True),
    ],
    "Conceitos": [
        st.Page("pages/02_o_que_e.py", title="O que é", icon="🎈"),
        st.Page("pages/03_por_que_criado.py", title="Por que foi criado", icon="💡"),
        st.Page("pages/04_aplicacoes.py", title="Aplicações", icon="🧩"),
        st.Page("pages/05_como_funciona.py", title="Como funciona", icon="⚙️"),
    ],
    "Na prática": [
        st.Page("pages/06_estrutura_projeto.py", title="Estrutura do projeto", icon="🗂️"),
        st.Page("pages/07_componentes.py", title="Componentes principais", icon="🧱"),
        st.Page("pages/08_widgets.py", title="Widgets", icon="🕹️"),
        st.Page("pages/09_visualizacao.py", title="Visualização de dados", icon="📊"),
        st.Page("pages/10_engenharia_civil.py", title="Engenharia Civil", icon="🏗️"),
        st.Page("pages/14_deploy.py", title="Deploy", icon="☁️"),
    ],
    "Avaliação": [
        st.Page("pages/15_vantagens_limitacoes.py", title="Vantagens e limitações", icon="⚖️"),
        st.Page("pages/16_ecossistema.py", title="Ecossistema", icon="🌐"),
    ],
    "Encerramento": [
        st.Page("pages/19_referencias.py", title="Referências", icon="📚"),
        st.Page("pages/20_encerramento.py", title="Obrigado", icon="👋"),
    ],
}

with st.sidebar:
    st.markdown("### 🎈 Streamlit em Streamlit")
    st.caption("PPGECAM/UFPB · Linguagem de Programação 2026.1")
    st.divider()

pg = st.navigation(paginas)
pg.run()
