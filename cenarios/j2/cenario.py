# -*- coding: utf-8 -*-
"""j2: a taxa de atraso divide pelo total de pedidos, nao pelas entregas."""
from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "j2"
RES = "chamados.j2"


def abrir():
    preparar_schema()
    derrubar_tabelas(C)
    fonte("entregas")[["pedido_id", "situacao"]].to_sql(
        "j2_entregas", motor(), schema="chamados", if_exists="replace", index=False)
    fonte("pedidos")[["pedido_id", "cliente_id"]].to_sql(
        "j2_pedidos", motor(), schema="chamados", if_exists="replace", index=False)
    fonte("clientes")[["cliente_id", "uf"]].to_sql(
        "j2_clientes", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    n = valor("SELECT count(*) FROM chamados.j2_entregas")
    if n != 4616:
        return (False, "a fonte do chamado mudou (%s entregas; esperado 4616): reabra com make cenario c=j2" % n)
    return (True, "a fonte do chamado esta intacta (4616 entregas)")


def _ref():
    df = sql("""
        SELECT c.uf,
               100.0 * sum((e.situacao='atrasada')::int) / count(*) AS taxa
        FROM chamados.j2_entregas e
        JOIN chamados.j2_pedidos p ON p.pedido_id = e.pedido_id
        JOIN chamados.j2_clientes c ON c.cliente_id = p.cliente_id
        GROUP BY c.uf
    """)
    return {str(r.uf): float(r.taxa) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda nao existe %s: rode o script (make rodar f=chamados/j2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"uf", "taxa_atraso_pct"} <= cols:
        r.append((False, "%s precisa das colunas uf e taxa_atraso_pct" % RES))
        return r
    tab = sql("SELECT uf, taxa_atraso_pct FROM %s" % RES)
    do_aluno = {str(x.uf): float(x.taxa_atraso_pct) for x in tab.itertuples()}
    ref = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por UF (%s)" % ", ".join(sorted(ref))))
        return r
    erradas = [u for u in ref if abs(do_aluno[u] - ref[u]) > 0.05]
    if erradas:
        r.append((False, "a taxa de %s ainda nao bate (o denominador sao as entregas, nao os pedidos)"
                  % ", ".join(sorted(erradas))))
    else:
        r.append((True, "a taxa de atraso por UF bate (atrasadas / entregas da UF)"))
    return r
