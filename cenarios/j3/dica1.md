# Onde olhar

No `make psql`, compare as duas contas:

```sql
SELECT produto, count(*) AS linhas, sum(quantidade) AS pecas
FROM chamados.j3_itens GROUP BY produto ORDER BY pecas DESC;
```

`linhas` e `pecas` sao bem diferentes. O script usa `linhas`.
