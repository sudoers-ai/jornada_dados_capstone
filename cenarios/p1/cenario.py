# -*- coding: utf-8 -*-
"""p1: a ingestao nao e idempotente; pedidos repetidos dobram a soma."""
import pandas as pd

from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "p1"
RES = "chamados.p1"


def abrir():
    preparar_schema()
    derrubar_tabelas(C)
    ped = fonte("pedidos")[["pedido_id", "canal", "status", "valor_total"]]
    # a carga rodou duas vezes para um subconjunto fixo (pedido_id multiplo de 10)
    repetidos = ped[ped["pedido_id"] % 10 == 0]
    pd.concat([ped, repetidos], ignore_index=True).to_sql(
        "p1_pedidos", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    n = valor("SELECT count(*) FROM chamados.p1_pedidos")
    if n != 2640:
        return (False, "a fonte do chamado mudou (%s linhas; esperado 2640, com os repetidos): "
                       "reabra com make cenario c=p1" % n)
    return (True, "a fonte do chamado esta intacta (2640 linhas, com os repetidos)")


def _ref():
    df = sql("""
        SELECT canal, sum(valor_total) AS receita FROM (
            SELECT DISTINCT ON (pedido_id) pedido_id, canal, status, valor_total
            FROM chamados.p1_pedidos ORDER BY pedido_id
        ) u WHERE status='concluido' GROUP BY canal
    """)
    return {str(r.canal): float(r.receita) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda nao existe %s: rode o script (make rodar f=chamados/p1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"canal", "receita"} <= cols:
        r.append((False, "%s precisa das colunas canal e receita" % RES))
        return r
    tab = sql("SELECT canal, receita FROM %s" % RES)
    do_aluno = {str(x.canal): float(x.receita) for x in tab.itertuples()}
    ref = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por canal (%s)" % ", ".join(sorted(ref))))
        return r
    erradas = [k for k in ref if abs(do_aluno[k] - ref[k]) > 0.5]
    if erradas:
        r.append((False, "a receita de %s ainda conta pedidos repetidos (deduplicar por pedido_id)"
                  % ", ".join(sorted(erradas))))
    else:
        r.append((True, "a receita por canal conta cada pedido uma vez (carga idempotente)"))
    return r
