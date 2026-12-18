# Como resolver

Fique com o evento mais recente de cada cliente. No pandas:

```python
atual = df.sort_values("evento_em").drop_duplicates("cliente_id", keep="last")
```

(ou no SQL, `DISTINCT ON (cliente_id) ... ORDER BY cliente_id, evento_em DESC`).
Rode de novo e `make conferir c=s1`.
