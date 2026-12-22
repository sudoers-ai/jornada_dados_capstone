# -*- coding: utf-8 -*-
"""s2: 3 dias vieram errados; reprocessar so eles, sem tocar nos outros."""
from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "s2"
RES = "chamados.s2"


def _diario():
    ped = fonte("pedidos")
    ok = ped[ped["status"] == "concluido"]
    d = ok.groupby("data_pedido")["valor_total"].sum().reset_index()
    d.columns = ["dia", "receita"]
    return d.sort_values("dia").reset_index(drop=True)


def abrir():
    import pandas as pd
    preparar_schema()
    derrubar_tabelas(C)
    fonte("pedidos")[["pedido_id", "data_pedido", "status", "valor_total"]].to_sql(
        "s2_pedidos", motor(), schema="chamados", if_exists="replace", index=False)
    diario = _diario()
    maus = [diario["dia"].iloc[9], diario["dia"].iloc[89], diario["dia"].iloc[169]]
    s2 = diario.copy()
    s2["recalculado_em"] = ""                              # ninguem recalculou ainda
    s2.loc[s2["dia"].isin(maus), "receita"] = s2["receita"] * 0.5   # os 3 dias vieram pela metade
    s2.to_sql("s2", motor(), schema="chamados", if_exists="replace", index=False)
    pd.DataFrame({"dia": maus}).to_sql("s2_reprocessar", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    n = valor("SELECT count(*) FROM chamados.s2_pedidos")
    if n != 5000:
        return (False, "a fonte do chamado mudou (%s pedidos; esperado 5000): reabra com make cenario c=s2" % n)
    return (True, "a fonte do chamado esta intacta (5000 pedidos)")


def _ref():
    df = sql("""SELECT data_pedido AS dia, sum(valor_total) AS receita
                FROM chamados.s2_pedidos WHERE status='concluido' GROUP BY data_pedido""")
    return {str(r.dia): float(r.receita) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "sumiu %s: reabra com make cenario c=s2" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"dia", "receita", "recalculado_em"} <= cols:
        r.append((False, "%s precisa das colunas dia, receita e recalculado_em" % RES))
        return r
    ref = _ref()
    maus = {str(x.dia) for x in sql("SELECT dia FROM chamados.s2_reprocessar").itertuples()}
    tab = sql("SELECT dia, receita, recalculado_em FROM %s" % RES)
    if len(tab) != len(ref):
        r.append((False, "a tabela tem %d linhas; deveria ter %d (uma por dia)" % (len(tab), len(ref))))
        return r
    receita = {str(x.dia): float(x.receita) for x in tab.itertuples()}
    marcados = {str(x.dia) for x in tab.itertuples()
                if x.recalculado_em is not None and str(x.recalculado_em).strip()}
    erradas = [d for d in ref if abs(receita.get(d, 0) - ref[d]) > 0.5]
    if erradas:
        r.append((False, "a receita de %d dia(s) ainda nao bate (inclui os 3 que vieram errados)" % len(erradas)))
    else:
        r.append((True, "a receita de todos os dias bate com a fonte (os 3 dias foram corrigidos)"))
    if marcados == maus:
        r.append((True, "so os 3 dias de s2_reprocessar ficaram marcados; os outros nao foram tocados"))
    elif len(marcados) == len(ref):
        r.append((False, "todos os %d dias ficaram marcados: a tabela foi recalculada inteira (o script faz "
                         "isso como veio). Reabra com make cenario c=s2 (o seu codigo fica em "
                         "chamados/s2.anterior.py), atualize so os 3 dias de s2_reprocessar e rode de novo"
                  % len(marcados)))
    elif marcados - maus:
        r.append((False, "voce recalculou dias demais (%d marcados; so os 3 de s2_reprocessar deveriam ser)"
                  % len(marcados)))
    else:
        r.append((False, "faltou marcar em recalculado_em os dias reprocessados (%d de 3)" % len(marcados & maus)))
    return r
