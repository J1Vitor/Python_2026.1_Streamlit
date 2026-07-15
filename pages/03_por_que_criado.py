import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "MOTIVAÇÃO",
    "Por que o Streamlit foi criado?",
    "O problema não era falta de bibliotecas de front-end — era a distância entre elas e quem faz ciência de dados.",
)

c1, c2 = st.columns(2)
with c1:
    ui.info_card("😵", "O problema antes", "Cientistas de dados sabiam Python, não HTML/CSS/JS. Criar uma interface exigia um time de front-end inteiro só para expor um modelo.", "accent")
with c2:
    ui.info_card("🐢", "Ciclo lento", "Cada ajuste em um dashboard virava um ticket para outra equipe — o ciclo de iteração de um experimento caía de minutos para dias.", "amber")

st.write("")
ui.section_header("COMPARAÇÃO", "Streamlit vs. Flask vs. Django vs. Dash", "")

st.markdown(
    """
    <table class="cmp">
        <tr>
            <th>Critério</th><th>Streamlit</th><th>Flask</th><th>Django</th><th>Dash</th>
        </tr>
        <tr>
            <td>Público-alvo</td>
            <td class="hl">Cientistas de dados</td>
            <td>Desenvolvedores web</td>
            <td>Desenvolvedores web (full-stack)</td>
            <td>Times de BI / analytics</td>
        </tr>
        <tr>
            <td>Curva de aprendizado</td>
            <td class="hl">Baixa (só Python)</td>
            <td>Média (Python + HTML/CSS)</td>
            <td>Alta (MVC completo)</td>
            <td>Média-alta (callbacks)</td>
        </tr>
        <tr>
            <td>Tempo até um protótipo</td>
            <td class="hl">Minutos</td>
            <td>Horas</td>
            <td>Dias</td>
            <td>Horas</td>
        </tr>
        <tr>
            <td>Precisa escrever HTML/CSS/JS?</td>
            <td class="hl">Não</td>
            <td>Sim</td>
            <td>Sim</td>
            <td>Pouco (via componentes)</td>
        </tr>
        <tr>
            <td>Modelo de execução</td>
            <td>Reexecuta o script inteiro</td>
            <td>Rotas/endpoints</td>
            <td>Rotas + ORM + templates</td>
            <td>Callbacks reativos</td>
        </tr>
        <tr>
            <td>Melhor caso de uso</td>
            <td class="hl">Dashboards e demos de dados/ML</td>
            <td>APIs e sites simples</td>
            <td>Sistemas web completos</td>
            <td>Dashboards analíticos complexos</td>
        </tr>
    </table>
    """,
    unsafe_allow_html=True,
)

st.write("")
ui.callout(
    "Em resumo: Flask e Django foram feitos para <b>construir a web</b>; o Streamlit foi "
    "feito para que quem já sabe Python <b>não precise pensar na web</b>.",
    "good",
)

ui.footer_nav("O que é o Streamlit", "pages/02_o_que_e.py", "Principais aplicações", "pages/04_aplicacoes.py")
