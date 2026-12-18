# A receita do painel nao bate com a do financeiro

**De:** Rafaela, do Financeiro

> O painel de receita por UF que a plataforma publica esta **acima** do que o
> nosso fechamento mostra, e a diferenca e sempre para mais. O script que monta
> a tabela e o `chamados/j1.py`. Da para deixar a receita **igual a do
> financeiro**?

**Esta resolvido quando:** a tabela `chamados.j1` tem uma linha por UF (SP, MG, RJ) com a receita **so dos pedidos concluidos** — os cancelados nao entram no faturamento.

## Como resolver

1. Rode e veja o que sai: `make rodar f=chamados/j1.py`
2. Olhe os status em `chamados.j1_pedidos` (`make psql`): ha pedidos `cancelado` no meio.
3. Deixe de fora o que nao faturou, rode de novo e confira: `make conferir c=j1`

Nao apague pedidos da fonte: o que muda e **o que entra** na soma.
