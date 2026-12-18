# Reprocessar so os 3 dias que vieram errados

**De:** Diego, da Engenharia de Dados

> Descobrimos que a receita diaria de **3 dias** foi calculada errada (veio pela
> metade) e ninguem viu. Preciso **corrigir so esses 3 dias** — sem refazer a
> tabela inteira, que e cara e arrisca mexer no que ja esta certo. A lista dos
> dias esta em `chamados.s2_reprocessar`. O script e o `chamados/s2.py`.

**Esta resolvido quando:** na tabela `chamados.s2`, os 3 dias de `chamados.s2_reprocessar` tem a receita certa e ficam marcados em `recalculado_em`; **todos os outros dias continuam intocados** (receita como estava e `recalculado_em` vazio).

## Como resolver

1. Rode: `make rodar f=chamados/s2.py`. Hoje ele recalcula **todos** os dias.
2. Veja quais dias reprocessar: `SELECT dia FROM chamados.s2_reprocessar` (`make psql`).
3. Atualize **so** esses dias (receita + `recalculado_em`), rode de novo e: `make conferir c=s2`
