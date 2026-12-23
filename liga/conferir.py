# -*- coding: utf-8 -*-
"""
make conferir - a entrega esta completa e roda?

Esta e a CONFERENCIA AUTOMATICA do capstone. Ela verifica, parte por parte,
que a entrega da equipe (em entrega/) esta completa e FUNCIONA:

  - os arquivos exigidos pelo contrato estao presentes e preenchidos;
  - o pipeline da equipe sobe e produz a camada de consumo (schema %s);
  - os contratos de dados batem com as tabelas produzidas;
  - os testes da equipe passam.

Ela NAO da nota e NAO julga a qualidade das escolhas: isso e da banca, pela
rubrica (docs/rubrica.md). Aqui so vale completo x incompleto, roda x nao roda.

    make conferir          confere a entrega inteira
    make conferir p=4      confere so uma parte (de 1 a 8)
""" % None
import json
import os
import re
import subprocess
import sys

import yaml

sys.path.insert(0, "/app")
from liga import contrato
from liga.banco import V, A, R, C, N, F, valor, colunas_de

SCHEMA = contrato.SCHEMA_GOLD
ENTREGA = os.path.join("/app", "entrega")
MANIFESTO = os.path.join(ENTREGA, "evidencias", "manifesto.json")
# o texto de cada modelo (e do entrega/README.md) em cada versao publicada. A conferencia
# compara com ele, e nao com o disco: a equipe pode preencher ou mover os arquivos de templates/.
# Mudou um modelo? acrescente a versao nova (tests/testar_modelos.py avisa).
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "modelos_originais.json"),
          encoding="utf-8") as _fh:
    ORIGINAIS = json.load(_fh)

# uma linha do foco: "foco: rag", "Foco: rag", "- foco: rag", "**Foco:** rag"
LINHA_DO_FOCO = re.compile(r"[\s>*_`+#-]*foco[\s*_`]*:")

_cache_pipeline = None


def p(caminho):
    return os.path.join(ENTREGA, caminho)


def existe(caminho):
    return os.path.exists(p(caminho))


