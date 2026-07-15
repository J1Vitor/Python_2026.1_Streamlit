import numpy as np
import plotly.graph_objects as go
import streamlit as st
from components import ui
from utils.data import (
    viga_biapoiada_carga_central,
    curva_tensao_deformacao_concreto,
    dataset_monitoramento_obra,
)

ui.load_css()

ui.section_header(
    "APLICAÇÃO NO DOMÍNIO",
    "Streamlit aplicado à Engenharia Civil",
    "Esta é a seção mais importante para o público de hoje: mostra o Streamlit resolvendo problemas do dia a dia da Engenharia Civil.",
)

tab_viga, tab_concreto, tab_geo, tab_obra = st.tabs(
    ["📐 Flecha em viga", "🧱 Tensão x Deformação", "📏 Área & Volume", "🏗️ Monitoramento de obra"]
)

with tab_viga:
    st.markdown("**Calculadora de flecha — viga biapoiada com carga concentrada no meio do vão**")
    c1, c2 = st.columns([1, 1.6])
    with c1:
        L = st.slider("Vão L (m)", 2.0, 12.0, 6.0, 0.5)
        P = st.slider("Carga P (kN)", 5.0, 100.0, 20.0, 5.0)
        E = st.number_input("Módulo de elasticidade E (GPa)", 20.0, 40.0, 25.0) * 1e9
        I = st.number_input("Momento de inércia I (m⁴)", 0.0001, 0.005, 0.0008, format="%.4f")
    x, y, flecha_max, flecha_adm = viga_biapoiada_carga_central(L, P, E, I)
    with c1:
        ui.metric_box(f"{flecha_max:.2f} mm", "Flecha máxima calculada")
        estado = "✅ dentro do limite" if flecha_max > flecha_adm else "⚠️ acima do limite"
        ui.metric_box(f"{flecha_adm:.2f} mm ({estado})", "Limite normativo L/250")
    with c2:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name="Deslocamento", line=dict(color="#FF4B4B", width=3)))
        fig.add_hline(y=flecha_adm, line_dash="dash", line_color="#F5A524", annotation_text="Limite L/250")
        fig.update_layout(**ui.PLOTLY_TEMPLATE["layout"], title="Linha elástica da viga (mm)",
                           xaxis_title="Posição ao longo do vão (m)", yaxis_title="Deslocamento (mm)")
        st.plotly_chart(fig, width='stretch')
    st.code("y = (P * x * (3*L**2 - 4*x**2)) / (48 * E * I)   # trecho 0 ≤ x ≤ L/2")

with tab_concreto:
    st.markdown("**Diagrama tensão-deformação do concreto (parábola-retângulo, NBR 6118)**")
    c1, c2 = st.columns([1, 1.6])
    with c1:
        fck = st.slider("fck (MPa)", 20.0, 50.0, 30.0, 1.0)
    eps, sigma = curva_tensao_deformacao_concreto(fck)
    with c1:
        ui.metric_box(f"{sigma.max():.1f} MPa", "Tensão resistente de cálculo (0.85·fcd)")
    with c2:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=eps, y=sigma, mode="lines", fill="tozeroy",
                                  line=dict(color="#0EA5A4", width=3)))
        fig.update_layout(**ui.PLOTLY_TEMPLATE["layout"], title="Diagrama tensão x deformação",
                           xaxis_title="Deformação (‰)", yaxis_title="Tensão (MPa)")
        st.plotly_chart(fig, width='stretch')

with tab_geo:
    st.markdown("**Calculadoras rápidas de área e volume**")
    g1, g2 = st.columns(2)
    with g1:
        st.markdown("Área de seção retangular")
        b = st.number_input("Base (cm)", 10.0, 100.0, 20.0)
        h = st.number_input("Altura (cm)", 10.0, 100.0, 50.0)
        st.metric("Área", f"{b * h / 10000:.4f} m²")
    with g2:
        st.markdown("Volume de concreto (sapata retangular)")
        cb = st.number_input("Largura (m)", 0.5, 5.0, 1.5)
        cc = st.number_input("Comprimento (m)", 0.5, 5.0, 1.5)
        ce = st.number_input("Espessura (m)", 0.2, 1.5, 0.4)
        st.metric("Volume de concreto", f"{cb * cc * ce:.3f} m³")

with tab_obra:
    st.markdown("**Prévia do monitoramento de obra** — versão simplificada para ilustrar o tema de monitoramento de obra")
    df_obra = dataset_monitoramento_obra(n=60)
    fig = go.Figure()
    for setor, grupo in df_obra.groupby("setor"):
        fig.add_trace(go.Scatter(x=grupo["data"], y=grupo["recalque_mm"], mode="lines", name=setor))
    fig.update_layout(**ui.PLOTLY_TEMPLATE["layout"], title="Recalque acumulado por setor (mm)")
    st.plotly_chart(fig, width='stretch')
    ui.callout("👉 Este mesmo dataset ganha upload de arquivo, filtros e indicadores completos na seção <b>Exemplo prático</b>.", "")

ui.footer_nav("Visualização de dados", "pages/09_visualizacao.py", "Deploy", "pages/14_deploy.py")
