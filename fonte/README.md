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

São **derivados do momento da Liga** (\`v1-padrao-2026-09\`) por
[\`extensao_capstone.py\`](./extensao_capstone.py): a mesma loja de todos os
cursos da Jornada, com **semente fixa**. Os CSVs já vêm no repositório; para
regenerar (idêntico, dentro do container, onde \`/momento\` existe):

\`\`\`bash
python3 fonte/extensao_capstone.py
\`\`\`

São 500 clientes, 5.000 pedidos e 181 dias de operação (de 2026-03-05 a
2026-09-01). O que é só do capstone — UF, segmento, canal, status e as
entregas — é uma extensão sobre o momento, que nunca altera uma linha dele.
Há ruído de propósito — pedidos cancelados, entregas atrasadas — sempre o mesmo.