def ler(arquivo):
    """O texto do arquivo. Quem salvou no Windows em ANSI ou UTF-16 preencheu do mesmo jeito."""
    with open(arquivo, "rb") as fh:
        dados = fh.read()
    if dados[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return dados.decode("utf-16", "replace")
    try:
        return dados.decode("utf-8-sig")
    except UnicodeDecodeError:
        return dados.decode("cp1252", "replace")


def texto(caminho):
    try:
        return ler(p(caminho))
    except OSError:
        return ""


def carregar_yaml(caminho):
    try:
        return yaml.safe_load(ler(p(caminho))) or {}
    except Exception:  # noqa: BLE001
        return None


def yaml_que_nao_abre(caminho):
    """O item a mostrar quando o arquivo existe e o YAML nao abre; None nos outros casos (se o
    arquivo nao existe, quem chamou ja diz que falta)."""
    try:
        yaml.safe_load(ler(p(caminho)))
    except OSError:
        return None
    except Exception as e:  # noqa: BLE001
        marca = getattr(e, "problem_mark", None)
        linha = ", perto da linha %d" % (marca.line + 1) if marca else ""
        return ("x", "Não consegui ler entrega/%s%s. Se o texto tem dois-pontos (:), ponha o texto entre aspas."
                % (caminho, linha))
    return None


def miolo(t):
    """O que sobra de um .md sem os comentarios e a linha do foco. As citacoes contam: as que o
    modelo ja traz se anulam na comparacao com ele."""
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    linhas = [" ".join(l.split()) for l in t.splitlines()]
    return [l for l in linhas if l and not LINHA_DO_FOCO.match(l.lower())]


# nestes modelos a equipe pode manter tudo, desde que diga o porque em descricao
COM_PORQUE = ("fluxo.yml", "slo.yml")


def sem_porque(equipe, modelo):
    """O .yml da equipe sem o que nao explica nada: descricao vazia, apagada ou a do modelo (mudando
    so os espacos) vale a do modelo. Comentario o YAML ja descarta."""
    if isinstance(equipe, list) and isinstance(modelo, list) and len(equipe) == len(modelo):
        return [sem_porque(e, m) for e, m in zip(equipe, modelo)]
    if not (isinstance(equipe, dict) and isinstance(modelo, dict)):
        return equipe
    saida = {k: sem_porque(v, modelo.get(k)) for k, v in equipe.items()}
    escrito, veio = (" ".join(str(d.get("descricao") or "").split()) for d in (equipe, modelo))
    if escrito in ("", veio):
        saida.pop("descricao", None)
        if "descricao" in modelo:
            saida["descricao"] = modelo["descricao"]
    return saida


def e_o_modelo(caminho, modelo):
    """True quando o arquivo da entrega nao tem nada que o modelo ja nao trouxesse."""
    originais = ORIGINAIS[modelo]
    if caminho.endswith(".md"):
        return not set(miolo(texto(caminho))) - {l for o in originais for l in miolo(o)}
    dado, publicados = carregar_yaml(caminho), [yaml.safe_load(o) for o in originais]
    if modelo in COM_PORQUE:
        return any(sem_porque(dado, o) == o for o in publicados)
    return dado in publicados


def nao_preenchido(caminho, modelo):
    if modelo in COM_PORQUE:
        return ("x", "entrega/%s: Está igual ao modelo. Se a equipe decidiu manter, escreva o porquê "
                     "em descricao; comentário não conta." % caminho)
    return ("x", "entrega/%s ainda e o modelo, sem preencher (templates/%s): escreva o da equipe"
            % (caminho, modelo))


def globs(pasta, sufixo):
    base = p(pasta)
    if not os.path.isdir(base):
        return []
    return sorted(os.path.join(pasta, n) for n in os.listdir(base) if n.endswith(sufixo))


def rodar_pipeline():
    """Executa o pipeline da equipe UMA vez por conferencia. Devolve (ok, saida)."""
    global _cache_pipeline
    if _cache_pipeline is not None:
        return _cache_pipeline
    if not existe("pipeline/rodar.py"):
        _cache_pipeline = (False, "falta entrega/pipeline/rodar.py")
        return _cache_pipeline
    # o manifesto e a evidencia DESTA execucao: o de uma execucao antiga sai
    if os.path.exists(MANIFESTO):
        os.remove(MANIFESTO)
    r = subprocess.run([sys.executable, p("pipeline/rodar.py")],
                       capture_output=True, text=True, errors="replace", cwd="/app")
    _cache_pipeline = (r.returncode == 0, (r.stdout + r.stderr)[-1500:])
    return _cache_pipeline


# ---- cada parte devolve uma lista de (simbolo, texto) --------------------
def parte_1():
    itens = []
    if not existe("01_escopo.md") or len(texto("01_escopo.md").strip()) < 80:
        itens.append(("x", "falta entrega/01_escopo.md com o problema de negocio e o escopo (use templates/01_escopo.md)"))
        return itens
    if e_o_modelo("01_escopo.md", "01_escopo.md"):
        return [nao_preenchido("01_escopo.md", "01_escopo.md")]
    itens.append(("ok", "entrega/01_escopo.md presente e preenchido"))
    # o foco vale fora dos comentarios: o modelo cita as duas opcoes dentro deles
    t = re.sub(r"<!--.*?-->", "", texto("01_escopo.md"), flags=re.S).lower()
    foco = [f for f in ("analytics", "rag") if re.search(r"foco[\s*_`]*:[\s*_`]*%s" % f, t)]
    if foco:
        itens.append(("ok", "foco escolhido e declarado: %s" % foco[0]))
    else:
        itens.append(("x", "declare o foco no escopo com a linha 'foco: analytics' ou 'foco: rag'"))
    return itens


def parte_2():
    itens = []
    if not existe("02_requisitos.md") or len(texto("02_requisitos.md").strip()) < 80:
        itens.append(("x", "falta entrega/02_requisitos.md (use templates/02_requisitos.md)"))
        return itens
    if e_o_modelo("02_requisitos.md", "02_requisitos.md"):
        return [nao_preenchido("02_requisitos.md", "02_requisitos.md")]
    itens.append(("ok", "entrega/02_requisitos.md presente e preenchido"))
    t = texto("02_requisitos.md").lower()
    faltam = [n for n in contrato.NFRS if n not in t]
    if faltam:
        nomes = {"seguran": "seguranca"}
        itens.append(("x", "os requisitos nao funcionais precisam tratar: %s"
                      % ", ".join(nomes.get(f, f) for f in faltam)))
    else:
        itens.append(("ok", "os cinco requisitos nao funcionais aparecem (frescor, volume, custo, seguranca, disponibilidade)"))
    return itens


def parte_3():
    itens = []
    if not existe("03_arquitetura.md") or len(texto("03_arquitetura.md").strip()) < 80:
        itens.append(("x", "falta entrega/03_arquitetura.md com o desenho da solucao (use templates/03_arquitetura.md)"))
    elif e_o_modelo("03_arquitetura.md", "03_arquitetura.md"):
        itens.append(nao_preenchido("03_arquitetura.md", "03_arquitetura.md"))
    else:
        itens.append(("ok", "entrega/03_arquitetura.md presente"))
    adrs = globs("adr", ".md")
    adrs = [a for a in adrs if os.path.basename(a).startswith("adr-")]
    cheios = [a for a in adrs if not e_o_modelo(a, "adr.md")]
    if len(cheios) >= 3:
        itens.append(("ok", "%d ADRs em entrega/adr/ (minimo 3)" % len(cheios)))
    else:
        copias = len(adrs) - len(cheios)
        itens.append(("x", "entrega/adr/ precisa de ao menos 3 decisoes adr-*.md preenchidas (tem %d%s; use templates/adr.md)"
                      % (len(cheios), ", mais %d igual ao modelo" % copias if copias else "")))
    return itens


def parte_4():
    itens = []
    ok, saida = rodar_pipeline()
    if not ok:
        itens.append(("x", "o pipeline da equipe nao rodou (entrega/pipeline/rodar.py). Fim da saida:\n      " + saida.replace("\n", "\n      ")))
        return itens
    itens.append(("ok", "o pipeline rodou sem erro (entrega/pipeline/rodar.py)"))
    try:
        n = valor("SELECT count(*) FROM information_schema.tables WHERE table_schema=%s", SCHEMA)
    except Exception as e:  # noqa: BLE001
        itens.append(("x", "nao deu para ler o banco apos o pipeline: %s" % str(e).splitlines()[0]))
        return itens
    if n and n > 0:
        itens.append(("ok", "a camada de consumo tem %d tabela(s) no schema %s" % (n, SCHEMA)))
    else:
        itens.append(("x", "o pipeline rodou, mas o schema %s ficou sem tabelas" % SCHEMA))
    if not os.path.exists(MANIFESTO):
        itens.append(("x", "o pipeline precisa gravar, a cada execucao, entrega/evidencias/manifesto.json "
                            "(tabelas, slos, gerado_em); a conferencia apaga o anterior antes de rodar"))
    else:
        try:
            m = json.load(open(MANIFESTO, encoding="utf-8"))
            faltam = [k for k in ("tabelas", "slos", "gerado_em") if k not in m]
            if faltam:
                itens.append(("x", "manifesto.json sem as chaves: %s" % ", ".join(faltam)))
            else:
                itens.append(("ok", "evidencias/manifesto.json gravado (%d tabela(s), gerado em %s)"
                              % (len(m.get("tabelas", [])), m.get("gerado_em"))))
        except Exception as e:  # noqa: BLE001
            itens.append(("x", "manifesto.json invalido: %s" % str(e).splitlines()[0]))
    return itens


def _confere_contrato(arq):
    """Valida um contrato .yml e o compara com a tabela produzida. Lista de (simbolo, texto)."""
    out = []
    ruim = yaml_que_nao_abre(arq)
    if ruim:
        return [ruim]
    c = carregar_yaml(arq)
    if not isinstance(c, dict):
        return [("x", "%s: nao e um YAML valido" % arq)]
    faltam = [k for k in ("tabela", "grao", "colunas", "regras") if k not in c]
    if faltam:
        return [("x", "%s: faltam as chaves %s (use templates/contrato_de_dados.yml)" % (arq, ", ".join(faltam)))]
    tabela = c["tabela"]
    cols_contrato = [col.get("nome") for col in c["colunas"] if isinstance(col, dict)]
    cols_reais = colunas_de(SCHEMA, tabela)
    if not cols_reais:
        return [("x", "%s: a tabela %s.%s nao existe apos o pipeline" % (arq, SCHEMA, tabela))]
    faltam_cols = [c2 for c2 in cols_contrato if c2 not in cols_reais]
    if faltam_cols:
        out.append(("x", "%s: a tabela %s nao tem as colunas do contrato: %s"
                    % (arq, tabela, ", ".join(faltam_cols))))
    else:
        out.append(("ok", "%s: tabela %s com as %d colunas do contrato" % (arq, tabela, len(cols_contrato))))
    regras = c.get("regras") or {}
    # min_linhas
    if "min_linhas" in regras:
        n = valor("SELECT count(*) FROM %s.%s" % (SCHEMA, tabela))
        if n is not None and n >= int(regras["min_linhas"]):
            out.append(("ok", "%s: %d linhas (minimo %s)" % (arq, n, regras["min_linhas"])))
        else:
            out.append(("x", "%s: tem %s linhas, o contrato pede ao menos %s" % (arq, n, regras["min_linhas"])))
    # chave_unica
    chave = regras.get("chave_unica")
    if chave:
        cols = chave if isinstance(chave, str) else ", ".join(chave)
        dup = valor("SELECT count(*) FROM (SELECT %s FROM %s.%s GROUP BY %s HAVING count(*)>1) d"
                    % (cols, SCHEMA, tabela, cols))
        if dup == 0:
            out.append(("ok", "%s: chave unica %s sem duplicatas" % (arq, cols)))
        else:
            out.append(("x", "%s: a chave %s tem %d valor(es) repetido(s)" % (arq, cols, dup)))
    # nao_nulo
    for coluna in regras.get("nao_nulo", []) or []:
        if coluna not in cols_reais:
            continue
        nulos = valor("SELECT count(*) FROM %s.%s WHERE %s IS NULL" % (SCHEMA, tabela, coluna))
        if nulos == 0:
            out.append(("ok", "%s: coluna %s sem nulos" % (arq, coluna)))
        else:
            out.append(("x", "%s: a coluna %s tem %d nulo(s), e o contrato proibe" % (arq, coluna, nulos)))
    return out


def parte_5():
    itens = []
    contratos = globs("contratos", ".yml") + globs("contratos", ".yaml")
    if not contratos:
        itens.append(("x", "falta ao menos um contrato de dados em entrega/contratos/*.yml (use templates/contrato_de_dados.yml)"))
    else:
        ok, _ = rodar_pipeline()
        if not ok:
            itens.append(("x", "os contratos so sao conferidos depois do pipeline rodar (veja a parte 4)"))
        else:
            for arq in contratos:
                itens.extend(_confere_contrato(arq))
    # testes da equipe
    if not os.path.isdir(p("testes")) or not globs("testes", ".py"):
        itens.append(("x", "falta a pasta entrega/testes/ com os testes da equipe (test_*.py)"))
    else:
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", p("testes")],
                           capture_output=True, text=True, errors="replace", cwd="/app")
        if r.returncode == 0:
            linha = [l for l in r.stdout.strip().splitlines() if l.strip()]
            itens.append(("ok", "os testes da equipe passam (%s)" % (linha[-1] if linha else "pytest ok")))
        else:
            itens.append(("x", "os testes da equipe falharam. Fim da saida:\n      "
                          + (r.stdout + r.stderr).strip()[-1200:].replace("\n", "\n      ")))
    return itens


