# Onde olhar

Rode `make rodar f=chamados/j1.py` e depois, no `make psql`:

```sql
SELECT status, count(*) FROM chamados.j1_pedidos GROUP BY status;
```

Quanto a soma por UF muda se voce deixar de fora um dos status?
