# A carga reprocessa 181 dias toda noite

**De:** Diego, da Engenharia de Dados

> A tabela de **receita por dia** da camada de consumo está sendo
> **refeita do zero** toda madrugada: 181 dias recalculados, sempre. Só chegam dados de dias
> novos — não faz sentido reprocessar o histórico inteiro. Deixa a carga
> **incremental**: só os dias novos. O script é o `chamados/p3.py`.

**Está resolvido quando:** a tabela `chamados.p3` tem **todos os dias** com a receita certa, mas as linhas do histórico (`origem = 'historico'`) **continuam como estavam** e só os dias novos entram como `origem = 'incremental'`.

## Como resolver

1. Leia `chamados/p3.py`: hoje ele apaga tudo e recalcula. Se você rodar assim, o histórico se perde; para ter o chamado de volta, reabra com `make cenario c=p3` (se você já mudou o arquivo, a sua versão fica em `chamados/p3.anterior.py`).
2. A tabela `chamados.p3` já vem com o histórico carregado. Qual é o **último dia** que já está lá? (a marca d'água)
3. Processe só os dias **depois** da marca d'água, acrescente, e: `make conferir c=p3`
