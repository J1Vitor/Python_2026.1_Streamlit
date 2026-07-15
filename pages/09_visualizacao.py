import altair as alt
import matplotlib.pyplot as plt
import plotly.express as px
import streamlit as st
from components import ui
from utils.data import serie_pluviometrica

ui.load_css()

ui.section_header(
    "GRÁFICOS",
    "Visualização de dados no Streamlit",
    "O Streamlit não desenha gráficos — ele integra nativamente com as bibliotecas que você já usa.",
)

df = serie_pluviometrica(dias=45)

t1, t2, t3, t4 = st.tabs(["🐼 Pandas nativo", "📉 Matplotlib", "🟣 Plotly", "🔷 Altair"])

with t1:
    st.markdown("`st.line_chart` lê diretamente um DataFrame do pandas — zero configuração.")
    st.line_chart(df.set_index("data")[["chuva_mm", "media_movel_7d"]])
    st.code('st.line_chart(df.set_index("data")[["chuva_mm", "media_movel_7d"]])')

with t2:
    st.markdown("Qualquer figura do Matplotlib pode ser exibida com `st.pyplot`.")
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.bar(df["data"], df["chuva_mm"], color="#0EA5A4")
    ax.set_ylabel("Chuva (mm)")
    ax.set_title("Precipitação diária — estação sintética")
    fig.tight_layout()
    st.pyplot(fig)
    st.code("fig, ax = plt.subplots()\nax.bar(df['data'], df['chuva_mm'])\nst.pyplot(fig)")

with t3:
    st.markdown("Plotly entrega zoom, hover com tooltip e exportação — tudo interativo, com uma linha.")
    fig = px.area(df, x="data", y="acumulado_mm", title="Chuva acumulada (mm)")
    fig.update_layout(**ui.PLOTLY_TEMPLATE["layout"])
    st.plotly_chart(fig, width='stretch')
    st.code("fig = px.area(df, x=\"data\", y=\"acumulado_mm\")\nst.plotly_chart(fig, width='stretch')")

with t4:
    st.markdown("Altair é declarativo — você descreve o que quer ver, não como desenhar.")
    chart = (
        alt.Chart(df)
        .mark_bar(color="#FF4B4B")
        .encode(x="data:T", y="chuva_mm:Q", tooltip=["data:T", "chuva_mm:Q"])
        .properties(height=320)
    )
    st.altair_chart(chart, width='stretch')
    st.code('alt.Chart(df).mark_bar().encode(x="data:T", y="chuva_mm:Q")')

st.write("")
ui.callout("💡 Regra prática: comece com <code>st.line_chart</code>/<code>st.bar_chart</code> para algo rápido; suba para Plotly ou Altair quando precisar de interatividade ou controle visual fino.", "")

ui.footer_nav("Widgets", "pages/08_widgets.py", "Aplicações em Engenharia Civil", "pages/10_engenharia_civil.py")
