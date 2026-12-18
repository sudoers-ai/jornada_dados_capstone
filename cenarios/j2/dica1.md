# Onde olhar

Compare os dois números no `make psql`:

```sql
SELECT count(*) FROM chamados.j2_entregas;   -- entregas
SELECT count(*) FROM chamados.j2_pedidos;    -- pedidos (inclui cancelados)
```

O script usa o segundo como denominador. Deveria usar o primeiro, por UF.
