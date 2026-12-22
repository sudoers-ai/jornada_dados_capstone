# -*- coding: utf-8 -*-
"""p3: a carga refaz os 180 dias; deveria ser incremental (so os dias novos)."""
import pandas as pd

from liga.cenarios import sql, motor, fonte, preparar_schema, derrubar_tabelas
from liga.banco import valor

C = "p3"
RES = "chamados.p3"
NOVOS = 10  # os ultimos NOVOS dias ficam de fora do historico (sao os "novos")


def _diario_fonte():
    ped = fonte("pedidos")
    ok = ped[ped["status"] == "concluido"]
    d = ok.groupby("data_pedido")["valor_total"].sum().reset_index()
    d.columns = ["dia", "receita"]
    return d.sort_values("dia").reset_index(drop=True)


def abrir():
    preparar_schema()
    derrubar_tabelas(C)
    ped = fonte("pedidos")[["pedido_id", "data_pedido", "status", "valor_total"]]
    ped.to_sql("p3_pedidos", motor(), schema="chamados", if_exists="replace", index=False)
    diario = _diario_fonte()
    corte = diario["dia"].iloc[-(NOVOS + 1)]          # os ultimos NOVOS dias ficam de fora
    base = diario[diario["dia"] <= corte].copy()
    base["origem"] = "historico"
    base.to_sql("p3", motor(), schema="chamados", if_exists="replace", index=False)


def desfazer():
    derrubar_tabelas(C)


def _intactos():
    n = valor("SELECT count(*) FROM chamados.p3_pedidos")
    if n != 5000:
        return (False, "a fonte do chamado mudou (%s pedidos; esperado 5000): reabra com make cenario c=p3" % n)
    return (True, "a fonte do chamado esta intacta (5000 pedidos)")


def _ref():
    df = sql("""SELECT data_pedido AS dia, sum(valor_total) AS receita
                FROM chamados.p3_pedidos WHERE status='concluido' GROUP BY data_pedido""")
    return {str(r.dia): float(r.receita) for r in df.itertuples()}


def conferir(aberto_em):
    r = [_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "sumiu %s: reabra com make cenario c=p3" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"dia", "receita", "origem"} <= cols:
        r.append((False, "%s precisa das colunas dia, receita e origem" % RES))
        return r
    tab = sql("SELECT dia, receita, origem FROM %s" % RES)
    ref = _ref()
    total_dias = len(ref)
    hist_esperado = total_dias - NOVOS
    if len(tab) != total_dias:
        r.append((False, "a tabela tem %d linhas; deveria ter %d (uma por dia, sem repetir)"
                  % (len(tab), total_dias)))
        return r
    do_aluno = {str(x.dia): float(x.receita) for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        r.append((False, "faltam ou sobram dias (esperado %d dias)" % total_dias))
        return r
    erradas = [d for d in ref if abs(do_aluno[d] - ref[d]) > 0.5]
    r.append((not erradas, "a receita de cada dia bate com a fonte"
              if not erradas else "a receita de %d dia(s) nao bate" % len(erradas)))
    n_hist = int((tab["origem"] == "historico").sum())
    n_inc = int((tab["origem"] == "incremental").sum())
    if n_hist == hist_esperado and n_inc == NOVOS:
        r.append((True, "o historico ficou intacto (%d dias) e so os %d dias novos entraram como incremental"
                  % (n_hist, n_inc)))
    elif n_hist == 0:
        r.append((False, "o historico sumiu: a tabela foi regravada inteira (o script faz isso como veio). "
                         "Reabra com make cenario c=p3 (o seu codigo fica em chamados/p3.anterior.py), "
                         "acrescente so os dias depois da marca d'agua, sem regravar a tabela, e rode de novo"))
    else:
        r.append((False, "a carga nao foi incremental: ha %d dias 'historico' e %d 'incremental' "
                         "(esperado %d e %d). Processe so os dias depois da marca d'agua"
                  % (n_hist, n_inc, hist_esperado, NOVOS)))
    return r
