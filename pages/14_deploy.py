import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "COLOCANDO NO AR",
    "Deploy de uma aplicação Streamlit",
    "Do repositório no GitHub a um link público — sem precisar configurar servidor manualmente.",
)

opcoes = [
    ("☁️", "Streamlit Community Cloud", "Gratuito, oficial e o caminho mais direto: conecta a um repositório GitHub e publica em minutos.", "accent"),
    ("🐙", "GitHub", "Não hospeda o app, mas é o pré-requisito de quase todo deploy: o código precisa estar em um repositório.", "teal"),
    ("🎨", "Render", "Plataforma paga/free-tier, boa para quem já usa contêineres Docker ou precisa de mais controle sobre o servidor.", "amber"),
    ("🚂", "Railway", "Similar ao Render, com deploy simples a partir do repositório e bom para protótipos e MVPs.", "accent"),
    ("🐳", "Docker", "Empacota o app e todas as dependências em uma imagem — útil para deploy em infraestrutura própria (on-premise ou nuvem privada).", "teal"),
]
cols = st.columns(len(opcoes))
for col, (icon, title, text, accent) in zip(cols, opcoes):
    with col:
        ui.info_card(icon, title, text, accent)

st.write("")
st.markdown("#### Fluxo típico até o Community Cloud")
passos = [
    "1. Código + requirements.txt em um repositório GitHub",
    "2. Login em share.streamlit.io com a conta GitHub",
    "3. Apontar o repositório, branch e o arquivo de entrada (ex: app.py)",
    "4. Streamlit Cloud instala as dependências e builda o app",
    "5. App publicado em uma URL pública (*.streamlit.app)",
]
for p in passos:
    st.markdown(f"- {p}")

ui.callout("⚠️ Atenção: segredos (senhas, chaves de API) nunca devem ir no repositório — o Community Cloud tem um cofre de <code>secrets</code> próprio para isso.", "warn")

ui.footer_nav("Engenharia Civil", "pages/10_engenharia_civil.py", "Vantagens e limitações", "pages/15_vantagens_limitacoes.py")
