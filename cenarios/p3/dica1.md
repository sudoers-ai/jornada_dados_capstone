# Onde olhar

No `make psql`, veja até onde vai o histórico já carregado:

```sql
SELECT max(dia) AS marca_dagua, count(*) FROM chamados.p3 WHERE origem='historico';
SELECT max(data_pedido) FROM chamados.p3_pedidos;
```

A diferença entre os dois são os dias novos — e só eles deveriam ser processados.
