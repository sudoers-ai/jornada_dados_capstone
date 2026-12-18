# 🧩 Modelos da entrega

> ⬅️ [README principal](../README.md) · [contrato](../docs/contrato.md) · [rubrica](../docs/rubrica.md)

Estes são os **modelos** que a equipe copia para a pasta \`entrega/\` e preenche.
Cada um corresponde a uma parte do contrato. Copie o que for usar:

\`\`\`bash
mkdir -p entrega/adr entrega/contratos entrega/pipeline entrega/testes \
         entrega/orquestracao entrega/monitoramento entrega/governanca entrega/evidencias
cp templates/01_escopo.md            entrega/01_escopo.md
cp templates/02_requisitos.md        entrega/02_requisitos.md
cp templates/03_arquitetura.md       entrega/03_arquitetura.md
cp templates/adr.md                  entrega/adr/adr-0001-armazenamento.md
cp templates/contrato_de_dados.yml   entrega/contratos/gold_exemplo.yml
cp templates/fluxo.yml               entrega/orquestracao/fluxo.yml
cp templates/slo.yml                 entrega/monitoramento/slo.yml
cp templates/runbook.md              entrega/runbook.md
cp templates/catalogo.yml            entrega/governanca/catalogo.yml
cp templates/linhagem.yml            entrega/governanca/linhagem.yml
cp templates/custos.md               entrega/custos.md
\`\`\`

Os mesmos modelos servem aos **dois focos** (consumo analítico e suporte a RAG):
só muda o que você escreve dentro deles. A conferência (\`make conferir\`) olha a
**estrutura**; a **qualidade** é da banca.
