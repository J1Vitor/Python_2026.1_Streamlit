# Streamlit em Streamlit

Seminário da disciplina **Programação e Análise de Dados com Python** (PPGECAM/UFPB,
Prof. Cristiano Almeida) sobre a biblioteca **Streamlit** — construído inteiramente
*com* a própria biblioteca que apresenta. Substitui totalmente uma apresentação em
PowerPoint: a aplicação abaixo é o material do seminário.

## Como rodar

```bash
# 1. (recomendado) crie um ambiente virtual
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 2. instale as dependências
pip install -r requirements.txt

# 3. rode o app
python -m streamlit run app.py
```

O navegador abre automaticamente em `http://localhost:8501`. Use o menu lateral para
navegar pelas seções, ou os botões **← Anterior / Próximo →** ao final de cada página.

## Estrutura do projeto

```
streamlit_presentation/
├── app.py                     # ponto de entrada — st.set_page_config + st.navigation
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml            # tema de cores da aplicação
├── assets/
│   ├── css/style.css          # estilo visual customizado (cards, hero, timeline...)
│   └── data/                  # dataset de exemplo (CSV) usado no dashboard prático
├── pages/                     # uma seção do seminário por arquivo (01 a 20)
├── components/
│   └── ui.py                  # componentes visuais reutilizáveis (cards, métricas...)
└── utils/
    ├── data.py                # geradores de dados sintéticos de Eng. Civil
    └── qr.py                  # geração de QR Code local (sem serviço externo)
```

## Roteiro das 20 seções

1. Início — capa da apresentação (programa, disciplina, professor, biblioteca, integrantes)
2. O que é o Streamlit — definição, história, empresa, versões
3. Por que foi criado — comparação com Flask / Django / Dash
4. Principais aplicações
5. Como funciona — modelo de execução, rerun automático
6. Estrutura de um projeto Streamlit
7. Componentes principais (galeria interativa)
8. Widgets (todos ao vivo, com retorno exibido em tempo real)
9. Visualização de dados — Pandas, Matplotlib, Plotly, Altair
10. Aplicações em Engenharia Civil (flecha em viga, tensão x deformação, área/volume)
11. `st.session_state` (antes/depois)
12. `st.cache_data` / `st.cache_resource` (ganho de performance medido ao vivo)
13. Apps multipágina (este próprio app como exemplo)
14. Deploy (Community Cloud, GitHub, Render, Railway, Docker)
15. Vantagens e limitações
16. Ecossistema (Pandas, NumPy, Plotly, OpenCV, TensorFlow, PyTorch, Scikit-Learn...)
17. **Exemplo prático** — dashboard de monitoramento de obra com upload de CSV/Excel,
    filtros, indicadores, gráficos e exportação — o ponto alto da apresentação
18. Referências
19. Encerramento (QR Codes gerados localmente)

## Antes de apresentar, ajuste:

- **Contato do grupo** em `pages/20_encerramento.py`
- **Referências** (tutorial em PDF + vídeos) em `pages/19_referencias.py`, confirmando
  os links exatos pedidos pelo professor
- Se quiser demonstrar com dados reais da turma (ex: pluviometria/piezometria já
  trabalhados em outras atividades), basta enviá-los pelo `st.file_uploader` da seção 17

## Notas de engenharia do projeto

- **Navegação**: usa a API nativa `st.navigation` / `st.Page` (Streamlit ≥ 1.36), que
  permite agrupar páginas em seções com ícones e trocar de página via `st.switch_page`.
  Preferida a `streamlit-option-menu` para não depender de um pacote de terceiros só
  para o menu, mantendo o projeto 100% sobre a API oficial.
- **`st.set_page_config` é chamado uma única vez**, em `app.py`, antes de `st.navigation`
  — é preciso ser a primeira chamada Streamlit do processo, por isso não aparece dentro
  dos arquivos de `pages/`.
- **Dados sintéticos, fisicamente coerentes**: os exemplos de Engenharia Civil (flecha em
  viga, tensão-deformação do concreto, monitoramento de obra) usam fórmulas reais
  (ex: `y = P·x·(3L²−4x²) / (48·E·I)`, parábola-retângulo da NBR 6118), não números
  aleatórios sem sentido físico.
- **QR Codes gerados localmente** com a biblioteca `qrcode` — nenhuma chamada a serviço
  externo de geração de imagem.
