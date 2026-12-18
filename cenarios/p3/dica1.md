# Onde olhar

No `make psql`, veja ate onde vai o historico ja carregado:

```sql
SELECT max(dia) AS marca_dagua, count(*) FROM chamados.p3 WHERE origem='historico';
SELECT max(data_pedido) FROM chamados.p3_pedidos;
```

A diferenca entre os dois sao os dias novos — e so eles deveriam ser processados.
