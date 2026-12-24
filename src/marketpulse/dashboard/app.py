
import streamlit as st

st.set_page_config(
    page_title="MarketPulse",
    page_icon="📊",
    layout="wide",
)

st.title("MarketPulse")
st.subheader("Marketplace Intelligence Platform")

st.info(
    "Bem-vindo ao MarketPulse. "
    "Estamos preparando sua plataforma de inteligência operacional."
)

col1, col2, col3 = st.columns(3)

col1.metric("Faturamento", "R$ 0,00")
col2.metric("Vendas", "0")
col3.metric("Produtos monitorados", "0")

st.divider()

st.markdown(
    """
    ### Visão geral

    Em breve, você poderá acompanhar:

    - Desempenho de vendas;
    - Previsão de demanda;
    - Monitoramento de estoque;
    - Performance dos marketplaces.
    """
)

st.caption("MarketPulse | Version 0.1.0")