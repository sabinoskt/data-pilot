import plotly.express as px
import streamlit as st

import metricas
from agente import responder
from config import ARQUIVO_LIMPO
from preparo import carregar, preparar

st.set_page_config(page_title="Data Pilot", layout="wide")


def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def painel(df):
    st.title("Painel de vendas")
    categorias = ["Todas", *sorted(df["categoria"].dropna().unique())]
    escolha = st.selectbox("Categoria", categorias)
    categoria = None if escolha == "Todas" else escolha

    colunas = st.columns(3)
    colunas[0].metric("Receita total", moeda(metricas.receita_total(df, categoria)))
    colunas[1].metric("Pedidos", metricas.total_pedidos(df, categoria))
    colunas[2].metric("Ticket médio", moeda(metricas.ticket_medio(df, categoria)))

    colunas = st.columns(3)
    colunas[0].metric("Clientes únicos", metricas.clientes_unicos(df, categoria))
    colunas[1].metric("Taxa de cancelamento", f"{metricas.taxa_cancelamento(df, categoria):.2f}%".replace(".", ","))
    colunas[2].metric("Receita média por cliente", moeda(metricas.receita_media_por_cliente(df, categoria)))

    grafico = px.bar(
        metricas.receita_por_mes(df, categoria),
        x="mes",
        y="receita",
        title="Receita por mês",
        labels={"mes": "Mês", "receita": "Receita (R$)"},
    )
    grafico.update_xaxes(type="category")
    st.plotly_chart(grafico)


def conversa(df):
    st.title("Converse com os dados")
    historico = st.session_state.setdefault("historico", [])
    for mensagem in historico:
        st.chat_message(mensagem["role"]).text(mensagem["content"])

    pergunta = st.chat_input("Pergunte sobre as vendas")
    if not pergunta:
        return
    st.chat_message("user").text(pergunta)
    historico.append({"role": "user", "content": pergunta})
    try:
        with st.spinner("Consultando..."):
            texto, usadas = responder(df, historico)
    except Exception as erro:
        historico.pop()
        st.error(f"Falha ao consultar o modelo: {erro}")
        return
    historico.append({"role": "assistant", "content": texto})
    with st.chat_message("assistant"):
        st.text(texto)
        if usadas:
            st.caption("Ferramentas usadas: " + ", ".join(usadas))


if not ARQUIVO_LIMPO.exists():
    try:
        preparar()
    except (FileNotFoundError, ValueError) as erro:
        st.error(str(erro))
        st.stop()

dados = carregar()
menu = st.sidebar.radio("Menu", ["Painel", "Conversa"])
if menu == "Painel":
    painel(dados)
else:
    conversa(dados)
