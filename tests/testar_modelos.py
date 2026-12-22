# -*- coding: utf-8 -*-
"""
Prova de que copiar o modelo nao conta como entregar (ferramenta de quem MANTEM).

Roda no container da plataforma, com o ambiente no ar:

    docker compose exec -T plataforma python tests/testar_modelos.py

Monta entregas em uma pasta temporaria (a entrega da equipe nao e tocada):
  - os modelos copiados sem preencher, e o entrega/README.md do clone: reprovam;
  - os mesmos arquivos com texto da equipe: aprovam;
  - um manifesto velho com um pipeline que nao grava manifesto: reprova.
"""
import os
import re
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
from liga import conferir  # noqa: E402

# destino na entrega -> modelo (as mesmas copias de templates/README.md)
COPIAS = {
    "01_escopo.md": "01_escopo.md",
    "02_requisitos.md": "02_requisitos.md",
    "03_arquitetura.md": "03_arquitetura.md",
    "adr/adr-0001-um.md": "adr.md",
    "adr/adr-0002-dois.md": "adr.md",
    "adr/adr-0003-tres.md": "adr.md",
    "runbook.md": "runbook.md",
    "governanca/catalogo.yml": "catalogo.yml",
    "governanca/linhagem.yml": "linhagem.yml",
    "custos.md": "custos.md",
    "orquestracao/fluxo.yml": "fluxo.yml",
    "monitoramento/slo.yml": "slo.yml",
}
# o que a equipe troca em cada .yml do modelo para ele passar a ser dela
DA_EQUIPE = {"gold_exemplo": "receita_diaria", "nome: ingestao": "nome: carga", '"<= 24h"': '"<= 12h"'}
TEXTO_DA_EQUIPE = "\nTexto da equipe: a carga diaria alimenta o painel de receita e o de atrasos.\n"

falhas = []


def confere(nome, certo):
    print("  %s %s" % ("✅" if certo else "❌", nome))
    if not certo:
        falhas.append(nome)


def usar(pasta):
    conferir.ENTREGA = pasta
    conferir.MANIFESTO = os.path.join(pasta, "evidencias", "manifesto.json")
    conferir._cache_pipeline = None


def gravar(pasta, caminho, conteudo):
    destino = os.path.join(pasta, caminho)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as fh:
        fh.write(conteudo)


def ler(*partes):
    with open(os.path.join(RAIZ, *partes), encoding="utf-8") as fh:
        return fh.read()


def vermelhos():
    """Os itens reprovados das partes que nao dependem do banco."""
    itens = []
    for parte in (conferir.parte_1, conferir.parte_2, conferir.parte_3,
                  conferir.parte_6, conferir.parte_7, conferir.parte_8):
        itens += [t for s, t in parte() if s == "x"]
    return itens


def tenta(nome, caso):
    """confere() para um caso que, com defeito, levantaria uma excecao."""
    try:
        certo = caso()
    except Exception as e:  # noqa: BLE001
        nome, certo = "%s (%s)" % (nome, type(e).__name__), False
    confere(nome, certo)


def do_modelo(parte):
    return [t for s, t in parte() if s == "x" and ("ainda e o" in t or "igual ao modelo" in t)]


