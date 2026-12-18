# 📦 A entrega da equipe

Esta pasta é **onde a equipe entrega o trabalho**. No clone do repositório ela
vem quase vazia (só este README): o resto é o que a equipe constrói.

## A estrutura esperada

\`\`\`
entrega/
  01_escopo.md              parte 1 - problema, escopo e foco
  02_requisitos.md          parte 2 - requisitos funcionais e não funcionais
  03_arquitetura.md         parte 3 - o desenho da solução
  adr/                      parte 3 - decisões (adr-*.md, mínimo 3)
  pipeline/rodar.py         parte 4 - sobe a plataforma e cria a camada gold
  contratos/*.yml           parte 5 - contratos de dados
  testes/test_*.py          parte 5 - os testes da equipe (pytest)
  orquestracao/fluxo.yml    parte 6 - os passos, na ordem
  monitoramento/slo.yml     parte 6 - os SLOs
  runbook.md                parte 6 - o que fazer quando algo quebra
  governanca/catalogo.yml   parte 7 - datasets, donos e classificação
  governanca/linhagem.yml   parte 7 - de onde cada tabela vem
  custos.md                 parte 8 - estimativa de custos
  README.md                 parte 8 - como demonstrar a plataforma
  evidencias/manifesto.json  (gerado pelo pipeline)
\`\`\`

## Por onde começar

Copie os modelos de [\`../templates/\`](../templates/) e preencha. O passo a passo
está no [README principal](../README.md) e no [contrato](../docs/contrato.md).

Quando achar que terminou: \`make conferir\`.
