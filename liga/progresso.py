# -*- coding: utf-8 -*-
"""
make progresso / make status - onde a equipe esta na entrega.

Checagem LEVE: olha so se os arquivos de cada parte existem em entrega/, sem
rodar o pipeline. Para a prova de verdade (os contratos batem, o pipeline
roda, os testes passam), use  make conferir.
"""
import os
import sys

sys.path.insert(0, "/app")
from liga import contrato
from liga.banco import V, A, C, N, F

ENTREGA = os.path.join("/app", "entrega")


def _tem(caminho):
    return os.path.exists(os.path.join(ENTREGA, caminho))


def _conta(pasta, sufixo):
    base = os.path.join(ENTREGA, pasta)
    if not os.path.isdir(base):
        return 0
    return len([n for n in os.listdir(base) if n.endswith(sufixo)])


def _estado_parte(n):
    """Devolve True (completo), False (nada) ou None (iniciado) pela presenca dos arquivos."""
    if n == 1:
        return _tem("01_escopo.md")
    if n == 2:
        return _tem("02_requisitos.md")
    if n == 3:
        tem_doc = _tem("03_arquitetura.md")
        adrs = _conta("adr", ".md")
        return tem_doc and adrs >= 3 if (tem_doc or adrs) else False
    if n == 4:
        return _tem("pipeline/rodar.py")
    if n == 5:
        c = (_conta("contratos", ".yml") + _conta("contratos", ".yaml")) > 0
        t = _conta("testes", ".py") > 0
        return (c and t) if (c or t) else False
    if n == 6:
        a = _tem("orquestracao/fluxo.yml")
        b = _tem("monitoramento/slo.yml")
        c = _tem("runbook.md")
        return (a and b and c) if (a or b or c) else False
    if n == 7:
        a = _tem("governanca/catalogo.yml")
        b = _tem("governanca/linhagem.yml")
        return (a and b) if (a or b) else False
    if n == 8:
        a = _tem("custos.md")
        b = _tem("README.md")
        return (a and b) if (a or b) else False
    return False


def progresso():
    feitas = 0
    print()
    print("%sO contrato da plataforma%s  (as oito partes da entrega)" % (N, F))
    print()
    for n, titulo, _ in contrato.PARTES:
        e = _estado_parte(n)
        if e is True:
            feitas += 1
            marca = "%s✅%s" % (V, F)
            obs = ""
        elif e is None:
            marca = "%s🟡%s" % (A, F)
            obs = "%s(comecada)%s" % (C, F)
        else:
            marca = "%s⬜%s" % (C, F)
            obs = ""
        print("  %s  %d %-34s %s" % (marca, n, titulo, obs))
    print()
    barra = "█" * feitas + "░" * (8 - feitas)
    print("  %s  %d de 8 partes com os arquivos presentes" % (barra, feitas))
    if feitas < 8:
        print("  %sA prova de verdade e  make conferir  (ela roda o pipeline e os testes).%s" % (C, F))
    else:
        print("  %sTudo presente. Rode  make conferir  para provar que roda.%s" % (C, F))
    print()
    return feitas


if __name__ == "__main__":
    progresso()
