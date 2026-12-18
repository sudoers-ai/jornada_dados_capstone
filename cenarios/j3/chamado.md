# O ranking de produtos mais vendidos saiu estranho

**De:** Bianca, de Produto

> Pedi o ranking de **quantidade vendida** por produto e o resultado não bate com
> o estoque: parece que ele está **contando pedidos**, não peças. Um produto que
> sai de 3 em 3 deveria aparecer bem mais alto. O script é o `chamados/j3.py`.

**Está resolvido quando:** a tabela `chamados.j3` tem, por produto, a **quantidade de peças vendidas** (a soma de `quantidade`), e não o número de linhas de item.

## Como resolver

1. Rode: `make rodar f=chamados/j3.py`
2. Veja um item no `make psql`: cada linha tem uma `quantidade` (1, 2 ou 3). Contar linhas joga tudo pra 1.
3. Some a `quantidade`, rode de novo e: `make conferir c=j3`
