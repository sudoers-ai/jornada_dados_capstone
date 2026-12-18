# -*- coding: utf-8 -*-
"""
Chamado p2: a receita por segmento de cliente.

Monta chamados.p2 (segmento, receita). Rode:

    make rodar f=chamados/p2.py
"""
from liga.cenarios import sql, motor

# o problema esta aqui: junta pedidos com itens so para "ter os itens", mas
# valor_total ja e o total do PEDIDO. A juncao repete o pedido uma vez por item
# (fan-out), e a soma por segmento infla na proporcao do numero de itens.
df = sql("""
    SELECT cl.segmento, p.valor_total
    FROM chamados.p2_pedidos p
    JOIN chamados.p2_itens i ON i.pedido_id = p.pedido_id
    JOIN chamados.p2_clientes cl ON cl.cliente_id = p.cliente_id
    WHERE p.status = 'concluido'
""")
receita = df.groupby("segmento")["valor_total"].sum().reset_index()
receita.columns = ["segmento", "receita"]
receita.to_sql("p2", motor(), schema="chamados", if_exists="replace", index=False)
print("receita por segmento gravada em chamados.p2")
