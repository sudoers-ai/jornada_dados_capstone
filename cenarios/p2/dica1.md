# Onde olhar

Compare as duas somas no `make psql`:

```sql
SELECT sum(valor_total) FROM chamados.p2_pedidos WHERE status='concluido';
SELECT sum(p.valor_total) FROM chamados.p2_pedidos p
  JOIN chamados.p2_itens i ON i.pedido_id=p.pedido_id WHERE p.status='concluido';
```

A segunda e bem maior. O script usa a segunda.
