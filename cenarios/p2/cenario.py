# -*- coding: utf-8 -*-
"""p2: a juncao com itens infla a receita por segmento (fan-out)."""
from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "p2"
RES = "chamados.p2"


def abrir():
    preparar_schema()
    derrubar_tabelas(C)
    fonte("pedidos")[["pedido_id", "cliente_id", "status", "valor_total"]].to_sql(
        "p2_pedidos", motor(), schema="chamados", if_exists="replace", index=False)
    fonte("itens")[["item_id", "pedido_id"]].to_sql(
        "p2_itens", motor(), schema="chamados", if_exists="replace", index=False)
    fonte("clientes")[["cliente_id", "segmento"]].to_sql(
        "p2_clientes", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    np_ = valor("SELECT count(*) FROM chamados.p2_pedidos")
    ni = valor("SELECT count(*) FROM chamados.p2_itens")
    if np_ != 5000 or ni != 14976:
        return (False, "a fonte do chamado mudou (%s pedidos, %s itens; esperado 5000 e 14976): "
                       "reabra com make cenario c=p2" % (np_, ni))
    return (True, "a fonte do chamado esta intacta (5000 pedidos, 14976 itens)")


def _ref():
    df = sql("""
        SELECT cl.segmento, sum(p.valor_total) AS receita
        FROM chamados.p2_pedidos p
        JOIN chamados.p2_clientes cl ON cl.cliente_id = p.cliente_id
        WHERE p.status='concluido' GROUP BY cl.segmento
    """)
    return {str(r.segmento): float(r.receita) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda nao existe %s: rode o script (make rodar f=chamados/p2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"segmento", "receita"} <= cols:
        r.append((False, "%s precisa das colunas segmento e receita" % RES))
        return r
    tab = sql("SELECT segmento, receita FROM %s" % RES)
    do_aluno = {str(x.segmento): float(x.receita) for x in tab.itertuples()}
    ref = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por segmento (%s)" % ", ".join(sorted(ref))))
        return r
    erradas = [k for k in ref if abs(do_aluno[k] - ref[k]) > 0.5]
    if erradas:
        r.append((False, "a receita de %s ainda esta inflada (a juncao com itens multiplica o pedido)"
                  % ", ".join(sorted(erradas))))
    else:
        r.append((True, "a receita por segmento soma cada pedido uma vez (sem fan-out dos itens)"))
    return r
