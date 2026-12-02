def filtrar(df, categoria=None):
    if categoria:
        return df[df["categoria"].str.casefold() == categoria.casefold()]
    return df


def concluidos(df, categoria=None):
    df = filtrar(df, categoria)
    return df[df["status"] == "concluido"]


def receita_total(df, categoria=None):
    return round(float(concluidos(df, categoria)["receita"].sum()), 2)


def total_pedidos(df, categoria=None):
    return int(concluidos(df, categoria)["pedido"].nunique())


def ticket_medio(df, categoria=None):
    pedidos = total_pedidos(df, categoria)
    return round(receita_total(df, categoria) / pedidos, 2) if pedidos else 0.0


def clientes_unicos(df, categoria=None):
    return int(concluidos(df, categoria)["cliente"].nunique())


def taxa_cancelamento(df, categoria=None):
    df = filtrar(df, categoria)
    total = df["pedido"].nunique()
    cancelados = df[df["status"] == "cancelado"]["pedido"].nunique()
    return round(float(cancelados / total * 100), 2) if total else 0.0


def receita_media_por_cliente(df, categoria=None):
    clientes = clientes_unicos(df, categoria)
    return round(receita_total(df, categoria) / clientes, 2) if clientes else 0.0


def receita_por_mes(df, categoria=None):
    base = concluidos(df, categoria)
    meses = base["data"].dt.strftime("%Y-%m").rename("mes")
    return base.groupby(meses)["receita"].sum().round(2).reset_index()
