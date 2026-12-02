import json
import os

import requests
from dotenv import load_dotenv

from ferramentas import FERRAMENTAS, executar

load_dotenv()

URL = "https://openrouter.ai/api/v1/chat/completions"

SISTEMA = (
    "Você responde em português perguntas sobre vendas. "
    "Use as ferramentas para obter qualquer número e apenas explique o resultado. "
    "Nunca calcule nem invente valores. "
    "Se nenhuma ferramenta responder à pergunta, diga que não tem essa informação."
)


def chamar_modelo(mensagens):
    chave = os.getenv("OPENROUTER_API_KEY")
    if not chave:
        raise RuntimeError("Defina OPENROUTER_API_KEY no arquivo .env.")
    resposta = requests.post(
        URL,
        headers={"Authorization": f"Bearer {chave}"},
        json={
            "model": os.getenv("OPENROUTER_MODEL", "openrouter/free"),
            "messages": mensagens,
            "tools": FERRAMENTAS,
        },
        timeout=60,
    )
    resposta.raise_for_status()
    dados = resposta.json()
    if "choices" not in dados:
        raise RuntimeError(dados.get("error", {}).get("message", "Resposta inválida do modelo."))
    return dados["choices"][0]["message"]


def responder(df, historico):
    mensagens = [{"role": "system", "content": SISTEMA}, *historico]
    usadas = []
    for _ in range(5):
        mensagem = chamar_modelo(mensagens)
        chamadas = mensagem.get("tool_calls")
        if not chamadas:
            if not usadas and any(c.isdigit() for c in mensagem.get("content") or ""):
                return "Não consegui calcular essa resposta com as ferramentas. Tente reformular.", usadas
            return mensagem.get("content") or "O modelo não respondeu. Tente novamente.", usadas
        mensagens.append(mensagem)
        for chamada in chamadas:
            nome = chamada["function"]["name"]
            try:
                argumentos = json.loads(chamada["function"].get("arguments") or "{}") or {}
                resultado = executar(df, nome, argumentos)
            except json.JSONDecodeError:
                resultado = {"erro": "Argumentos inválidos"}
            usadas.append(nome)
            mensagens.append(
                {
                    "role": "tool",
                    "tool_call_id": chamada["id"],
                    "content": json.dumps(resultado, ensure_ascii=False),
                }
            )
    return "Não foi possível concluir a resposta. Tente novamente.", usadas
