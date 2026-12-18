# -*- coding: utf-8 -*-
"""
Chamado p1: a receita por canal da camada de consumo.

Monta chamados.p1 (canal, receita). Rode:

    make rodar f=chamados/p1.py
"""
from liga.cenarios import sql, motor

# o problema esta aqui: a ingestao nao e idempotente. A carga rodou duas vezes e
# alguns pedidos entraram repetidos; somar direto conta o mesmo pedido mais de
# uma vez. A soma deveria usar cada pedido_id uma unica vez.
df = sql("SELECT pedido_id, canal, status, valor_total FROM chamados.p1_pedidos WHERE status='concluido'")
receita = df.groupby("canal")["valor_total"].sum().reset_index()
receita.columns = ["canal", "receita"]
receita.to_sql("p1", motor(), schema="chamados", if_exists="replace", index=False)
print("receita por canal gravada em chamados.p1")
