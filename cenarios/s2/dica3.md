# Como resolver

Percorra só os dias de `chamados.s2_reprocessar` e faça um `UPDATE` em cada um,
com a receita certa e a marca `recalculado_em`:

```python
from liga.cenarios import executar

for dia in sql("SELECT dia FROM chamados.s2_reprocessar")["dia"]:
    nova = sql("SELECT sum(valor_total) AS r FROM chamados.s2_pedidos "
               "WHERE status='concluido' AND data_pedido=%s", dia)["r"][0]
    executar("UPDATE chamados.s2 SET receita=%s, recalculado_em='%s' WHERE dia='%s'"
             % (float(nova), datetime.datetime.now().isoformat(timespec='seconds'), dia), mostrar=False)
```

Rode de novo e `make conferir c=s2`.
