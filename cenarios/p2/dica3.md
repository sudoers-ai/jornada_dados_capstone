# Como resolver

Não junte com os itens para somar o total do pedido. Agregue no grão do pedido:

```sql
SELECT cl.segmento, sum(p.valor_total)
FROM chamados.p2_pedidos p
JOIN chamados.p2_clientes cl ON cl.cliente_id = p.cliente_id
WHERE p.status='concluido' GROUP BY cl.segmento;
```

Rode de novo e `make conferir c=p2`.