def parte_6():
    itens = []
    fluxo = carregar_yaml("orquestracao/fluxo.yml")
    ruim = yaml_que_nao_abre("orquestracao/fluxo.yml")
    if ruim:
        itens.append(ruim)
    elif fluxo is None or not isinstance(fluxo, dict) or not fluxo.get("passos"):
        itens.append(("x", "falta entrega/orquestracao/fluxo.yml com os passos ordenados (use templates/fluxo.yml)"))
    elif e_o_modelo("orquestracao/fluxo.yml", "fluxo.yml"):
        itens.append(nao_preenchido("orquestracao/fluxo.yml", "fluxo.yml"))
    else:
        itens.append(("ok", "orquestracao/fluxo.yml com %d passo(s)" % len(fluxo["passos"])))
    slo = carregar_yaml("monitoramento/slo.yml")
    ruim = yaml_que_nao_abre("monitoramento/slo.yml")
    if ruim:
        itens.append(ruim)
    elif slo is None or not isinstance(slo, dict) or not slo.get("slos"):
        itens.append(("x", "falta entrega/monitoramento/slo.yml com ao menos um SLO (nome e alvo)"))
    elif e_o_modelo("monitoramento/slo.yml", "slo.yml"):
        itens.append(nao_preenchido("monitoramento/slo.yml", "slo.yml"))
    else:
        bons = [s for s in slo["slos"] if isinstance(s, dict) and s.get("nome") and "alvo" in s]
        if bons:
            itens.append(("ok", "monitoramento/slo.yml com %d SLO(s)" % len(bons)))
        else:
            itens.append(("x", "cada SLO em slo.yml precisa de 'nome' e 'alvo'"))
    if existe("runbook.md") and e_o_modelo("runbook.md", "runbook.md"):
        itens.append(nao_preenchido("runbook.md", "runbook.md"))
    elif existe("runbook.md") and len(texto("runbook.md").strip()) >= 80:
        itens.append(("ok", "entrega/runbook.md presente"))
    else:
        itens.append(("x", "falta entrega/runbook.md (o que fazer quando a carga falha; use templates/runbook.md)"))
    return itens


