from pathlib import Path

BASE = Path(__file__).parent
ARQUIVO_BRUTO = BASE / "data" / "sales.csv"
ARQUIVO_LIMPO = BASE / "data" / "sales_clean.csv"

COLUNAS = {
    "pedido": "pedido_id",
    "data": "data_pedido",
    "cliente": "cliente",
    "categoria": "categoria",
    "quantidade": "quantidade",
    "preco": "valor_unitario",
    "status": "status",
}

DATA_DIA_PRIMEIRO = False

STATUS = {
    "concluido": ["concluido", "concluida", "completed"],
    "cancelado": ["cancelado", "cancelada", "canceled", "cancelled"],
}
