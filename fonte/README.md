# 🗃️ A fonte

Quatro arquivos que "chegam" todo dia, como se viessem do sistema transacional
da Liga (o e-commerce que entrega em SP, MG e RJ):

| Arquivo | Grão | Colunas |
|---|---|---|
| \`clientes.csv\` | um cliente | \`cliente_id, nome, uf, cidade, segmento, criado_em\` |
| \`pedidos.csv\` | um pedido | \`pedido_id, cliente_id, data_pedido, canal, status, valor_total\` |
| \`itens.csv\` | um item de pedido | \`item_id, pedido_id, produto_id, produto, quantidade, preco_unitario\` |
| \`entregas.csv\` | uma entrega (só pedidos concluídos) | \`pedido_id, data_pedido, prazo_entrega, entregue_em, situacao\` |

O pipeline da equipe lê estes arquivos como a camada de **aterrissagem**.

## Os dados são iguais em qualquer máquina

São gerados por [\`gerar.py\`](./gerar.py) com **semente fixa**. Os CSVs já vêm
no repositório; para regenerar (o resultado é idêntico):

\`\`\`bash
python3 fonte/gerar.py
\`\`\`

São 200 clientes, 2.400 pedidos e 180 dias de operação (de 2026-03-02 em diante).
Há ruído de propósito — pedidos cancelados, entregas atrasadas — sempre o mesmo.
