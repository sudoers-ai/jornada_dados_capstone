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
}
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


def main():
    tmp = tempfile.mkdtemp()
    try:
        usar(tmp)
        for destino, modelo in COPIAS.items():
            gravar(tmp, destino, ler("templates", modelo))
        gravar(tmp, "README.md", ler("entrega", "README.md"))
        saida = "\n".join(vermelhos())
        for alvo in ["01_escopo.md", "02_requisitos.md", "03_arquitetura.md", "entrega/adr/",
                     "runbook.md", "catalogo.yml", "linhagem.yml", "custos.md", "entrega/README.md"]:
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
                conteudo = conteudo.replace("gold_exemplo", "receita_diaria")
            else:
                conteudo += TEXTO_DA_EQUIPE
            gravar(tmp, destino, conteudo)
        gravar(tmp, "README.md", ler("entrega", "README.md") + TEXTO_DA_EQUIPE)
        # o fluxo e o SLO do modelo valem como estao
        gravar(tmp, "orquestracao/fluxo.yml", ler("templates", "fluxo.yml"))
        gravar(tmp, "monitoramento/slo.yml", ler("templates", "slo.yml"))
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
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if falhas:
        print("❌ %d caso(s) nao bateram." % len(falhas))
        return 1
    print("✅ O modelo copiado nao passa; o texto da equipe passa.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
