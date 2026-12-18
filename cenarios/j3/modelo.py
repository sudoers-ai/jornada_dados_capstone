# -*- coding: utf-8 -*-
"""
Chamado j3: a quantidade vendida por produto.

Monta chamados.j3 (produto, quantidade). Rode:

    make rodar f=chamados/j3.py
"""
from liga.cenarios import sql, motor

df = sql("SELECT produto, quantidade FROM chamados.j3_itens")

# o problema esta aqui: conta quantas LINHAS de item tem cada produto, e nao a
# soma da coluna quantidade. Uma linha com quantidade 3 vale 3 pecas, nao 1.
ranking = df.groupby("produto").size().reset_index()
ranking.columns = ["produto", "quantidade"]
ranking.to_sql("j3", motor(), schema="chamados", if_exists="replace", index=False)
print("ranking gravado em chamados.j3 (%d produtos)" % len(ranking))
