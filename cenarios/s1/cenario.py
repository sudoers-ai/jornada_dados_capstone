# -*- coding: utf-8 -*-
"""s1: eventos de cadastro repetidos e fora de ordem; ficar com o mais recente."""
import pandas as pd

from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "s1"
RES = "chamados.s1"
UFS = ["SP", "MG", "RJ"]
PROX_SEG = {"varejo": "atacado", "atacado": "assinatura", "assinatura": "varejo"}


def _eventos():
    cl = fonte("clientes")
    linhas = []
    for row in cl.itertuples(index=False):
        cid = int(row.cliente_id)
        nasce = pd.to_datetime(row.criado_em)
        linhas.append((cid, 1, row.criado_em, row.uf, row.cidade, row.segmento))
        uf_atual = row.uf
        if cid % 3 == 0:                                   # mudou de UF depois
            uf_atual = UFS[(UFS.index(row.uf) + 1) % 3]
            d2 = (nasce + pd.Timedelta(days=100)).date().isoformat()
            linhas.append((cid, 2, d2, uf_atual, row.cidade, row.segmento))
        if cid % 5 == 0:                                   # mudou de segmento depois
            d3 = (nasce + pd.Timedelta(days=200)).date().isoformat()
            linhas.append((cid, 3, d3, uf_atual, row.cidade, PROX_SEG[row.segmento]))
    df = pd.DataFrame(linhas, columns=["cliente_id", "versao", "evento_em", "uf", "cidade", "segmento"])
    # chegam fora de ordem: a versao mais antiga por ultimo
    return df.sort_values(["versao", "cliente_id"], ascending=[False, True]).reset_index(drop=True)


def abrir():
    preparar_schema()
    derrubar_tabelas(C)
    _eventos().to_sql("s1_eventos", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    n = valor("SELECT count(DISTINCT cliente_id) FROM chamados.s1_eventos")
    if n != 200:
        return (False, "a fonte do chamado mudou (%s clientes distintos; esperado 200): "
                       "reabra com make cenario c=s1" % n)
    return (True, "a fonte do chamado esta intacta (200 clientes, com varios eventos)")


def _ref():
    df = sql("""
        SELECT DISTINCT ON (cliente_id) cliente_id, uf, cidade, segmento
        FROM chamados.s1_eventos ORDER BY cliente_id, evento_em DESC, versao DESC
    """)
    return {int(r.cliente_id): (str(r.uf), str(r.cidade), str(r.segmento)) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda nao existe %s: rode o script (make rodar f=chamados/s1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"cliente_id", "uf", "cidade", "segmento"} <= cols:
        r.append((False, "%s precisa das colunas cliente_id, uf, cidade e segmento" % RES))
        return r
    tab = sql("SELECT cliente_id, uf, cidade, segmento FROM %s" % RES)
    if tab["cliente_id"].duplicated().any():
        r.append((False, "ha cliente repetido: a tabela precisa de uma linha por cliente"))
        return r
    do_aluno = {int(x.cliente_id): (str(x.uf), str(x.cidade), str(x.segmento)) for x in tab.itertuples()}
    ref = _ref()
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por cliente (%d clientes)" % len(ref)))
        return r
    erradas = [k for k in ref if do_aluno[k] != ref[k]]
    if erradas:
        r.append((False, "%d cliente(s) com a versao errada (ex.: cliente %s). Fique com o evento mais recente"
                  % (len(erradas), sorted(erradas)[0])))
    else:
        r.append((True, "cada cliente esta com o evento mais recente (maior evento_em)"))
    return r