def casos_da_revisao(base):
    pasta = os.path.join(base, "entrega")
    outros = os.path.join(base, "templates")
    os.makedirs(outros)
    usar(pasta)
    escopo = ler("templates", "01_escopo.md")
    for linha in ["Foco: analytics", "- foco: rag", "**Foco:** analytics"]:
        gravar(pasta, "01_escopo.md", escopo.replace("foco: analytics\n", linha + "\n"))
        tenta("escopo so com '%s' reprova" % linha, lambda: bool(do_modelo(conferir.parte_1)))
    gravar(pasta, "01_escopo.md", escopo.replace("foco: analytics", "- **Foco:** rag") + TEXTO_DA_EQUIPE)
    tenta("foco em lista e negrito vale", lambda: not [t for s, t in conferir.parte_1() if s == "x"])

    # as versoes publicadas antes traziam a crase com barra
    for destino, modelo in COPIAS.items():
        if destino.endswith(".md"):
            gravar(pasta, destino, ler("templates", modelo).replace("`", "\\`"))
    gravar(pasta, "README.md", ler("entrega", "README.md").replace("`", "\\`"))
    for nome, parte, n in [("escopo", conferir.parte_1, 1), ("requisitos", conferir.parte_2, 1),
                           ("arquitetura e ADRs", conferir.parte_3, 2), ("runbook", conferir.parte_6, 1),
                           ("custos e README", conferir.parte_8, 2)]:
        tenta("modelo antigo sem preencher reprova: %s" % nome, lambda: len(do_modelo(parte)) == n)

    linhas = ler("entrega", "README.md").splitlines()
    gravar(pasta, "README.md", "\n".join(linhas[:-1]))
    tenta("README so com uma linha a menos reprova",
          lambda: any("entrega/README.md" in t for t in do_modelo(conferir.parte_8)))

    # a equipe preencheu dentro de templates/ e copiou; depois, moveu os modelos
    cheio = escopo + TEXTO_DA_EQUIPE
    gravar(outros, "01_escopo.md", cheio)
    gravar(pasta, "01_escopo.md", cheio)
    # hoje a conferencia nao le os modelos do disco; se voltar a ler por MODELOS, o caso pega
    conferir.MODELOS = outros
    tenta("preenchido dentro de templates/ e copiado aprova", lambda: not do_modelo(conferir.parte_1))
    os.remove(os.path.join(outros, "01_escopo.md"))
    tenta("modelo movido de templates/ nao quebra", lambda: not do_modelo(conferir.parte_1))
    conferir.MODELOS = os.path.join(RAIZ, "templates")

    adrs = ["adr/adr-000%d.md" % i for i in (1, 2, 3)]
    for codec in ["cp1252", "utf-16", "utf-8-sig"]:
        for a in adrs:
            os.makedirs(os.path.join(pasta, "adr"), exist_ok=True)
            with open(os.path.join(pasta, a), "w", encoding=codec) as fh:
                fh.write(ler("templates", "adr.md"))
        for sobra in ["adr/adr-0001-um.md", "adr/adr-0002-dois.md", "adr/adr-0003-tres.md"]:
            if os.path.exists(os.path.join(pasta, sobra)):
                os.remove(os.path.join(pasta, sobra))
        tenta("ADR sem preencher em %s reprova" % codec,
              lambda: any("tem 0, mais 3" in t for t in do_modelo(conferir.parte_3)))
    for a in adrs:
        with open(os.path.join(pasta, a), "w", encoding="cp1252") as fh:
            fh.write(ler("templates", "adr.md") + "\nDecisão da equipe: carga incremental.\n")
    tenta("ADR preenchido fora de UTF-8 conta",
          lambda: any("3 ADRs" in t for s, t in conferir.parte_3() if s == "ok"))

    def nao_quebra():
        def falha(*_):
            raise RuntimeError('column "nada" does not exist')
        antes = conferir.valor, conferir.colunas_de
        conferir.valor, conferir.colunas_de = falha, lambda *_: ["chave", "valor"]
        conferir._cache_pipeline = (True, "")
        gravar(pasta, "contratos/x.yml", ler("templates", "contrato_de_dados.yml"))
        try:
            return conferir.conferir(5) is False
        finally:
            conferir.valor, conferir.colunas_de = antes
            conferir._cache_pipeline = None

    tenta("erro ao conferir vira mensagem, sem traceback", nao_quebra)

    def em_dia():
        atuais = [("templates", m) for m in set(COPIAS.values())] + [("entrega", "README.md")]
        return all(ler(d, m) in conferir.ORIGINAIS["entrega/README.md" if d == "entrega" else m]
                   for d, m in atuais)

    tenta("os modelos de hoje estao em liga/modelos_originais.json", em_dia)


