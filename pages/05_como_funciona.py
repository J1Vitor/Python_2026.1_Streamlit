import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "MODELO DE EXECUÇÃO",
    "Como o Streamlit funciona por dentro?",
    "Não existe requisição/resposta clássica de página web — existe um script Python que roda de novo a cada interação.",
)

steps = [
    ("1", "📝", "Script Python", "Você escreve um arquivo .py comum, de cima para baixo, como qualquer script."),
    ("2", "🖥️", "Servidor local", "`streamlit run app.py` sobe um servidor local que serve o app pela rede."),
    ("3", "🌐", "Navegador", "O navegador se conecta ao servidor via WebSocket e renderiza a interface."),
    ("4", "🔁", "Rerun automático", "A cada clique/alteração de widget, o script inteiro roda de novo, de cima a baixo."),
]
cols = st.columns([1, 0.15, 1, 0.15, 1, 0.15, 1])
for i, (num, icon, title, text) in enumerate(steps):
    with cols[i * 2]:
        ui.info_card(icon, f"{num}. {title}", text, "accent" if i % 2 == 0 else "teal")
    if i < 3:
        with cols[i * 2 + 1]:
            st.markdown("<div style='text-align:center; font-size:1.8rem; padding-top:2.2rem; color:#5B6472;'>→</div>", unsafe_allow_html=True)

st.write("")
st.markdown("#### Veja o rerun automático acontecendo agora")
st.caption("Mova o slider: o script inteiro deste site é reexecutado do início, e só o que muda é redesenhado.")
n = st.slider("Quantas vezes você já mexeu neste slider nesta sessão?", 0, 20, 0, key="demo_rerun")
if "contador_rerun" not in st.session_state:
    st.session_state.contador_rerun = 0
st.session_state.contador_rerun += 1
st.info(f"Este script já rodou **{st.session_state.contador_rerun}** vezes desde que você entrou nesta página.")

st.write("")
t1, t2, t3 = st.tabs(["🕹️ Widgets", "💾 session_state", "⚡ Cache"])
with t1:
    ui.callout("Widgets (botões, sliders, campos de texto...) são a <b>entrada de dados</b> do app. Cada widget devolve um valor Python comum. Seção dedicada mais adiante.", "")
with t2:
    ui.callout("Como o script reroda inteiro, variáveis normais se perdem a cada interação. O <code>st.session_state</code> é a memória que sobrevive entre reruns. Seção dedicada mais adiante.", "")
with t3:
    ui.callout("Recalcular tudo a cada clique pode ser caro (ex: ler um arquivo grande). <code>st.cache_data</code>/<code>st.cache_resource</code> evitam repetir trabalho pesado. Seção dedicada mais adiante.", "")

ui.footer_nav("Principais aplicações", "pages/04_aplicacoes.py", "Estrutura de um projeto", "pages/06_estrutura_projeto.py")
