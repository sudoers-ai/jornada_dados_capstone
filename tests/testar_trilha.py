# -*- coding: utf-8 -*-
"""
Prova do make conferir (ferramenta de quem MANTEM o repositorio).

Confere que o  make conferir  fica:
  - VERMELHO com o repositorio vazio (entrega/ sem nada);
  - VERDE com a entrega de referencia (a prova minima);
  - VERMELHO com cada entrega incompleta (<nome>.errada*).

As entregas de teste ficam em repositorio PRIVADO. Aponte a pasta:

    make testar-trilha s=/caminho/das/solucoes

Precisa do ambiente no ar (make subir). Cada caso roda o make conferir, que
executa o pipeline da entrega dentro do container.
"""
import glob
import os
import shutil
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTREGA = os.path.join(RAIZ, "entrega")
V, R, F = "\033[92m", "\033[91m", "\033[0m"


def preparar(origem):
    """Deixa entrega/ com o conteudo de 'origem' (ou vazia, se None)."""
    if os.path.isdir(ENTREGA):
        shutil.rmtree(ENTREGA)
    os.makedirs(ENTREGA)
    if origem:
        for n in os.listdir(origem):
            s = os.path.join(origem, n)
            d = os.path.join(ENTREGA, n)
            shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy2(s, d)


def guardar_readme():
    """O entrega/README.md e versionado: devolve o conteudo para repor no fim."""
    try:
        with open(os.path.join(ENTREGA, "README.md"), "rb") as fh:
            return fh.read()
    except FileNotFoundError:
        return None


def repor_readme(conteudo):
    if conteudo is not None:
        with open(os.path.join(ENTREGA, "README.md"), "wb") as fh:
            fh.write(conteudo)


def conferir():
    """Roda make conferir. Devolve True se passou (exit 0)."""
    r = subprocess.run(["make", "conferir"], cwd=RAIZ,
                        capture_output=True, text=True)
    return r.returncode == 0, (r.stdout + r.stderr)


def main():
    solucoes = None
    if "--solucoes" in sys.argv:
        solucoes = sys.argv[sys.argv.index("--solucoes") + 1]
    if not solucoes or not os.path.isdir(solucoes):
        print("uso: make testar-trilha s=/caminho/das/solucoes")
        print("     (a pasta tem 'referencia/' e as entregas '<nome>.errada*')")
        return 2

    referencia = os.path.join(solucoes, "referencia")
    casos = [("repositorio vazio", None, False),
             ("entrega de referencia", referencia, True)]
    for d in sorted(glob.glob(os.path.join(solucoes, "*.errada*"))):
        casos.append((os.path.basename(d), d, False))

    print("Provando o make conferir em %d casos\n" % len(casos))
    falhas = 0
    readme = guardar_readme()
    try:
        for nome, origem, esperado_ok in casos:
            preparar(origem)
            ok, saida = conferir()
            bateu = (ok == esperado_ok)
            alvo = "VERDE" if esperado_ok else "VERMELHO"
            if bateu:
                print("  %s✅%s %-28s conferir %s, como esperado" % (V, F, nome, alvo))
            else:
                falhas += 1
                print("  %s❌%s %-28s esperava %s e veio o contrario" % (R, F, nome, alvo))
                print("      " + saida.strip()[-800:].replace("\n", "\n      "))
    finally:
        preparar(None)  # deixa entrega/ limpa...
        repor_readme(readme)  # ...so com o esqueleto versionado

    print()
    if falhas:
        print("%s❌ %d caso(s) nao bateram.%s" % (R, falhas, F))
        return 1
    print("%s✅ O make conferir separa certo: vazio e incompletas vermelhas, referencia verde.%s" % (V, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
