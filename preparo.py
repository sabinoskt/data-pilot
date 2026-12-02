import unicodedata

import pandas as pd

from config import ARQUIVO_BRUTO, ARQUIVO_LIMPO, COLUNAS, DATA_DIA_PRIMEIRO, STATUS


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", str(texto).strip().lower())
    return texto.encode("ascii", "ignore").decode()


def preparar():
    df = pd.read_csv(ARQUIVO_BRUTO, sep=None, engine="python")
    faltando = [c for c in COLUNAS.values() if c not in df.columns]
    if faltando:
        raise ValueError(f"Colunas não encontradas: {faltando}. Existentes: {list(df.columns)}. Ajuste config.py.")
    df = df.rename(columns={original: nome for nome, original in COLUNAS.items()})
    df["data"] = pd.to_datetime(df["data"], format="mixed", dayfirst=DATA_DIA_PRIMEIRO)
    mapa = {variante: padrao for padrao, variantes in STATUS.items() for variante in variantes}
    df["status"] = df["status"].map(normalizar).replace(mapa)
    df = df.drop_duplicates()
    df["quantidade"] = pd.to_numeric(df["quantidade"])
    df["preco"] = pd.to_numeric(df["preco"])
    df["receita"] = df["quantidade"] * df["preco"]
    df.to_csv(ARQUIVO_LIMPO, sep=";", decimal=",", index=False)
    return df


def carregar():
    return pd.read_csv(ARQUIVO_LIMPO, sep=";", decimal=",", parse_dates=["data"])


if __name__ == "__main__":
    print(f"{len(preparar())} linhas salvas em {ARQUIVO_LIMPO}")
