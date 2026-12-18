# Onde olhar

Veja quais dias reprocessar e como eles estão hoje:

```sql
SELECT dia FROM chamados.s2_reprocessar;
SELECT s.* FROM chamados.s2 s JOIN chamados.s2_reprocessar m USING (dia);
```

Esses 3 dias estão pela metade e com `recalculado_em` vazio.
