# -*- coding: utf-8 -*-
"""
Chamado p3: a receita por dia da camada de consumo, de forma INCREMENTAL.

A tabela chamados.p3 ja vem com o historico (origem='historico'). Depois de consertar, rode:

    make rodar f=chamados/p3.py
"""
from liga.cenarios import sql, motor

# o problema esta aqui: refaz a tabela inteira toda vez (if_exists='replace'),
# recalculando os 181 dias e apagando a marca do historico. Deveria processar
# so os dias novos (depois do ultimo dia ja carregado) e acrescentar.
diario = sql("""
    SELECT data_pedido AS dia, sum(valor_total) AS receita
    FROM chamados.p3_pedidos WHERE status='concluido' GROUP BY data_pedido
""")
diario["origem"] = "incremental"
diario.to_sql("p3", motor(), schema="chamados", if_exists="replace", index=False)
print("tabela chamados.p3 refeita (%d dias)" % len(diario))
