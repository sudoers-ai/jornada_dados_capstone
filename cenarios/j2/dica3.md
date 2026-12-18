# Como resolver

Troque o denominador pelas entregas da UF. No pandas:

```python
entregas = ent.groupby("uf").size()
taxa = 100.0 * atrasadas.get(uf, 0) / entregas[uf]
```

(ou faça a conta direto no SQL com `count(*)` das entregas por UF). Rode de
novo e `make conferir c=j2`.
