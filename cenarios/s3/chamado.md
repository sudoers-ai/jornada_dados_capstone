# O dado ruim chegou ate a diretoria

**De:** Teresa, diretora de Operacoes

> Semana passada um lote de pedidos entrou **sujo** — com valor negativo e
> cliente que nao existe — e foi parar num relatorio meu sem ninguem perceber.
> Nao ha **verificacao de qualidade** entre a origem e a camada de consumo.
> Monte um **portao**: antes de publicar, cada lote passa por testes de dados.
> O script e o `chamados/s3.py`.

**Esta resolvido quando:** a tabela `chamados.s3` tem, para cada lote, se ele **passa** no portao de qualidade. O lote bom (`s3_lote_bom`) e aprovado; os quatro lotes com defeito (nulo, duplicado, negativo, orfao) sao **barrados**.

## As regras do portao

Um lote so passa se **todas** valerem:
- `pedido_id` sem nulo e **sem repetido** (chave);
- `valor_total` sem nulo e **nunca negativo**;
- `cliente_id` sempre existe em `chamados.s3_clientes`.

## Como resolver

1. Rode: `make rodar f=chamados/s3.py`. Hoje ele aprova tudo.
2. Escreva os testes de dados (as 3 regras) e aplique a cada lote.
3. Grave o veredicto (lote, aprovado) em `chamados.s3`, rode de novo e: `make conferir c=s3`
