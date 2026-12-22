# -*- coding: utf-8 -*-
"""
Confere se a documentacao e o Makefile dizem a MESMA coisa.

Ferramenta de quem MANTEM o repositorio. Roda sem Docker:

    python3 tests/conferir_docs.py   (ou  make testar-docs)

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md existe;
  2. todo \`make <alvo>\` citado existe no Makefile;
  3. todo \`p=<n>\` citado esta entre 1 e 8 (as partes do contrato);
  4. o contrato (liga/contrato.py) tem 8 partes e cada uma e citada no docs/contrato.md;
  5. o codigo da dica 3 de cada chamado so usa nomes que o modelo do chamado
     ou o proprio trecho definem (senao quem copia a dica leva NameError).
"""
import ast
import builtins
import os
import re
import sys
import unicodedata
from urllib.parse import unquote


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c)).lower()

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "entrega", "__pycache__", ".pytest_cache"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def mds():
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(".md"):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


# 1. links e imagens -------------------------------------------------------
n_links = 0
for arq in mds():
    texto = ler(arq)
    sem_codigo = re.sub(r"\x60\x60\x60.*?\x60\x60\x60", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. comandos make e partes -------------------------------------------
_texto_make = ler("Makefile")
if os.path.isfile(os.path.join(RAIZ, "liga.mk")):
    _texto_make += "\n" + ler("liga.mk")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _texto_make, re.M))
n_make = 0
for arq in mds():
    texto = ler(arq)
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n\x60|]*)", texto):
        if alvo in ("command", "git", "install", "conferir?"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: \x60make %s\x60 nao existe no Makefile" % (arq, alvo))
        for pv in re.findall(r"\bp=(\w+)", resto):
            if not (pv.isdigit() and 1 <= int(pv) <= 8):
                erros.append("%s: \x60make %s p=%s\x60: as partes vao de 1 a 8" % (arq, alvo, pv))

# 4. o contrato tem 8 partes ----------------------------------------------
sys.path.insert(0, RAIZ)
from liga import contrato  # noqa: E402
n_partes = len(contrato.PARTES)
if n_partes != 8:
    erros.append("liga/contrato.py: PARTES tem %d partes (esperado 8)" % n_partes)
contrato_md = sem_acento(ler(os.path.join("docs", "contrato.md")))
for n, titulo, _ in contrato.PARTES:
    palavra = sem_acento(titulo.split()[0].rstrip(","))
    if palavra not in contrato_md:
        erros.append("docs/contrato.md nao menciona a parte %d (%s)" % (n, titulo))

# 5. o codigo das dicas roda dentro do modelo -----------------------------
def nomes_definidos(arvore):
    for no in ast.walk(arvore):
        if isinstance(no, (ast.Import, ast.ImportFrom)):
            for a in no.names:
                yield (a.asname or a.name).split(".")[0]
        elif isinstance(no, (ast.FunctionDef, ast.ClassDef)):
            yield no.name
        elif isinstance(no, ast.arg):
            yield no.arg
        elif isinstance(no, ast.Name) and isinstance(no.ctx, ast.Store):
            yield no.id


for c in sorted(os.listdir(os.path.join(RAIZ, "cenarios"))):
    pasta = os.path.join("cenarios", c)
    if not os.path.isfile(os.path.join(RAIZ, pasta, "modelo.py")):
        continue
    for trecho in re.findall(r"\x60\x60\x60python\n(.*?)\x60\x60\x60", ler(os.path.join(pasta, "dica3.md")), flags=re.S):
        arvore = ast.parse(trecho)
        tem = set(nomes_definidos(arvore)) | set(dir(builtins))
        tem |= set(nomes_definidos(ast.parse(ler(os.path.join(pasta, "modelo.py")))))
        usados = {n.id for n in ast.walk(arvore) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
        for nome in sorted(usados - tem):
            erros.append("%s/dica3.md: usa '%s' e nem o modelo nem a dica o definem" % (pasta, nome))

print("links: %d   comandos make: %d   partes: %d" % (n_links, n_make, n_partes))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentacao e Makefile consistentes.%s" % (V, F))
