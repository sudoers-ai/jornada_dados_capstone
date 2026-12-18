# O dado ruim chegou até a diretoria

**De:** Teresa, diretora de Operações

> Semana passada um lote de pedidos entrou **sujo** — com valor negativo e
> cliente que não existe — e foi parar num relatório meu sem ninguém perceber.
> Não há **verificação de qualidade** entre a origem e a camada de consumo.
> Monte um **portão**: antes de publicar, cada lote passa por testes de dados.
> O script é o `chamados/s3.py`.

**Está resolvido quando:** a tabela `chamados.s3` tem, para cada lote, se ele **passa** no portão de qualidade. O lote bom (`s3_lote_bom`) é aprovado; os quatro lotes com defeito (nulo, duplicado, negativo, órfão) são **barrados**.

## As regras do portão

Um lote só passa se **todas** valerem:
- `pedido_id` sem nulo e **sem repetido** (chave);
- `valor_total` sem nulo e **nunca negativo**;
- `cliente_id` sempre existe em `chamados.s3_clientes`.

## Como resolver

1. Rode: `make rodar f=chamados/s3.py`. Hoje ele aprova tudo.
2. Escreva os testes de dados (as 3 regras) e aplique a cada lote.
3. Grave o veredicto (lote, aprovado) em `chamados.s3`, rode de novo e: `make conferir c=s3`
