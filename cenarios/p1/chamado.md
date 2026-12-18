# A carga rodou duas vezes e o faturamento dobrou

**De:** Diego, da Engenharia de Dados

> Ontem a carga da madrugada foi reexecutada depois de um susto, e hoje o
> faturamento por canal apareceu quase o **dobro** do normal. Desconfio que os
> pedidos entraram **repetidos** e a soma contou cada um duas vezes. O script da
> camada de consumo é o `chamados/p1.py`.

**Está resolvido quando:** a tabela `chamados.p1` tem a receita por canal contando **cada pedido uma única vez**, mesmo que ele apareça repetido na origem.

## Como resolver

1. Rode: `make rodar f=chamados/p1.py`
2. No `make psql`, veja os repetidos: `SELECT pedido_id, count(*) FROM chamados.p1_pedidos GROUP BY pedido_id HAVING count(*) > 1`.
3. Deixe a carga **idempotente** (um pedido conta uma vez), rode de novo e: `make conferir c=p1`

Não apague linhas da origem: a correção é **não contar duas vezes**, não mexer na fonte.
