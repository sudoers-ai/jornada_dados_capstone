# 🏗️ Liga Sudoers — Capstone: Production-Ready AI Data Platform

<!-- JORNADA_NOME: pendente -->

> Parte da **Jornada de Dados**, Módulo 4 do MBA Data Engineering & AI Data
> Platforms. Este é o **capstone de Engenharia de Dados**: um projeto em
> **equipe**, com **contrato fechado** e **banca**.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só
> precisa de Docker e \`make\`.

A Liga Sudoers contrata a sua equipe — já **sênior** — para montar a
**plataforma de dados que vai alimentar os produtos de IA**. Não é uma trilha
guiada: é um **contrato**. O repositório traz o caso, os **modelos**, a
**conferência automática** e a **rubrica da banca**. A equipe decide a
arquitetura.

---

## 🎯 O que é diferente aqui

Nos outros repositórios da Jornada você segue uma trilha e resolve chamados.
No capstone **não há trilha nem chamados**: há um **contrato** com oito partes,
que a equipe entrega na pasta [\`entrega/\`](./entrega/).

- O \`make conferir\` diz se a entrega está **completa e roda** — e só isso. Ele
  **não dá nota**.
- A **nota** é da **banca**, na demonstração (aula 3), pela
  [rubrica](./docs/rubrica.md), **com uma mudança de cenário na hora**.

O contrato inteiro está em **[docs/contrato.md](./docs/contrato.md)**. O resumo:

| # | Parte | A equipe entrega |
|---|---|---|
| 1 | Problema e escopo | o problema de negócio e o **foco** (consumo analítico **ou** suporte a RAG) |
| 2 | Requisitos | funcionais e não funcionais (frescor, volume, custo, segurança, disponibilidade) |
| 3 | Arquitetura e trade-offs | o desenho e ao menos **3 ADRs** |
| 4 | Pipeline e armazenamento | o pipeline que sobe e cria a camada de consumo |
| 5 | Contratos e testes | contratos de dados e os testes da equipe |
| 6 | Orquestração e monitoramento | o fluxo, os SLOs e o runbook |
| 7 | Governança e segurança | catálogo, linhagem e classificação dos dados |
| 8 | Documentação, custos e demonstração | custos e o passo a passo da demonstração |

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **\`make\`**
* [ ] ~2 GB de RAM livres e ~3 GB de disco (as ferramentas prontas da Jornada)
* [ ] As ferramentas que a equipe escolher usar rodam **dentro do container**

> Você não precisa instalar Python nem PostgreSQL: tudo roda em containers.

### 🪟 Estou no Windows

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2, Docker
Desktop e \`make\`). Depois, **todos os comandos são digitados no terminal do
Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o \`make\`:

| Sistema | Como instalar |
|---|---|
| Ubuntu / Debian | \`sudo apt update && sudo apt install make\` |
| Fedora | \`sudo dnf install make\` |
| Mac | \`xcode-select --install\` |

---

## 📦 Instalar

Você vai precisar do **Docker** aberto. Só isso: não precisa instalar Python
nem PostgreSQL.

1. \`make instalar\` — baixa as ferramentas prontas da Jornada (só na primeira
   vez; depois ficam guardadas no seu computador).
2. \`make subir\` — liga tudo e deixa o ambiente pronto, com os dados da Liga já
   carregados.

Pronto. Comece lendo o [contrato](./docs/contrato.md).

---

## ▶️ Começando

### 1. Baixe o repositório

\`\`\`bash
cd ~
git clone https://github.com/sudoers-ai/jornada_dados_capstone.git
cd jornada_dados_capstone
\`\`\`

### 2. Confira o terreno

\`\`\`bash
make verificar
\`\`\`

### 3. Instale as ferramentas e suba o ambiente

\`\`\`bash
make instalar   # baixa as ferramentas prontas da Jornada (só na primeira vez)
make subir      # liga tudo, com os dados da Liga já carregados
\`\`\`

Sobe o **armazenamento** (PostgreSQL, já com os dados da Liga carregados) e o
**container da plataforma** (Python), onde a equipe roda o pipeline, os
contratos e os testes.

> Se um dia aparecer "há versão nova", é porque a Jornada melhorou as
> ferramentas. Enquanto você estiver no meio de um desafio, nada muda. Quando
> quiser atualizar, feche os desafios abertos e rode \`make atualizar\`.

### 4. Veja onde estão

\`\`\`bash
make status
\`\`\`

Mostra os serviços e, parte por parte, se os arquivos da entrega já existem.
Como você ainda não começou, tudo aparece em ⬜.

---

## 🧩 Como a equipe trabalha

1. **Leia o contrato:** [docs/contrato.md](./docs/contrato.md). Escolha o **foco**
   (analítico ou RAG).
2. **Copie os modelos** de [\`templates/\`](./templates/) para [\`entrega/\`](./entrega/)
   e preencha. Os modelos servem aos dois focos.
3. **Construa o pipeline** em \`entrega/pipeline/rodar.py\`. Ele lê a
   [\`fonte/\`](./fonte/), cria a camada de consumo no schema \`plataforma_gold\` e
   grava \`entrega/evidencias/manifesto.json\`.
4. **Escreva os contratos e os testes.** Os contratos descrevem as tabelas de
   consumo; os testes pegam os erros que importam.
5. **Confira:** \`make conferir\`.

\`\`\`
  A EQUIPE CONSTRÓI            O REPOSITÓRIO CONFERE              A BANCA AVALIA
┌──────────────────┐        ┌───────────────────────────┐     ┌──────────────────┐
│ entrega/ (8      │        │ make conferir             │     │ a rubrica, com   │
│ partes do        │ ─────► │ completo? roda? testes     │ ──► │ uma mudança de   │
│ contrato)        │        │ passam? contratos batem?   │     │ cenário na hora  │
└──────────────────┘        └───────────────────────────┘     └──────────────────┘
       completo × incompleto, roda × não roda   │   a NOTA sai aqui
\`\`\`

### \`make conferir\` — a entrega está completa e roda?

\`\`\`bash
make conferir        # confere as 8 partes
make conferir p=4    # confere só uma parte (de 1 a 8)
\`\`\`

Cada linha é um item: ✅ o que está pronto, ❌ o que falta (o texto diz o que
resolve). A conferência:

1. vê se os arquivos de cada parte existem e estão preenchidos;
2. **roda o pipeline da equipe** e confere a camada \`plataforma_gold\`;
3. compara cada **contrato** com a tabela produzida (colunas, chave única, nulos, mínimo de linhas);
4. roda os **testes da equipe** (\`pytest\`);
5. confere o manifesto, o fluxo, os SLOs, o runbook, o catálogo e a linhagem.

Ela **não julga qualidade**. Isso é da banca.

### \`make status\` e \`make progresso\`

\`make status\` mostra os serviços e o resumo das partes; \`make progresso\` mostra
o placar das oito partes pela presença dos arquivos. Nenhum dos dois roda o
pipeline — a prova de verdade é o \`make conferir\`.

---

## 🎓 A banca

A nota é da banca, pela **[rubrica](./docs/rubrica.md)** (10 itens, pesos de 1 a
2). O \`make conferir\` é pré-requisito: uma entrega que não passa na conferência
não vai à banca. Na demonstração, a banca **muda um cenário na hora** e observa
como a equipe raciocina.

---

## 📏 As duas regras da Jornada

- **Nenhuma etapa passa só por subir o ambiente.** O \`make conferir\` sempre pede
  o trabalho da equipe (o pipeline, os contratos, os testes).
- **Os dados saem iguais em qualquer máquina.** A [fonte](./fonte/) tem semente
  fixa e as versões das bibliotecas estão travadas no container.

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **PostgreSQL** | \`localhost:9841\`, banco \`plataforma\`, usuário \`sudoers\`, senha \`password\` | o armazenamento da plataforma (já com os dados da Liga) |
| **plataforma** | container Python (\`make plataforma\` abre um shell) | onde o pipeline, os contratos e os testes da equipe rodam |

---

## 📺 Recursos complementares

Do canal da Sudoers, por parte do contrato. São opcionais.

**Parte 1 e 2 — problema, escopo e requisitos**
- [Mapa Engenharia de Dados — olhando para o presente](https://www.youtube.com/watch?v=eMlWeO_bOyI&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — o que se espera de uma plataforma hoje
- [Data Lake vs DW vs Lakehouse](https://www.youtube.com/watch?v=fypYvwFgwNQ&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — onde os dados ficam, e o porquê

**Parte 3 — arquitetura e trade-offs**
- [Zonas e Camada Medalhão](https://www.youtube.com/watch?v=U2IR65IFoRo&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — bronze, silver e gold
- [Formatos de arquivo (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — uma decisão de arquitetura típica
- [Data Mesh](https://www.youtube.com/watch?v=NbyxUyfEU-w&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — domínio e propriedade dos dados

**Parte 4 — pipeline e armazenamento**
- [Ingestão e processamento](https://www.youtube.com/watch?v=Zf_tqpZoC0w&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — o começo do pipeline
- [DBT na prática](https://www.youtube.com/watch?v=EOar4HHU7wM&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — transformação como código

**Parte 5 — contratos e testes**
- [Qualidade em Dados](https://www.youtube.com/watch?v=FdxxQfWHMeQ&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — o que um contrato de dados protege
- [Entendendo o DBT](https://www.youtube.com/watch?v=8FlTcSvS_gU&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — testes de dados no fluxo

**Parte 6 — orquestração e monitoramento**
- [Introdução ao Airflow](https://www.youtube.com/watch?v=teOaGidr4a8&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — orquestrar um pipeline
- [Airflow na prática](https://www.youtube.com/watch?v=PjfHY-EWuZs&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — dependências entre passos
- [DataOps](https://www.youtube.com/watch?v=yTZyATYkNj8&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — integração contínua da carga
- [DBRE — Confiabilidade, monitoramento e observabilidade](https://www.youtube.com/watch?v=UJb3nFhQ34s&list=PLJduK3kNxbUY) — SLOs e os três pilares

**Parte 7 — governança e segurança**
- [Governança de Dados](https://www.youtube.com/watch?v=SaSXiymcBUE&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — catálogo, dono e acesso
- [Ferramentas e metodologia para governança](https://www.youtube.com/watch?v=p-1COTAHoS4&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)
- [DBRE — Data Observability: métricas, linhagem e ferramentas](https://www.youtube.com/watch?v=tRf2_bHggu8&list=PLJduK3kNxbUY)

**Parte 8 — custos e demonstração**
- [Uso da Cloud](https://www.youtube.com/watch?v=jYb3bO_-6sA&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT) — onde o custo nasce
- [DBRE — Banco na nuvem e FinOps](https://www.youtube.com/watch?v=Cda9bu9hlSM&list=PLJduK3kNxbUY) — latência e custo

O curso completo: [do Transacional ao Big Data](https://www.youtube.com/playlist?list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT).

---

## 📚 Material de apoio

* [📜 O contrato](./docs/contrato.md) — o que entregar e os critérios de aceite
* [🎓 A rubrica da banca](./docs/rubrica.md) — como a nota sai
* [✅ Checklist da equipe](./docs/checklist.md)
* [🧩 Os modelos](./templates/README.md) — para copiar para \`entrega/\`
* [🗃️ A fonte](./fonte/README.md) — os dados, iguais em qualquer máquina
* [🪟 Preparando o Windows](./docs/windows.md)
* [⌨️ Comandos](./docs/comandos.md) — todo \`make\` e o que ele faz

---

## 🤝 Contribuição

Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request*.

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece lendo o [contrato](./docs/contrato.md), depois copie os [modelos](./templates/README.md) para \`entrega/\`.
