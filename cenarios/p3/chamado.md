# A carga reprocessa 180 dias toda noite

**De:** Diego, da Engenharia de Dados

> A tabela de **receita por dia** da camada de consumo esta sendo **refeita do
> zero** toda madrugada: 180 dias recalculados, sempre. So chegam dados de dias
> novos — nao faz sentido reprocessar o historico inteiro. Deixa a carga
> **incremental**: so os dias novos. O script e o `chamados/p3.py`.

**Esta resolvido quando:** a tabela `chamados.p3` tem **todos os dias** com a receita certa, mas as linhas do historico (`origem = 'historico'`) **continuam como estavam** e so os dias novos entram como `origem = 'incremental'`.

## Como resolver

1. Rode: `make rodar f=chamados/p3.py`. Hoje ele apaga tudo e recalcula.
2. A tabela `chamados.p3` ja vem com o historico carregado. Qual e o **ultimo dia** que ja esta la? (a marca d'agua)
3. Processe so os dias **depois** da marca d'agua, acrescente, e: `make conferir c=p3`
