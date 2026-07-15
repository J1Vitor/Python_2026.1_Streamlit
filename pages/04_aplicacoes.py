import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "USO NO MUNDO REAL",
    "Onde o Streamlit é utilizado",
    "Da prototipagem de um modelo até ferramentas internas usadas por empresas inteiras.",
)

apps = [
    ("📊", "Dashboards", "Visualização interativa de KPIs e séries temporais para equipes de negócio.", "accent"),
    ("🤖", "Machine Learning", "Interfaces para testar modelos, ajustar hiperparâmetros e ver previsões em tempo real.", "teal"),
    ("🧠", "Inteligência Artificial", "Demos de LLMs, chatbots e visão computacional expostos como apps simples.", "amber"),
    ("🏗️", "Engenharia", "Calculadoras estruturais, geotécnicas e hidráulicas — o foco desta apresentação.", "accent"),
    ("🔬", "Pesquisa científica", "Exploração de resultados experimentais e simulações, sem depender de planilhas.", "teal"),
    ("📈", "Análise de dados", "Exploração ad-hoc de DataFrames com filtros, gráficos e estatísticas descritivas.", "amber"),
    ("🏢", "Sistemas internos", "Ferramentas de uso interno (aprovações, cadastros, relatórios) sem precisar de um time de TI dedicado.", "accent"),
    ("⚡", "Prototipagem rápida", "Validar uma ideia com usuários reais antes de investir em um front-end completo.", "teal"),
]

for row_start in range(0, len(apps), 4):
    cols = st.columns(4)
    for col, (icon, title, text, accent) in zip(cols, apps[row_start:row_start + 4]):
        with col:
            ui.info_card(icon, title, text, accent)

st.write("")
ui.callout(
    "🎓 <b>Conexão com engenharia civil:</b> pense em um dashboard que lê planilhas de "
    "ensaios de laboratório, ou um app que expõe o cálculo de flecha de uma viga para "
    "qualquer colega testar valores — sem precisar abrir o Excel ou o MATLAB.",
    "good",
)

ui.footer_nav("Por que foi criado", "pages/03_por_que_criado.py", "Como funciona", "pages/05_como_funciona.py")
