# O ranking de produtos mais vendidos saiu estranho

**De:** Bianca, de Produto

> Pedi o ranking de **quantidade vendida** por produto e o resultado nao bate com
> o estoque: parece que ele esta **contando pedidos**, nao pecas. Um produto que
> sai de 3 em 3 deveria aparecer bem mais alto. O script e o `chamados/j3.py`.

**Esta resolvido quando:** a tabela `chamados.j3` tem, por produto, a **quantidade de pecas vendidas** (a soma de `quantidade`), e nao o numero de linhas de item.

## Como resolver

1. Rode: `make rodar f=chamados/j3.py`
2. Veja um item no `make psql`: cada linha tem uma `quantidade` (1, 2 ou 3). Contar linhas joga tudo pra 1.
3. Some a `quantidade`, rode de novo e: `make conferir c=j3`
