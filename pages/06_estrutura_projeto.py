import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "ORGANIZAÇÃO",
    "Estrutura de um projeto Streamlit",
    "A própria aplicação que você está usando segue esta estrutura — é a organização recomendada para apps de médio/grande porte.",
)

col1, col2 = st.columns([1, 1.3])
with col1:
    st.code(
        """streamlit_presentation/
├── app.py                <- ponto de entrada (st.navigation)
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml       <- tema (cores, fonte)
├── assets/
│   ├── css/style.css     <- estilo visual customizado
│   └── data/*.csv        <- dados de exemplo
├── pages/
│   ├── 01_inicio.py
│   ├── 02_o_que_e.py
│   └── ... (uma página por seção)
├── components/
│   └── ui.py             <- cards, hero, timeline, etc.
└── utils/
    ├── data.py           <- geradores de dados sintéticos
    └── qr.py             <- QR Code sem serviço externo
""",
        language="text",
    )
with col2:
    ui.info_card("🚪", "app.py", "Ponto de entrada. Define st.set_page_config global (quando aplicável), registra as páginas com st.navigation e aplica o layout do menu lateral.", "accent")
    ui.info_card("📁", "pages/", "Uma página por seção do seminário. O Streamlit permite navegação nativa entre elas com st.switch_page e st.navigation.", "teal")
    ui.info_card("🎨", "assets/", "Arquivos estáticos: CSS customizado e datasets de exemplo (CSV) usados nos demos.", "amber")
    ui.info_card("🧩", "components/ & utils/", "Código reaproveitável: funções de UI (cards, timelines) e geração de dados — evita repetir lógica em cada página.", "accent")
    ui.info_card("⚙️", "requirements.txt & config.toml", "Listam dependências exatas e o tema visual — essenciais para reproduzir o app em outra máquina ou no deploy.", "teal")

ui.footer_nav("Como funciona", "pages/05_como_funciona.py", "Componentes principais", "pages/07_componentes.py")
