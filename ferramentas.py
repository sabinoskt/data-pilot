import metricas

DESCRICOES = {
    "receita_total": "Receita total em reais dos pedidos concluídos.",
    "total_pedidos": "Quantidade de pedidos concluídos.",
    "ticket_medio": "Ticket médio em reais: receita dividida pelo número de pedidos concluídos.",
    "clientes_unicos": "Quantidade de clientes diferentes com pedidos concluídos.",
    "taxa_cancelamento": "Percentual de pedidos cancelados sobre o total de pedidos.",
    "receita_media_por_cliente": "Receita média em reais por cliente: receita dividida pelos clientes únicos.",
    "receita_por_mes": "Receita dos pedidos concluídos agrupada por mês.",
}

PARAMETROS = {
    "type": "object",
    "properties": {
        "categoria": {
            "type": "string",
            "description": "Categoria de produto para filtrar. Omita para considerar todas.",
        }
    },
    "required": [],
}

FERRAMENTAS = [
    {"type": "function", "function": {"name": nome, "description": descricao, "parameters": PARAMETROS}}
    for nome, descricao in DESCRICOES.items()
]


def executar(df, nome, argumentos):
    if nome not in DESCRICOES:
        return {"erro": f"Ferramenta desconhecida: {nome}"}
    categoria = argumentos.get("categoria")
    if categoria and metricas.filtrar(df, categoria).empty:
        return {"erro": "Categoria inexistente", "categorias": sorted(df["categoria"].dropna().unique().tolist())}
    resultado = getattr(metricas, nome)(df, categoria)
    if nome == "receita_por_mes":
        resultado = resultado.to_dict(orient="records")
    return {"resultado": resultado}
