# Como resolver

Filtre os concluídos antes de somar. Na consulta, acrescente:

```sql
WHERE p.status = 'concluido'
```

(ou, no pandas: traga também `p.status` no `SELECT` e use
`df = df[df["status"] == "concluido"]` antes do `groupby`).
Rode de novo e `make conferir c=j1`.
