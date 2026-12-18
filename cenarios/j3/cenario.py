# -*- coding: utf-8 -*-
"""j3: o ranking conta linhas de item em vez de somar a quantidade."""
from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "j3"
RES = "chamados.j3"


def abrir():
    preparar_schema()
    derrubar_tabelas(C)
    fonte("itens")[["item_id", "produto", "quantidade"]].to_sql(
        "j3_itens", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    n = valor("SELECT count(*) FROM chamados.j3_itens")
    if n != 14976:
        return (False, "a fonte do chamado mudou (%s itens; esperado 14976): reabra com make cenario c=j3" % n)
    return (True, "a fonte do chamado esta intacta (14976 itens)")


def _ref():
    df = sql("SELECT produto, sum(quantidade) AS q FROM chamados.j3_itens GROUP BY produto")
    return {str(r.produto): int(r.q) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda nao existe %s: rode o script (make rodar f=chamados/j3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"produto", "quantidade"} <= cols:
        r.append((False, "%s precisa das colunas produto e quantidade" % RES))
        return r
    tab = sql("SELECT produto, quantidade FROM %s" % RES)
    do_aluno = {str(x.produto): float(x.quantidade) for x in tab.itertuples()}
    ref = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por produto (%d produtos)" % len(ref)))
        return r
    erradas = [p for p in ref if abs(do_aluno[p] - ref[p]) > 0.5]
    if erradas:
        r.append((False, "a quantidade de %s ainda nao bate (somar quantidade, nao contar linhas)"
                  % ", ".join(sorted(erradas))))
    else:
        r.append((True, "a quantidade vendida por produto bate (soma de quantidade)"))
    return r
