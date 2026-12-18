# -*- coding: utf-8 -*-
"""
Chamado j2: a taxa de atraso nas entregas, por UF.

Monta chamados.j2 (uf, taxa_atraso_pct). Rode:

    make rodar f=chamados/j2.py
"""
import pandas as pd

from liga.cenarios import sql, motor

ent = sql("""
    SELECT c.uf, e.situacao
    FROM chamados.j2_entregas e
    JOIN chamados.j2_pedidos p ON p.pedido_id = e.pedido_id
    JOIN chamados.j2_clientes c ON c.cliente_id = p.cliente_id
""")
atrasadas = ent[ent["situacao"] == "atrasada"].groupby("uf").size()

# o problema esta aqui: divide pelo numero de PEDIDOS da UF (inclui cancelados,
# que nunca viraram entrega), e nao pelo numero de ENTREGAS da UF.
pedidos = sql("""
    SELECT c.uf, count(*) AS n
    FROM chamados.j2_pedidos p
    JOIN chamados.j2_clientes c ON c.cliente_id = p.cliente_id
    GROUP BY c.uf
""").set_index("uf")["n"]

linhas = [(uf, 100.0 * atrasadas.get(uf, 0) / pedidos[uf]) for uf in pedidos.index]
pd.DataFrame(linhas, columns=["uf", "taxa_atraso_pct"]).to_sql(
    "j2", motor(), schema="chamados", if_exists="replace", index=False)
print("taxa de atraso por UF gravada em chamados.j2")
