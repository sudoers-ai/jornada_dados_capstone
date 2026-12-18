# -*- coding: utf-8 -*-
"""
Chamado j1: a receita por UF do painel.

Monta chamados.j1 (uf, receita) a partir de chamados.j1_pedidos e
chamados.j1_clientes. Rode:

    make rodar f=chamados/j1.py
"""
from liga.cenarios import sql, motor

# o problema esta aqui: soma TODOS os pedidos, inclusive os cancelados.
df = sql("""
    SELECT c.uf, p.valor_total
    FROM chamados.j1_pedidos p
    JOIN chamados.j1_clientes c ON c.cliente_id = p.cliente_id
""")
receita = df.groupby("uf")["valor_total"].sum().reset_index()
receita.columns = ["uf", "receita"]
receita.to_sql("j1", motor(), schema="chamados", if_exists="replace", index=False)
print("receita por UF gravada em chamados.j1 (%d linhas)" % len(receita))
