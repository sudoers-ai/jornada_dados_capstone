# O faturamento por segmento está inflado

**De:** Rafaela, da Controladoria

> O relatório de faturamento por **segmento de cliente** (varejo, atacado,
> assinatura) deu um número muito acima do real — parece multiplicado. Acho que
> a consulta está juntando com os **itens** e somando o valor do pedido uma vez
> por item. O script é o `chamados/p2.py`.

**Está resolvido quando:** a tabela `chamados.p2` tem a receita por segmento somando o `valor_total` de **cada pedido concluído uma vez** — sem a multiplicação que vem da junção com os itens.

## Como resolver

1. Rode: `make rodar f=chamados/p2.py`
2. Pense no **grão**: `valor_total` já é o total do pedido. Juntar com itens repete esse total uma vez por item.
3. Some no grão do pedido, rode de novo e: `make conferir c=p2`
