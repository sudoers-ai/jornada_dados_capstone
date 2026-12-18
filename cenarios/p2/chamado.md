# O faturamento por segmento esta inflado

**De:** Rafaela, do Financeiro

> O relatorio de faturamento por **segmento de cliente** (varejo, atacado,
> assinatura) deu um numero muito acima do real — parece multiplicado. Acho que
> a consulta esta juntando com os **itens** e somando o valor do pedido uma vez
> por item. O script e o `chamados/p2.py`.

**Esta resolvido quando:** a tabela `chamados.p2` tem a receita por segmento somando o `valor_total` de **cada pedido concluido uma vez** — sem a multiplicacao que vem da juncao com os itens.

## Como resolver

1. Rode: `make rodar f=chamados/p2.py`
2. Pense no **grao**: `valor_total` ja e o total do pedido. Juntar com itens repete esse total uma vez por item.
3. Some no grao do pedido, rode de novo e: `make conferir c=p2`
