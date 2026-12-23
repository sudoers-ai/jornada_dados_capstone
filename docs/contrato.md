# 📜 O contrato

> ⬅️ [README principal](../README.md) · [rubrica da banca](./rubrica.md) · [checklist](./checklist.md)

A Liga Sudoers contrata a equipe (já **sênior**) para montar a **plataforma de
dados que vai alimentar os produtos de IA**. É um **contrato fechado**: não se
cobra por hora, cobra-se a **entrega**. Este documento diz o que entregar, como
a entrega é conferida e como ela é avaliada.

## O caso

A Liga é um e-commerce que entrega em SP, MG e RJ. Todo dia chegam quatro
arquivos da operação — `clientes`, `pedidos`, `itens` e `entregas` (pasta
[`fonte/`](../fonte/)) — e a diretoria quer transformar isso numa plataforma
**pronta para produção** que sustente os produtos de IA.

A equipe escolhe **um foco**:

- **consumo analítico** — a camada de consumo serve painéis e métricas; ou
- **suporte a RAG** — a camada de consumo prepara os dados para um assistente.

Os modelos ([`templates/`](../templates/)) servem aos dois.

## As oito partes

| # | Parte | O que a equipe entrega |
|---|---|---|
| 1 | Problema e escopo | `entrega/01_escopo.md`: o problema de negócio, o escopo e o **foco** |
| 2 | Requisitos | `entrega/02_requisitos.md`: funcionais e não funcionais (frescor, volume, custo, segurança, disponibilidade) |
| 3 | Arquitetura e trade-offs | `entrega/03_arquitetura.md` e **≥ 3 ADRs** em `entrega/adr/` |
| 4 | Pipeline e armazenamento | `entrega/pipeline/rodar.py`: sobe, cria a camada **gold** e grava `entrega/evidencias/manifesto.json` |
| 5 | Contratos e testes | `entrega/contratos/*.yml` que batem com as tabelas, e os testes da equipe em `entrega/testes/` |
| 6 | Orquestração e monitoramento | `entrega/orquestracao/fluxo.yml`, `entrega/monitoramento/slo.yml` e `entrega/runbook.md` |
| 7 | Governança e segurança | `entrega/governanca/catalogo.yml` e `linhagem.yml` (dono e classificação dos dados) |
| 8 | Documentação, custos e demonstração | `entrega/custos.md` e `entrega/README.md` com o passo a passo da demonstração |

## Os critérios de aceite (o que o `make conferir` exige)

A conferência automática aprova a entrega quando **tudo** abaixo vale. Ela
**não dá nota** e **não julga as escolhas** — só completo × incompleto, roda ×
não roda:

1. os arquivos de cada parte existem e estão preenchidos (o modelo copiado sem
   preencher não conta, nem o `entrega/README.md` como veio no repositório).
   No `fluxo.yml` e no `slo.yml` a equipe pode manter o modelo, desde que
   escreva o porquê em `descricao`; comentário não conta, e `descricao` vazia,
   apagada ou igual à do modelo também não;
2. há foco declarado e os cinco requisitos não funcionais aparecem;
3. há ao menos 3 ADRs;
4. o **pipeline roda sem erro** e cria ao menos uma tabela em `plataforma_gold`;
5. o pipeline grava, **a cada execução**, `evidencias/manifesto.json` com
   `tabelas`, `slos` e `gerado_em` (veja o exemplo abaixo);
6. cada contrato de dados **bate com a tabela** (colunas, chave única, não-nulos, mínimo de linhas);
7. os **testes da equipe passam**;
8. o fluxo de orquestração, o SLO, o runbook, o catálogo e a linhagem existem e têm a estrutura mínima.

## O manifesto

O `evidencias/manifesto.json` é a evidência da execução. `tabelas` é um objeto
(ou uma lista), com uma entrada por tabela da camada de consumo:

```json
{
  "tabelas": { "plataforma_gold.minha_tabela": 1234 },
  "slos": { "frescor_gold": "<= 24h" },
  "gerado_em": "2027-03-01T06:00:00"
}
```

A conferência apaga o manifesto antes de rodar o pipeline: vale o desta vez.

## As duas regras da Jornada

- **Nenhuma etapa passa só por subir o ambiente.** O `make conferir` sempre pede
  algo que a equipe fez: o pipeline da equipe, os contratos da equipe, os testes
  da equipe. Subir os containers não aprova nada.
- **Os dados saem iguais em qualquer máquina.** A fonte vem do momento
  da Liga ([`fonte/extensao_capstone.py`](../fonte/extensao_capstone.py)) e as
  versões das bibliotecas estão travadas na imagem da família. A conferência é
  a mesma para todos.

## A nota

A nota é da **banca**, pela [rubrica](./rubrica.md), na demonstração (aula 3),
**com uma mudança de cenário na hora**. O `make conferir` é o pré-requisito:
uma entrega que não passa na conferência não vai à banca.
