# O mesmo cliente aparece com dados diferentes

**De:** Marina, do Marketing

> Puxei a lista de clientes da camada de consumo e varios aparecem com **UF ou
> segmento trocados** em relacao ao que o cadastro mostra hoje. Parece que a
> plataforma esta pegando uma **versao antiga** do cliente. Os eventos de
> cadastro chegam repetidos e fora de ordem. O script e o `chamados/s1.py`.

**Esta resolvido quando:** a tabela `chamados.s1` tem **uma linha por cliente**, com os dados do evento **mais recente** (o maior `evento_em`).

## Como resolver

1. Rode: `make rodar f=chamados/s1.py`
2. Veja um cliente que mudou no `make psql`: `SELECT * FROM chamados.s1_eventos WHERE cliente_id = 15 ORDER BY evento_em`.
3. Fique com o evento mais **recente** de cada cliente, rode de novo e: `make conferir c=s1`
