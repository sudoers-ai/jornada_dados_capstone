# Onde olhar

Compare o lote bom com um ruim no `make psql`:

```sql
SELECT min(valor_total), count(*), count(DISTINCT pedido_id) FROM chamados.s3_lote_bom;
SELECT min(valor_total), count(*), count(DISTINCT pedido_id) FROM chamados.s3_lote_neg;
```

Cada lote ruim viola uma das 3 regras do chamado.
