# Como resolver

Escreva uma função que aplica as 3 regras a um lote e devolve True/False:

```python
from liga.cenarios import sql

clientes = set(sql("SELECT cliente_id FROM chamados.s3_clientes")["cliente_id"])
def aprova(lote):
    df = sql("SELECT pedido_id, cliente_id, valor_total FROM chamados.%s" % lote)
    if df["pedido_id"].isnull().any() or df["pedido_id"].duplicated().any():
        return False
    if df["valor_total"].isnull().any() or (df["valor_total"] < 0).any():
        return False
    return set(df["cliente_id"]).issubset(clientes)
```

Grave `(lote, aprova(lote))` para cada lote em `chamados.s3`, rode e `make conferir c=s3`.
