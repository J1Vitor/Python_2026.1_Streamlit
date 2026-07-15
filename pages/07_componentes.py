import io
import numpy as np
import streamlit as st
from PIL import Image, ImageDraw
from components import ui

ui.load_css()

ui.section_header(
    "GALERIA INTERATIVA",
    "Componentes principais do Streamlit",
    "Escolha um componente e veja o resultado ao vivo, lado a lado com o código que o gera.",
)


def _gerar_imagem_exemplo():
    img = Image.new("RGB", (500, 240), "#101826")
    draw = ImageDraw.Draw(img)
    for i in range(0, 500, 4):
        cor = int(255 * (i / 500))
        draw.line([(i, 0), (i, 240)], fill=(255, max(0, 75 - i // 10), max(0, 75 - i // 10)))
    draw.rectangle([30, 80, 470, 160], fill="#FFFFFF")
    draw.text((55, 110), "st.image() gerando isto em tempo real", fill="#101826")
    return img


opcoes = [
    "st.title / st.header / st.subheader",
    "st.write",
    "st.markdown",
    "st.image",
    "st.metric",
    "st.columns",
    "st.tabs",
    "st.expander",
    "st.container",
    "st.empty",
    "st.video / st.audio",
]
escolha = st.selectbox("Escolha um componente:", opcoes)

live, code = st.columns([1, 1])

if escolha == "st.title / st.header / st.subheader":
    with live:
        st.title("Título (st.title)")
        st.header("Cabeçalho (st.header)")
        st.subheader("Subcabeçalho (st.subheader)")
    with code:
        st.code('st.title("Título")\nst.header("Cabeçalho")\nst.subheader("Subcabeçalho")')

elif escolha == "st.write":
    with live:
        st.write("st.write é o 'canivete suíço': texto, número, dict, DataFrame...")
        st.write({"biblioteca": "Streamlit", "versão": "1.5x", "ano": 2026})
    with code:
        st.code('st.write("um texto qualquer")\nst.write({"biblioteca": "Streamlit", "ano": 2026})')

elif escolha == "st.markdown":
    with live:
        st.markdown("Suporta **negrito**, *itálico*, listas:\n- item 1\n- item 2\n\n> e até citações.")
    with code:
        st.code('st.markdown("Suporta **negrito**, *itálico* e listas:\\n- item 1\\n- item 2")')

elif escolha == "st.image":
    with live:
        st.image(_gerar_imagem_exemplo(), caption="Imagem gerada com PIL em tempo real", width='stretch')
    with code:
        st.code('from PIL import Image\nimg = Image.open("diagrama.png")\nst.image(img, caption="...")')

elif escolha == "st.metric":
    with live:
        m1, m2, m3 = st.columns(3)
        m1.metric("Flecha máxima", "12.4 mm", "-3.1 mm")
        m2.metric("fck do concreto", "30 MPa", "+5 MPa")
        m3.metric("Chuva acumulada", "184 mm", "+22 mm")
    with code:
        st.code('st.metric("Flecha máxima", "12.4 mm", "-3.1 mm")')

elif escolha == "st.columns":
    with live:
        a, b = st.columns(2)
        a.info("Coluna 1")
        b.success("Coluna 2")
    with code:
        st.code('col1, col2 = st.columns(2)\ncol1.info("Coluna 1")\ncol2.success("Coluna 2")')

elif escolha == "st.tabs":
    with live:
        ta, tb = st.tabs(["Aba A", "Aba B"])
        ta.write("Conteúdo da aba A")
        tb.write("Conteúdo da aba B")
    with code:
        st.code('ta, tb = st.tabs(["Aba A", "Aba B"])\nta.write("Conteúdo da aba A")')

elif escolha == "st.expander":
    with live:
        with st.expander("Clique para expandir"):
            st.write("Conteúdo escondido até o clique — ótimo para detalhes opcionais.")
    with code:
        st.code('with st.expander("Clique para expandir"):\n    st.write("Conteúdo escondido")')

elif escolha == "st.container":
    with live:
        with st.container(border=True):
            st.write("Este bloco é um st.container(border=True) — agrupa elementos visualmente.")
    with code:
        st.code('with st.container(border=True):\n    st.write("Conteúdo agrupado")')

elif escolha == "st.empty":
    with live:
        placeholder = st.empty()
        placeholder.info("Este texto pode ser substituído sem redesenhar a página toda.")
        if st.button("Atualizar conteúdo do placeholder"):
            placeholder.success("Conteúdo substituído com st.empty()! 🎉")
    with code:
        st.code('placeholder = st.empty()\nplaceholder.info("texto inicial")\n# depois, em qualquer ponto do script:\nplaceholder.success("novo conteúdo")')

elif escolha == "st.video / st.audio":
    with live:
        sr = 44100
        t = np.linspace(0, 1.2, int(sr * 1.2), endpoint=False)
        tom = 0.25 * np.sin(2 * np.pi * 440 * t)
        st.audio(tom.astype(np.float32), sample_rate=sr)
        st.caption("st.audio tocando um tom sintético de 440Hz (nota Lá), gerado com numpy — sem nenhum arquivo externo.")
        st.code('st.video("caminho_ou_url_do_video.mp4")\nst.audio(dados_numpy, sample_rate=44100)')
    with code:
        st.markdown(
            "`st.video` funciona de forma parecida: recebe um caminho de arquivo, "
            "bytes ou URL e cria um player embutido — sem precisar de nenhum player externo."
        )

ui.footer_nav("Estrutura de um projeto", "pages/06_estrutura_projeto.py", "Widgets", "pages/08_widgets.py")
