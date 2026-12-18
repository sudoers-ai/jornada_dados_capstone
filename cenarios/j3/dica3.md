# Como resolver

Troque a contagem de linhas pela soma da quantidade:

```python
ranking = df.groupby("produto")["quantidade"].sum().reset_index()
```

(ou `SELECT produto, sum(quantidade) ... GROUP BY produto`). Rode de novo e
`make conferir c=j3`.
