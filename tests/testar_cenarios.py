# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que a equipe faria.

Ferramenta de quem MANTEM o repositorio. Roda DENTRO do container:

    make testar-cenarios            abre, reprova, pede as dicas, roda o script como veio
                                    (continua reprovado) e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem roda PASTA/<c>.py como chamados/<c>.py (passa),
                                    e cada PASTA/<c>.errada*.py (deve ser recusada)

As solucoes NAO ficam neste repositorio, que e publico. O estado da equipe
(.cenarios.json e a pasta chamados/) e guardado antes e devolvido no fim.
Falha se um chamado nao abre, se a conferencia passa sem ter sido resolvido,
se a solucao nao passa, se uma solucao errada e aceita, se algo fora do schema
chamados muda, ou se o desfazer deixa sobra.
"""
import contextlib
import glob
import io
import os
import re
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                          # noqa: E402
from liga.banco import R, V, F, C, conexao         # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def saida_de(*args):
    """Roda um comando dos chamados; devolve (codigo, a saida inteira sem cores)."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    return codigo, ANSI.sub("", buf.getvalue())


def rodar(*args):
    """Como o saida_de, mas devolve so a ultima linha."""
    codigo, saida = saida_de(*args)
    linhas = [l.strip() for l in saida.splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def tabelas(dentro):
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("SELECT table_schema || '.' || table_name FROM information_schema.tables "
                    "WHERE table_schema NOT IN ('pg_catalog', 'information_schema') "
                    "AND (table_schema = 'chamados') = %s ORDER BY 1", (dentro,))
        return [x[0] for x in cur.fetchall()]
    finally:
        con.close()


def aplicar(caminho, c):
    """A solucao vira o arquivo da equipe e roda, como o make rodar."""
    destino = os.path.join(cenarios.TRABALHO, c + ".py")
    os.makedirs(cenarios.TRABALHO, exist_ok=True)
    shutil.copyfile(caminho, destino)
    p = subprocess.run([sys.executable, destino], cwd=RAIZ, capture_output=True, text=True)
    return p.returncode, (p.stderr.strip().splitlines() or [""])[-1]


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    if solucoes and not os.path.isabs(solucoes):
        solucoes = os.path.join(RAIZ, solucoes)
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  ❌ %s: %s" % (c, texto))

    try:
        rodar("abrir", "0")
        fora_antes = tabelas(False)
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py", "modelo.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            cod, _ = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "nao abriu: " + ultima)
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  ✅ %s reprova o problema" % c)
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            # o script como veio, rodado: continua reprovado, e a mensagem diz como recuperar
            aplicar(os.path.join(cenarios.PASTA, c, "modelo.py"), c)
            cod, saida = saida_de("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou com o script como veio")
            elif c in ("p3", "s2") and "make cenario c=%s" % c not in saida:
                falhou(c, "rodado o script como veio, a mensagem nao diz para reabrir com make cenario c=%s" % c)
            else:
                print("  ✅ %s reprova o script como veio" % c)
            rodar("abrir", c)
            if solucoes:
                sol = os.path.join(solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                else:
                    cod, erro = aplicar(sol, c)
                    if cod != 0:
                        falhou(c, "a solucao deu erro: " + erro)
                    else:
                        cod, ultima = rodar("conferir", c)
                        if cod != 0:
                            falhou(c, "a solucao nao passou: " + ultima)
                        else:
                            print("  ✅ %s aprova a solucao" % c)
                for errada in sorted(glob.glob(os.path.join(solucoes, c + ".errada*.py"))):
                    nome = os.path.basename(errada)
                    rodar("abrir", c)
                    cod, erro = aplicar(errada, c)
                    if cod != 0:
                        print("  ✅ %s recusa %s (nem rodou)" % (c, nome))
                        continue
                    cod, ultima = rodar("conferir", c)
                    if cod == 0:
                        falhou(c, "a solucao errada %s foi ACEITA" % nome)
                    else:
                        print("  ✅ %s recusa %s" % (c, nome))
        rodar("abrir", "0")
        sobra = tabelas(True)
        if sobra:
            falhou("c=0", "o desfazer deixou: " + ", ".join(sobra))
        if tabelas(False) != fora_antes:
            falhou("-", "algo fora do schema chamados mudou")
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("❌ %d problema(s) nos chamados." % len(erros))
        return 1
    print("✅ %d chamado(s) testados%s." % (len(tem), " com as solucoes" if solucoes else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
