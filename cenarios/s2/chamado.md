# Reprocessar só os 3 dias que vieram errados

**De:** Diego, da Engenharia de Dados

> Descobrimos que a receita diária de **3 dias** foi calculada errada (veio pela
> metade) e ninguém viu. Preciso **corrigir só esses 3 dias** — sem refazer a
> tabela inteira, que é cara e arrisca mexer no que já está certo. A lista dos
> dias está em `chamados.s2_reprocessar`. O script é o `chamados/s2.py`.

**Está resolvido quando:** na tabela `chamados.s2`, os 3 dias de `chamados.s2_reprocessar` têm a receita certa e ficam marcados em `recalculado_em`; **todos os outros dias continuam intocados** (receita como estava e `recalculado_em` vazio).

## Como resolver

1. Leia `chamados/s2.py`: hoje ele recalcula **todos** os dias. Se você rodar assim, a tabela fica toda marcada; para ter o chamado de volta, reabra com `make cenario c=s2` (se você já mudou o arquivo, a sua versão fica em `chamados/s2.anterior.py`).
2. Veja quais dias reprocessar: `SELECT dia FROM chamados.s2_reprocessar` (`make psql`).
3. Atualize **só** esses dias (receita + `recalculado_em`), rode de novo e: `make conferir c=s2`
