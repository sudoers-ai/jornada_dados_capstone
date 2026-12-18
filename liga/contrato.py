# -*- coding: utf-8 -*-
"""
O contrato da plataforma, em um lugar so.

PARTES sao as oito partes do contrato (o programa da disciplina). Cada uma
diz o que a equipe entrega e quais arquivos a conferencia procura em
entrega/. A conferencia (liga/conferir.py) nao julga QUALIDADE: isso e da
banca, pela rubrica em docs/rubrica.md.

SCHEMA_GOLD e o schema onde o pipeline da equipe publica a camada de consumo.
"""
SCHEMA_GOLD = "plataforma_gold"

# as cinco palavras que os requisitos nao funcionais precisam tratar
NFRS = ["frescor", "volume", "custo", "seguran", "disponibilidade"]

PARTES = [
    (1, "Problema e escopo",
     "entrega/01_escopo.md com o problema e o foco escolhido (analytics ou rag)"),
    (2, "Requisitos",
     "entrega/02_requisitos.md com os requisitos funcionais e os nao funcionais "
     "(frescor, volume, custo, seguranca, disponibilidade)"),
    (3, "Arquitetura e trade-offs",
     "entrega/03_arquitetura.md e ao menos 3 ADRs em entrega/adr/adr-*.md"),
    (4, "Pipeline e armazenamento",
     "entrega/pipeline/rodar.py: sobe, cria a camada gold e grava evidencias/manifesto.json"),
    (5, "Contratos e testes",
     "entrega/contratos/*.yml validos contra as tabelas, e os testes da equipe em entrega/testes/"),
    (6, "Orquestracao e monitoramento",
     "entrega/orquestracao/fluxo.yml, entrega/monitoramento/slo.yml e entrega/runbook.md"),
    (7, "Governanca e seguranca",
     "entrega/governanca/catalogo.yml e linhagem.yml (dono e classificacao dos dados)"),
    (8, "Documentacao, custos e demonstracao",
     "entrega/custos.md e entrega/README.md com o passo a passo da demonstracao"),
]
