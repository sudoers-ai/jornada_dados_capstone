# -*- coding: utf-8 -*-
"""
Chamado s2: corrigir a receita diaria SO dos dias que vieram errados.

A tabela chamados.s2 ja existe (um dia por linha). Depois de consertar, rode:

    make rodar f=chamados/s2.py
"""
import datetime

from liga.cenarios import sql, motor

# o problema esta aqui: recalcula e sobrescreve TODOS os dias (e marca todos
# como recalculados). Deveria tocar so os 3 dias de chamados.s2_reprocessar.
diario = sql("""
    SELECT data_pedido AS dia, sum(valor_total) AS receita
    FROM chamados.s2_pedidos WHERE status='concluido' GROUP BY data_pedido
""")
diario["recalculado_em"] = datetime.datetime.now().isoformat(timespec="seconds")
diario.to_sql("s2", motor(), schema="chamados", if_exists="replace", index=False)
print("tabela chamados.s2 recalculada inteira (%d dias)" % len(diario))
