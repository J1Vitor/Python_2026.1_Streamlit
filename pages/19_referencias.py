import streamlit as st
from components import ui

ui.load_css()

ui.section_header(
    "PARA APROFUNDAR",
    "Referências e material de estudo",
    "Selecionado para atender ao pedido do professor: documentação, tutoriais, vídeos e código-fonte.",
)

c1, c2 = st.columns(2)
with c1:
    st.markdown("#### 📖 Documentação e tutoriais")
    st.markdown(
        """
- **Documentação oficial** — [docs.streamlit.io](https://docs.streamlit.io)
  (referência completa da API + trilha "Get started")
- **30 Days of Streamlit** — desafio guiado oficial, um conceito novo por dia
  ([streamlit.io/30days](https://30days.streamlit.app))
- **Fórum da comunidade** — [discuss.streamlit.io](https://discuss.streamlit.io)
  (milhares de dúvidas e componentes de terceiros)
        """
    )
    st.markdown("#### 📚 Livro")
    st.markdown(
        "- *Getting Started with Streamlit for Data Science* — Tyler Richards (Packt) — "
        "referência introdutória bastante usada por quem já sabe pandas."
    )
with c2:
    st.markdown("#### 🎥 Vídeos")
    st.markdown(
        """
- Canal oficial do **Streamlit no YouTube** — demos curtas de novos recursos
- **Streamlit Crash Course** (freeCodeCamp) — introdução prática de ponta a ponta
        """
    )
    st.markdown("#### 💻 Código-fonte")
    st.markdown(
        "- **GitHub** — [github.com/streamlit/streamlit](https://github.com/streamlit/streamlit) "
        "(código aberto, issues, changelog de cada versão)"
    )

st.write("")

ui.footer_nav("Ecossistema", "pages/16_ecossistema.py", "Encerramento", "pages/20_encerramento.py")
