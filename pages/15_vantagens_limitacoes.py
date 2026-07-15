import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "BALANÇO",
    "Vantagens e limitações",
    "Nenhuma ferramenta resolve tudo — conhecer os limites é o que evita escolher a ferramenta errada para o problema errado.",
)

st.markdown("#### ✅ Vantagens")
vantagens = [
    ("⚡", "Velocidade de desenvolvimento", "De ideia a app funcional em minutos."),
    ("🐍", "100% Python", "Nenhuma linha de HTML, CSS ou JavaScript é necessária."),
    ("🧠", "Curva de aprendizado baixa", "Quem já sabe Python básico já consegue começar."),
    ("🌍", "Comunidade grande e ativa", "Fórum próprio, milhares de componentes de terceiros."),
    ("☁️", "Deploy simples e gratuito", "Community Cloud publica direto do GitHub."),
]
cols = st.columns(len(vantagens))
for col, (icon, title, text) in zip(cols, vantagens):
    with col:
        ui.info_card(icon, title, text, "teal")

st.write("")
st.markdown("#### ⚠️ Limitações")
limitacoes = [
    ("🎨", "Personalização visual limitada", "Layouts avançados exigem CSS/JS extra e workarounds."),
    ("🔁", "Reexecução do script inteiro", "Pode gerar lentidão em apps grandes sem cache bem aplicado."),
    ("👥", "Escalabilidade limitada", "Roda em processo único por sessão; muitos usuários simultâneos exigem infraestrutura extra."),
    ("🐍", "Dependência do Python", "Times poliglotas (Python + JS + outras linguagens) têm mais atrito de integração."),
    ("🧩", "Menos controle de estado fino", "Comparado a frameworks JS reativos, o modelo de rerun é mais simples, mas menos granular."),
]
cols = st.columns(len(limitacoes))
for col, (icon, title, text) in zip(cols, limitacoes):
    with col:
        ui.info_card(icon, title, text, "amber")

ui.footer_nav("Deploy", "pages/14_deploy.py", "Ecossistema", "pages/16_ecossistema.py")
