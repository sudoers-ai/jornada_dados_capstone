# ✅ Checklist da equipe

> ⬅️ [README principal](../README.md) · [o contrato](./contrato.md)

Marque cada item só depois de ver a evidência. \`make status\` mostra as partes
pela presença dos arquivos; \`make conferir\` é a prova de verdade (roda o
pipeline e os testes).

### 0) Ambiente
* [ ] **Windows:** segui o guia [Preparando o Windows](./windows.md) e estou no terminal do Ubuntu (WSL)
* [ ] \`make verificar\` terminou com **Tudo certo**
* [ ] \`make subir\` terminou com **Tudo no ar**
* [ ] \`make status\` mostra **2 de 2 prontos**

### 1) Problema e escopo
* [ ] \`entrega/01_escopo.md\` com o problema e o escopo
* [ ] o **foco** está declarado (\`foco: analytics\` ou \`foco: rag\`)

### 2) Requisitos
* [ ] \`entrega/02_requisitos.md\` com os funcionais
* [ ] os cinco não funcionais com número: frescor, volume, custo, segurança, disponibilidade

### 3) Arquitetura e trade-offs
* [ ] \`entrega/03_arquitetura.md\` com o desenho e a ligação com os requisitos
* [ ] ao menos **3 ADRs** em \`entrega/adr/\`

### 4) Pipeline e armazenamento
* [ ] \`entrega/pipeline/rodar.py\` roda sem erro e cria a camada \`plataforma_gold\`
* [ ] \`entrega/evidencias/manifesto.json\` é gravado pelo pipeline

### 5) Contratos e testes
* [ ] ao menos um contrato em \`entrega/contratos/*.yml\`, batendo com a tabela
* [ ] os testes da equipe em \`entrega/testes/\` passam

### 6) Orquestração e monitoramento
* [ ] \`entrega/orquestracao/fluxo.yml\` com os passos ordenados
* [ ] \`entrega/monitoramento/slo.yml\` com ao menos um SLO
* [ ] \`entrega/runbook.md\`

### 7) Governança e segurança
* [ ] \`entrega/governanca/catalogo.yml\` (dono e classificação)
* [ ] \`entrega/governanca/linhagem.yml\`

### 8) Documentação, custos e demonstração
* [ ] \`entrega/custos.md\`
* [ ] \`entrega/README.md\` com o passo a passo da demonstração

### Prova final
* [ ] \`make conferir\` termina com **Entrega completa e funcionando**
* [ ] a equipe ensaiou a demonstração e a reação a uma mudança de cenário

### Depois do contrato: os chamados do dia a dia
Opcional, mas é assim que o dia a dia de uma plataforma aparece. São nove
(🟢 Júnior `j1`–`j3`, 🟡 Pleno `p1`–`p3`, 🔴 Sênior `s1`–`s3`).
* [ ] `make cenarios` lista os nove chamados
* [ ] `make cenario c=j1` abre um chamado, `make conferir c=j1` confere, `make dica c=j1` ajuda
* [ ] Como são feitos: [cenarios/README.md](../cenarios/README.md)