def casos_do_porque(base):
    """fluxo.yml e slo.yml: a equipe pode manter o modelo se disser o porque em descricao."""
    pasta = os.path.join(base, "entrega")
    usar(pasta)
    porque = "mantivemos: a fonte chega uma vez por dia"
    for destino, modelo in [("orquestracao/fluxo.yml", "fluxo.yml"), ("monitoramento/slo.yml", "slo.yml")]:
        original = ler("templates", modelo)
        aviso = ("entrega/%s: Está igual ao modelo. Se a equipe decidiu manter, escreva o porquê "
                 "em descricao; comentário não conta." % destino)

        def itens(conteudo):
            gravar(pasta, destino, conteudo)
            return [(s, t) for s, t in conferir.parte_6() if modelo in t]

        def descricoes(novo):
            return re.sub(r"(?m)^( +descricao:) (.*)$", lambda m: m.group(1) + novo(m.group(2)), original)

        for nome, conteudo in [
                ("o modelo como veio", original),
                ("so um comentario a mais", "# %s\n%s" % (porque, original)),
                ("comentario na linha da descricao", descricoes(lambda d: " %s  # %s" % (d, porque))),
                ("descricao vazia", descricoes(lambda d: ' ""')),
                ("descricao sem valor", descricoes(lambda d: "")),
                ("descricao apagada", re.sub(r"(?m)^ +descricao:.*\n", "", original)),
                ("descricao do modelo com espacos a mais", descricoes(lambda d: ' "  %s  "' % d)),
                ("descricao vazia no alto do arquivo", 'descricao: ""\n' + original)]:
            tenta("%s reprova: %s" % (modelo, nome), lambda: itens(conteudo) == [("x", aviso)])
        for nome, conteudo in [
                ("porque numa descricao", re.sub(r"(descricao:) .*", r'\1 "%s"' % porque, original, count=1)),
                ("porque em todas", descricoes(lambda d: ' "%s"' % porque)),
                ("porque no alto do arquivo", 'descricao: "%s"\n%s' % (porque, original))]:
            tenta("%s aprova: %s" % (modelo, nome),
                  lambda: [s for s, t in itens(conteudo)] == ["ok"])


def casos_do_yaml(base):
    """YAML que nao abre nao e arquivo que falta: a mensagem diz o arquivo e a linha."""
    pasta = os.path.join(base, "entrega")
    usar(pasta)

    def aviso(caminho, linha):
        onde = ", perto da linha %d" % linha if linha else ""
        return ("x", "Não consegui ler entrega/%s%s. Se o texto tem dois-pontos (:), "
                     "ponha o texto entre aspas." % (caminho, onde))

    def contrato_x():
        conferir._cache_pipeline = (True, "")
        try:
            return conferir.parte_5()
        finally:
            conferir._cache_pipeline = None

    arquivos = [("orquestracao/fluxo.yml", conferir.parte_6), ("monitoramento/slo.yml", conferir.parte_6),
                ("governanca/catalogo.yml", conferir.parte_7), ("governanca/linhagem.yml", conferir.parte_7),
                ("contratos/x.yml", contrato_x), ("contratos/y.yaml", contrato_x)]
    for caminho, parte in arquivos:
        def do_arquivo():
            nome = os.path.basename(caminho)
            return [(s, t) for s, t in parte() if nome in t]

        gravar(pasta, caminho, "# da equipe\nnome: carga\ndescricao: diaria: antes das 8h\n")
        tenta("%s com dois-pontos sem aspas: diz a linha" % caminho,
              lambda: do_arquivo() == [aviso(caminho, 3)])
        gravar(pasta, caminho, "descricao: diaria\x07\n")  # erro do parser sem linha
        tenta("%s com erro sem linha: nao inventa a linha" % caminho,
              lambda: do_arquivo() == [aviso(caminho, None)])
        os.remove(os.path.join(pasta, caminho))

    saida = " ".join(t for parte in (contrato_x, conferir.parte_6, conferir.parte_7) for _, t in parte())
    for alvo in ["entrega/contratos/*.yml", "entrega/orquestracao/fluxo.yml", "entrega/monitoramento/slo.yml",
                 "entrega/governanca/catalogo.yml", "entrega/governanca/linhagem.yml"]:
        confere("arquivo que falta segue como falta: %s" % alvo,
                re.search(r"falta [^;]*%s" % re.escape(alvo), saida) is not None)
    confere("arquivo que falta nao vira erro de leitura", "consegui ler" not in saida)


