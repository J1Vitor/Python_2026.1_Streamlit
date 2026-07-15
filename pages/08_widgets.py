import datetime
import pandas as pd
import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "ENTRADA DE DADOS",
    "Widgets: a entrada de dados do Streamlit",
    "Cada widget devolve um valor Python comum — é essa a base de toda interatividade.",
)
st.write("")


def bloco(col, titulo, retorno_desc, aplicacao, render_fn):
    with col:
        st.markdown(f"**{titulo}**")
        valor = render_fn()
        st.caption(f"↳ retorna: `{retorno_desc}` · valor atual: `{valor}`")
        st.caption(f"📌 uso comum: {aplicacao}")
        st.write("")


c1, c2 = st.columns(2)
bloco(c1, "st.button", "bool", "disparar uma ação pontual (calcular, exportar, enviar)", lambda: st.button("Calcular"))
bloco(c2, "st.slider", "int/float", "escolher um valor numérico dentro de um intervalo (ex: vão da viga)", lambda: st.slider("Vão (m)", 2.0, 12.0, 6.0))

c1, c2 = st.columns(2)
bloco(c1, "st.checkbox", "bool", "ligar/desligar uma opção (ex: mostrar linha de tendência)", lambda: st.checkbox("Mostrar grade"))
bloco(c2, "st.radio", "str", "escolher 1 opção entre poucas, mutuamente exclusivas", lambda: st.radio("Unidade", ["mm", "cm", "m"], horizontal=True))

c1, c2 = st.columns(2)
bloco(c1, "st.selectbox", "str", "escolher 1 opção entre muitas (ex: tipo de apoio)", lambda: st.selectbox("Tipo de apoio", ["Simples", "Engastado", "Elástico"]))
bloco(c2, "st.multiselect", "list", "escolher várias opções (ex: setores de uma obra)", lambda: st.multiselect("Setores", ["A", "B", "C"], default=["A"]))

c1, c2 = st.columns(2)
bloco(c1, "st.text_input", "str", "capturar texto curto (ex: nome de um projeto)", lambda: st.text_input("Nome do projeto", "Ponte Rio Gramame"))
bloco(c2, "st.number_input", "int/float", "capturar um número com precisão exata (ex: fck do concreto)", lambda: st.number_input("fck (MPa)", 15.0, 50.0, 30.0, step=1.0))

c1, c2 = st.columns(2)
bloco(c1, "st.date_input", "date", "capturar datas (ex: início de uma leitura de campo)", lambda: st.date_input("Data da leitura", datetime.date(2026, 7, 13)))
bloco(c2, "st.time_input", "time", "capturar horário (ex: hora de uma medição)", lambda: st.time_input("Horário", datetime.time(8, 30)))

c1, c2 = st.columns(2)
bloco(c1, "st.color_picker", "str (hex)", "escolher uma cor (ex: identidade visual de um gráfico)", lambda: st.color_picker("Cor do gráfico", "#FF4B4B"))

with c2:
    st.markdown("**st.file_uploader**")
    arq = st.file_uploader("Envie um CSV/Excel (opcional)", type=["csv", "xlsx"])
    st.caption("↳ retorna: `UploadedFile ou None` · " + ("arquivo recebido ✅" if arq else "nenhum arquivo ainda"))
    st.caption("📌 uso comum: base do dashboard prático (seção 17) desta apresentação")

st.write("")
st.markdown("**st.dataframe** — exibição interativa de tabelas (ordenar, redimensionar colunas, buscar)")
df_exemplo = pd.DataFrame({
    "Ensaio": ["CP-01", "CP-02", "CP-03", "CP-04"],
    "fck (MPa)": [28.4, 31.2, 29.8, 30.5],
    "Idade (dias)": [28, 28, 28, 28],
})
st.dataframe(df_exemplo, width='stretch', hide_index=True)
st.caption("↳ retorna: o próprio elemento (pode ser combinado com st.data_editor para edição)")

ui.footer_nav("Componentes principais", "pages/07_componentes.py", "Visualização de dados", "pages/09_visualizacao.py")
