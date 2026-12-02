# Data Pilot

Painel de vendas em Python que também conversa: você pergunta em português e um agente de IA responde com as métricas que o código calculou.

Regra do projeto: o Python calcula, a IA só explica.

## Dados

Planilha de vendas de uma loja (`data/sales.csv`), usada nas aulas. O repositório base é indicado pelo Expert nas aulas em vídeo.

Os nomes das colunas esperadas ficam em `config.py`.

## Instalação

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

No Windows, ative com `.venv\Scripts\activate` e copie com `copy .env.example .env`.

## Configuração

Crie uma conta no OpenRouter e preencha o `.env`:

```
OPENROUTER_API_KEY=sua_chave
OPENROUTER_MODEL=openrouter/free
```

Se trocar de modelo, confira no OpenRouter se ele suporta chamada de ferramentas. O modelo gratuito tem limite de uso e uma resposta pode falhar às vezes.

## Como rodar

```bash
python preparo.py
streamlit run app.py
```

Rode `python preparo.py` novamente sempre que o `sales.csv` mudar.

## Ferramentas do modelo

Todas aceitam o parâmetro opcional `categoria`. As métricas usam pedidos concluídos, exceto a taxa de cancelamento, que considera todos os pedidos.

| Ferramenta | Retorno |
|---|---|
| `receita_total` | Receita total |
| `total_pedidos` | Número de pedidos |
| `ticket_medio` | Receita por pedido |
| `clientes_unicos` | Clientes diferentes |
| `taxa_cancelamento` | Percentual de pedidos cancelados |
| `receita_media_por_cliente` | Receita por cliente |
| `receita_por_mes` | Receita agrupada por mês |

## Melhoria escolhida

Métrica nova: receita média por cliente, no painel e no chat.