def main():
    tmp = tempfile.mkdtemp()
    try:
        usar(tmp)
        for destino, modelo in COPIAS.items():
            gravar(tmp, destino, ler("templates", modelo))
        gravar(tmp, "README.md", ler("entrega", "README.md"))
        saida = "\n".join(vermelhos())
        for alvo in ["01_escopo.md", "02_requisitos.md", "03_arquitetura.md", "entrega/adr/",
                     "runbook.md", "catalogo.yml", "linhagem.yml", "custos.md", "entrega/README.md",
                     "fluxo.yml", "slo.yml"]:
            confere("modelo sem preencher reprova: %s" % alvo, alvo in saida)

        for destino, modelo in COPIAS.items():
            if destino.endswith(".md"):
                so_titulos = [l for l in ler("templates", modelo).splitlines() if l.startswith("#")]
                gravar(tmp, destino, "\n".join(so_titulos) + "\n<!-- %s -->\n" % ("x" * 100))
        saida = "\n".join(vermelhos())
        for alvo in ["01_escopo.md", "02_requisitos.md", "03_arquitetura.md", "entrega/adr/",
                     "runbook.md", "custos.md"]:
            confere("so os titulos do modelo reprovam: %s" % alvo, alvo in saida)

        for destino, modelo in COPIAS.items():
            conteudo = ler("templates", modelo)
            if destino.endswith(".yml"):
                for de, para in DA_EQUIPE.items():
                    conteudo = conteudo.replace(de, para)
            else:
                conteudo += TEXTO_DA_EQUIPE
            gravar(tmp, destino, conteudo)
        gravar(tmp, "README.md", ler("entrega", "README.md") + TEXTO_DA_EQUIPE)
        sobra = vermelhos()
        confere("texto da equipe aprova%s" % (": " + "; ".join(sobra) if sobra else ""), not sobra)

        for destino, modelo in COPIAS.items():
            if destino.endswith(".md"):
                gravar(tmp, destino, ler("templates", modelo) + "\n> " + TEXTO_DA_EQUIPE.strip() + "\n")
        sobra = vermelhos()
        confere("texto so em citacao aprova%s" % (": " + "; ".join(sobra) if sobra else ""), not sobra)

        gravar(tmp, "01_escopo.md", ler("templates", "01_escopo.md").replace("foco: analytics\n", "")
               + TEXTO_DA_EQUIPE)
        confere("foco citado so em comentario nao conta",
                any("declare o foco" in t for s, t in conferir.parte_1() if s == "x"))

        gravar(tmp, "evidencias/manifesto.json", '{"tabelas": {}, "slos": {}, "gerado_em": "ontem"}')
        gravar(tmp, "pipeline/rodar.py", "pass\n")
        usar(tmp)
        confere("manifesto de uma execucao antiga nao vale",
                any("manifesto.json" in t for s, t in conferir.parte_4() if s == "x"))
        casos_da_revisao(os.path.join(tmp, "revisao"))
        casos_do_porque(os.path.join(tmp, "porque"))
        casos_do_yaml(os.path.join(tmp, "yaml"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if falhas:
        print("❌ %d caso(s) nao bateram." % len(falhas))
        return 1
    print("✅ O modelo copiado nao passa; o texto da equipe passa.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
