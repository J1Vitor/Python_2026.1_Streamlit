"""
Componentes de interface reutilizáveis para a apresentação.
Cada função apenas devolve/renderiza HTML+CSS já estilizado pelo assets/css/style.css.
"""
import base64
from pathlib import Path
import streamlit as st


def load_css():
    """Injeta o CSS global da aplicação. Chamar uma vez em cada página."""
    css_path = Path(__file__).resolve().parent.parent / "assets" / "css" / "style.css"
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def hero(eyebrow: str, title: str, subtitle: str):
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-eyebrow">{eyebrow}</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_header(eyebrow: str, title: str, subtitle: str = ""):
    st.markdown(
        f"""
        <div class="section-eyebrow">{eyebrow}</div>
        <div class="section-title">{title}</div>
        <div class="section-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True,
    )


def info_card(icon: str, title: str, text: str, accent: str = "accent"):
    """accent: 'accent' (vermelho), 'teal' ou 'amber'"""
    st.markdown(
        f"""
        <div class="info-card {accent}">
            <span class="icon">{icon}</span>
            <h4>{title}</h4>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_box(value: str, label: str):
    st.markdown(
        f"""
        <div class="metric-box">
            <div class="value">{value}</div>
            <div class="label">{label}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def pill(text: str, kind: str = ""):
    cls = f"pill {kind}".strip()
    return f'<span class="{cls}">{text}</span>'


def timeline_item(year: str, title: str, text: str):
    st.markdown(
        f"""
        <div class="timeline-item">
            <div class="timeline-year">{year}</div>
            <h4>{title}</h4>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def callout(text: str, kind: str = ""):
    cls = f"callout {kind}".strip()
    st.markdown(f'<div class="{cls}">{text}</div>', unsafe_allow_html=True)


def code_chip(text: str):
    return f'<span class="code-chip">{text}</span>'


def footer_nav(prev_label: str = None, prev_page: str = None,
               next_label: str = None, next_page: str = None):
    """Navegação Anterior/Próximo ao final de cada seção, via st.page_link
    (link nativo de navegação — mais robusto que st.button + st.switch_page
    dentro de um rerun)."""
    st.markdown("<div class='foot-nav'></div>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if prev_page:
            st.page_link(prev_page, label=f"← {prev_label}", width='stretch')
    with col3:
        if next_page:
            st.page_link(next_page, label=f"{next_label} →", width='stretch')


def img_to_base64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


PLOTLY_TEMPLATE = dict(
    layout=dict(
        font=dict(family="Inter, sans-serif", color="#14181F"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        colorway=["#FF4B4B", "#0EA5A4", "#101826", "#F5A524", "#5B6472"],
        margin=dict(l=10, r=10, t=50, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
    )
)
