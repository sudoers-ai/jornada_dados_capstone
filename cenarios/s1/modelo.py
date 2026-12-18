# -*- coding: utf-8 -*-
"""
Chamado s1: a dimensao de clientes (uma linha por cliente, com o valor atual).

Monta chamados.s1 (cliente_id, uf, cidade, segmento). Rode:

    make rodar f=chamados/s1.py
"""
from liga.cenarios import sql, motor

df = sql("SELECT cliente_id, versao, evento_em, uf, cidade, segmento FROM chamados.s1_eventos")

# o problema esta aqui: fica com o PRIMEIRO evento de cada cliente (o mais
# antigo). Quando o cliente mudou de UF ou segmento, isso pega o valor velho.
# O certo e o evento mais recente (maior evento_em).
atual = df.sort_values("evento_em").drop_duplicates("cliente_id", keep="first")
atual[["cliente_id", "uf", "cidade", "segmento"]].to_sql(
    "s1", motor(), schema="chamados", if_exists="replace", index=False)
print("dimensao de clientes gravada em chamados.s1 (%d clientes)" % len(atual))