def parte_7():
    itens = []
    cat = carregar_yaml("governanca/catalogo.yml")
    ruim = yaml_que_nao_abre("governanca/catalogo.yml")
    if ruim:
        itens.append(ruim)
    elif cat is None or not isinstance(cat, dict) or not cat.get("datasets"):
        itens.append(("x", "falta entrega/governanca/catalogo.yml com os datasets (dono e classificacao; use templates/catalogo.yml)"))
    elif e_o_modelo("governanca/catalogo.yml", "catalogo.yml"):
        itens.append(nao_preenchido("governanca/catalogo.yml", "catalogo.yml"))
    else:
        bons = [d for d in cat["datasets"] if isinstance(d, dict) and d.get("dono") and d.get("classificacao")]
        if bons:
            itens.append(("ok", "governanca/catalogo.yml com %d dataset(s) com dono e classificacao" % len(bons)))
        else:
            itens.append(("x", "cada dataset no catalogo precisa de 'dono' e 'classificacao'"))
    lin = carregar_yaml("governanca/linhagem.yml")
    ruim = yaml_que_nao_abre("governanca/linhagem.yml")
    if ruim:
        itens.append(ruim)
    elif lin is None or not isinstance(lin, dict) or not lin.get("linhagem"):
        itens.append(("x", "falta entrega/governanca/linhagem.yml (de onde cada tabela vem; use templates/linhagem.yml)"))
    elif e_o_modelo("governanca/linhagem.yml", "linhagem.yml"):
        itens.append(nao_preenchido("governanca/linhagem.yml", "linhagem.yml"))
    else:
        bons = [e for e in lin["linhagem"] if isinstance(e, dict) and e.get("origem") and e.get("destino")]
        if bons:
            itens.append(("ok", "governanca/linhagem.yml com %d ligacao(oes) origem -> destino" % len(bons)))
        else:
            itens.append(("x", "cada item da linhagem precisa de 'origem' e 'destino'"))
    return itens


