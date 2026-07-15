import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "INTEGRAÇÕES",
    "O ecossistema ao redor do Streamlit",
    "O Streamlit raramente trabalha sozinho — ele é a 'vitrine' de bibliotecas que você provavelmente já usa.",
)

libs = [
    ("🐼", "Pandas", "DataFrames — a base de quase todo dashboard de dados."),
    ("🔢", "NumPy", "Vetores e operações numéricas por trás de qualquer cálculo."),
    ("🧮", "SciPy", "Estatística e otimização para análises mais avançadas."),
    ("🟣", "Plotly", "Gráficos interativos com zoom, hover e exportação."),
    ("📉", "Matplotlib", "Gráficos estáticos clássicos, direto de qualquer script científico."),
    ("👁️", "OpenCV", "Processamento de imagens e visão computacional em apps de inspeção visual."),
    ("🧠", "TensorFlow", "Modelos de deep learning expostos como demo interativa."),
    ("🔥", "PyTorch", "Outro framework de deep learning, mesmo princípio de integração."),
    ("🤖", "Scikit-Learn", "Modelos clássicos de ML — classificação, regressão, clustering."),
    ("🗺️", "GeoPandas", "Dados geoespaciais — mapas de bacias, obras e sensores."),
]
for i in range(0, len(libs), 5):
    cols = st.columns(5)
    for col, (icon, title, text) in zip(cols, libs[i:i + 5]):
        with col:
            ui.info_card(icon, title, text, "accent" if i % 2 == 0 else "teal")

st.write("")
ui.footer_nav("Vantagens e limitações", "pages/15_vantagens_limitacoes.py", "Referências", "pages/19_referencias.py")
