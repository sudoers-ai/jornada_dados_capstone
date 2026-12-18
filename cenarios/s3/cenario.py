# -*- coding: utf-8 -*-
"""s3: nao ha portao de qualidade; escrever os testes que barram os lotes ruins."""
from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "s3"
RES = "chamados.s3"
LOTES = ["s3_lote_bom", "s3_lote_nulo", "s3_lote_dup", "s3_lote_neg", "s3_lote_orfao"]
# o veredicto correto: so o lote bom passa
REF = {"s3_lote_bom": True, "s3_lote_nulo": False, "s3_lote_dup": False,
       "s3_lote_neg": False, "s3_lote_orfao": False}


def abrir():
    import pandas as pd
    preparar_schema()
    derrubar_tabelas(C)
    ped = fonte("pedidos")[["pedido_id", "cliente_id", "data_pedido", "valor_total"]]
    fonte("clientes")[["cliente_id"]].to_sql(
        "s3_clientes", motor(), schema="chamados", if_exists="replace", index=False)

    bom = ped.iloc[0:100].copy()
    bom.to_sql("s3_lote_bom", motor(), schema="chamados", if_exists="replace", index=False)

    nulo = ped.iloc[100:200].copy()
    nulo.iloc[0:3, nulo.columns.get_loc("valor_total")] = None       # valor nulo
    nulo.to_sql("s3_lote_nulo", motor(), schema="chamados", if_exists="replace", index=False)

    dup = ped.iloc[200:300].copy()
    dup = pd.concat([dup, dup.iloc[0:3]], ignore_index=True)          # pedido_id repetido
    dup.to_sql("s3_lote_dup", motor(), schema="chamados", if_exists="replace", index=False)

    neg = ped.iloc[300:400].copy()
    neg.iloc[0:3, neg.columns.get_loc("valor_total")] = -10.0         # valor negativo
    neg.to_sql("s3_lote_neg", motor(), schema="chamados", if_exists="replace", index=False)

    orf = ped.iloc[400:500].copy()
    orf.iloc[0:3, orf.columns.get_loc("cliente_id")] = 99999          # cliente inexistente
    orf.to_sql("s3_lote_orfao", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    nc = valor("SELECT count(*) FROM chamados.s3_clientes")
    nb = valor("SELECT count(*) FROM chamados.s3_lote_bom")
    if nc != 200 or nb != 100:
        return (False, "a fonte do chamado mudou (%s clientes, %s no lote bom; esperado 200 e 100): "
                       "reabra com make cenario c=s3" % (nc, nb))
    return (True, "a fonte do chamado esta intacta (200 clientes, 5 lotes)")


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda nao existe %s: rode o script (make rodar f=chamados/s3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"lote", "aprovado"} <= cols:
        r.append((False, "%s precisa das colunas lote e aprovado" % RES))
        return r
    tab = sql("SELECT lote, aprovado FROM %s" % RES)
    do_aluno = {str(x.lote): bool(x.aprovado) for x in tab.itertuples()}
    if set(do_aluno) != set(LOTES):
        r.append((False, "o veredicto precisa de uma linha por lote (%s)" % ", ".join(LOTES)))
        return r
    passou_ruim = [l for l in LOTES if not REF[l] and do_aluno[l]]
    barrou_bom = [l for l in LOTES if REF[l] and not do_aluno[l]]
    if passou_ruim:
        r.append((False, "o portao DEIXOU PASSAR lote ruim: %s (falta a regra que pega esse defeito)"
                  % ", ".join(passou_ruim)))
    else:
        r.append((True, "o portao barrou todos os lotes com defeito (nulo, duplicado, negativo, orfao)"))
    if barrou_bom:
        r.append((False, "o portao barrou o lote bom (%s): as regras estao severas demais" % ", ".join(barrou_bom)))
    else:
        r.append((True, "o portao aprovou o lote bom"))
    return r
