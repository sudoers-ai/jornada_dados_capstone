# A receita do painel não bate com a do financeiro

**De:** Rafaela, da Controladoria

> O painel de receita por UF que a plataforma publica está **acima** do que o
> nosso fechamento mostra, e a diferença é sempre para mais. O script que monta
> a tabela é o `chamados/j1.py`. Dá para deixar a receita
> **igual à do financeiro**?

**Está resolvido quando:** a tabela `chamados.j1` tem uma linha por UF (SP, MG, RJ) com a receita **só dos pedidos concluídos** — os cancelados não entram no faturamento.

## Como resolver

1. Rode e veja o que sai: `make rodar f=chamados/j1.py`
2. Olhe os status em `chamados.j1_pedidos` (`make psql`): há pedidos `cancelado` no meio.
3. Deixe de fora o que não faturou, rode de novo e confira: `make conferir c=j1`

Não apague pedidos da fonte: o que muda é **o que entra** na soma.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
