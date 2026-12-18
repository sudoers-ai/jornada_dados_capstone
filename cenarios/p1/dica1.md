# Onde olhar

No `make psql`, veja os repetidos:

```sql
SELECT pedido_id, count(*) FROM chamados.p1_pedidos
GROUP BY pedido_id HAVING count(*) > 1;
```

Esses pedidos estao entrando duas vezes na soma.
