# Como resolver

Leia a marca d'agua e processe so os dias novos, acrescentando (`append`):

```python
marca = sql("SELECT max(dia) AS m FROM chamados.p3")["m"][0]
novos = sql("SELECT data_pedido AS dia, sum(valor_total) AS receita "
            "FROM chamados.p3_pedidos WHERE status='concluido' AND data_pedido > %s "
            "GROUP BY data_pedido", str(marca))
novos["origem"] = "incremental"
novos.to_sql("p3", motor(), schema="chamados", if_exists="append", index=False)
```

Rode de novo e `make conferir c=p3`.
