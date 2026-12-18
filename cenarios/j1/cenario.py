# -*- coding: utf-8 -*-
"""j1: a receita por UF do painel inclui pedidos cancelados."""
from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "j1"
RES = "chamados.j1"


def abrir():
    preparar_schema()
    derrubar_tabelas(C)
    fonte("pedidos")[["pedido_id", "cliente_id", "status", "valor_total"]].to_sql(
        "j1_pedidos", motor(), schema="chamados", if_exists="replace", index=False)
    fonte("clientes")[["cliente_id", "uf"]].to_sql(
        "j1_clientes", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    np_ = valor("SELECT count(*) FROM chamados.j1_pedidos")
    nc = valor("SELECT count(*) FROM chamados.j1_clientes")
    if np_ != 2400 or nc != 200:
        return (False, "a fonte do chamado mudou (%s pedidos, %s clientes; esperado 2400 e 200): "
                       "reabra com make cenario c=j1" % (np_, nc))
    return (True, "a fonte do chamado esta intacta (2400 pedidos, 200 clientes)")


def _ref():
    df = sql("""SELECT c.uf, sum(p.valor_total) AS receita
                FROM chamados.j1_pedidos p JOIN chamados.j1_clientes c ON c.cliente_id=p.cliente_id
                WHERE p.status='concluido' GROUP BY c.uf""")
    return {str(r.uf): float(r.receita) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda nao existe %s: rode o script (make rodar f=chamados/j1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"uf", "receita"} <= cols:
        r.append((False, "%s precisa das colunas uf e receita" % RES))
        return r
    tab = sql("SELECT uf, receita FROM %s" % RES)
    do_aluno = {str(x.uf): float(x.receita) for x in tab.itertuples()}
    ref = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por UF (%s)" % ", ".join(sorted(ref))))
        return r
    erradas = [u for u in ref if abs(do_aluno[u] - ref[u]) > 0.5]
    if erradas:
        r.append((False, "a receita de %s ainda nao bate (os cancelados entram na soma?)" % ", ".join(sorted(erradas))))
    else:
        r.append((True, "a receita de cada UF bate com o financeiro (so pedidos concluidos)"))
    return r
