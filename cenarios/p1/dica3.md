# Como resolver

Deduplique por `pedido_id` antes de somar. No pandas:

```python
df = df.drop_duplicates("pedido_id")
```

(ou no SQL, `SELECT DISTINCT ON (pedido_id) ...` antes do `GROUP BY canal`).
Rode de novo e `make conferir c=p1`.