def parte_8():
    itens = []
    if existe("custos.md") and e_o_modelo("custos.md", "custos.md"):
        itens.append(nao_preenchido("custos.md", "custos.md"))
    elif existe("custos.md") and len(texto("custos.md").strip()) >= 80:
        itens.append(("ok", "entrega/custos.md presente"))
    else:
        itens.append(("x", "falta entrega/custos.md com a estimativa de custos (use templates/custos.md)"))
    if existe("README.md") and e_o_modelo("README.md", "entrega/README.md"):
        itens.append(("x", "entrega/README.md ainda e o texto que veio no repositorio: escreva o passo a passo da demonstracao"))
    elif existe("README.md") and len(texto("README.md").strip()) >= 80:
        itens.append(("ok", "entrega/README.md com o passo a passo da demonstracao"))
    else:
        itens.append(("x", "falta entrega/README.md explicando como subir e demonstrar a plataforma"))
    return itens


PARTES_FN = {1: parte_1, 2: parte_2, 3: parte_3, 4: parte_4,
             5: parte_5, 6: parte_6, 7: parte_7, 8: parte_8}
SIMB = {"ok": "%s✅%s" % (V, F), "x": "%s❌%s" % (R, F), "!": "%s⚠️ %s" % (A, F)}


def conferir(parte=None):
    partes = [parte] if parte else list(range(1, 9))
    total_falhas = 0
    print()
    if parte:
        print("%sConferindo a parte %d do contrato%s" % (N, parte, F))
    else:
        print("%sConferindo a entrega (as oito partes do contrato)%s" % (N, F))
    if not os.path.isdir(ENTREGA) or not os.listdir(ENTREGA):
        print("\n  %s❌%s a pasta entrega/ esta vazia. A equipe entrega o trabalho ali." % (R, F))
        print("     Comece copiando os modelos de templates/ para entrega/ (veja o README).")
        print()
        return False
    for n in partes:
        titulo = dict((p2[0], p2[1]) for p2 in contrato.PARTES)[n]
        print("\n  %s%d. %s%s" % (N, n, titulo, F))
        try:
            itens = PARTES_FN[n]()
        except Exception as e:  # noqa: BLE001  -- a equipe le o motivo, nunca um traceback
            motivo = (str(e).strip() or type(e).__name__).splitlines()[0]
            itens = [("x", "nao deu para conferir esta parte; revise os arquivos que ela le (%s: %s)"
                      % (type(e).__name__, motivo))]
        for simbolo, txt in itens:
            if simbolo == "x":
                total_falhas += 1
            print("    %s %s" % (SIMB[simbolo], txt))
    print()
    if total_falhas == 0 and parte:
        print("%s✅ Parte %d conferida.%s Para conferir a entrega inteira: make conferir" % (V, parte, F))
        print()
        return True
    if total_falhas == 0:
        print("%s✅ Entrega completa e funcionando.%s A banca agora avalia a qualidade pela rubrica (docs/rubrica.md)." % (V, F))
        print()
        return True
    print("%s❌ %d item(ns) a resolver.%s A entrega ainda nao esta completa ou nao roda. O texto de cada ❌ diz o que falta."
          % (R, total_falhas, F))
    print()
    return False


def main(argv):
    parte = None
    if argv and argv[0]:
        try:
            parte = int(argv[0])
            assert 1 <= parte <= 8
        except (ValueError, AssertionError):
            print("uso: make conferir   (ou  make conferir e=N , de 1 a 8)")
            return 2
    return 0 if conferir(parte) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
