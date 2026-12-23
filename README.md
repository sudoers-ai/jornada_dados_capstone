# 🏗️ Liga Sudoers — Capstone: Production-Ready AI Data Platform

<!-- JORNADA_NOME: pendente -->

> Parte da **Jornada de Dados**, Módulo 4 do MBA Data Engineering & AI Data
> Platforms. Este é o **capstone de Engenharia de Dados**: um projeto em
> **equipe**, com **contrato fechado** e **banca**.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só
> precisa de Docker e `make`.

A Liga Sudoers contrata a sua equipe — já **sênior** — para montar a
**plataforma de dados que vai alimentar os produtos de IA**. Não é uma trilha
guiada: é um **contrato**. O repositório traz o caso, os **modelos**, a
**conferência automática** e a **rubrica da banca**. A equipe decide a
arquitetura.

---

## 🎯 O que é diferente aqui

Nos outros repositórios da Jornada você segue uma trilha e resolve chamados.
No capstone **não há trilha nem chamados**: há um **contrato** com oito partes,
que a equipe entrega na pasta [`entrega/`](./entrega/).

- O `make conferir` diz se a entrega está **completa e roda** — e só isso. Ele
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
* [ ] **`make`**
* [ ] ~2 GB de RAM livres e ~3 GB de disco (as ferramentas prontas da Jornada)
* [ ] As ferramentas que a equipe escolher usar rodam **dentro do container**

> Você não precisa instalar Python nem PostgreSQL: tudo roda em containers.

### 🪟 Estou no Windows

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2, Docker
Desktop e `make`). Depois, **todos os comandos são digitados no terminal do
Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`:

| Sistema | Como instalar |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## 📦 Instalar

Você vai precisar do **Docker** aberto. Só isso: não precisa instalar Python
nem PostgreSQL.

1. `make instalar` — baixa as ferramentas prontas da Jornada (só na primeira
   vez; depois ficam guardadas no seu computador).
2. `make subir` — liga tudo e deixa o ambiente pronto, com os dados da Liga já
   carregados.

Pronto. Comece lendo o [contrato](./docs/contrato.md).

---

## ▶️ Começando

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_capstone.git
cd jornada_dados_capstone
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_capstone ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_capstone` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira o terreno

```bash
make verificar
```

### 3. Instale as ferramentas e suba o ambiente

```bash
make instalar   # baixa as ferramentas prontas da Jornada (só na primeira vez)
make subir      # liga tudo, com os dados da Liga já carregados
```

Sobe o **armazenamento** (PostgreSQL, já com os dados da Liga carregados) e o
**container da plataforma** (Python), onde a equipe roda o pipeline, os
contratos e os testes.

> Se um dia aparecer "há versão nova", é porque a Jornada melhorou as
> ferramentas. Enquanto você estiver no meio de um desafio, nada muda. Quando
> quiser atualizar, feche os desafios abertos e rode `make atualizar`.

### 4. Veja onde estão

```bash
make status
```

Mostra os serviços e, parte por parte, se os arquivos da entrega já existem.
Como você ainda não começou, tudo aparece em ⬜.

---

## 🧩 Como a equipe trabalha

1. **Leia o contrato:** [docs/contrato.md](./docs/contrato.md). Escolha o **foco**
   (analítico ou RAG).
2. **Copie os modelos** de [`templates/`](./templates/) para [`entrega/`](./entrega/)
   e preencha. Os modelos servem aos dois focos.
3. **Construa o pipeline** em `entrega/pipeline/rodar.py`. Ele lê a
   [`fonte/`](./fonte/), cria a camada de consumo no schema `plataforma_gold` e
   grava `entrega/evidencias/manifesto.json`. Para rodar:
   `make rodar f=entrega/pipeline/rodar.py` (no container as variáveis `PG*` já
   apontam para o banco: `psycopg2.connect()` sem argumentos conecta).
4. **Escreva os contratos e os testes.** Os contratos descrevem as tabelas de
   consumo; os testes pegam os erros que importam.
5. **Confira:** `make conferir`.

```
  A EQUIPE CONSTRÓI            O REPOSITÓRIO CONFERE              A BANCA AVALIA
┌──────────────────┐        ┌───────────────────────────┐     ┌──────────────────┐
│ entrega/ (8      │        │ make conferir             │     │ a rubrica, com   │
│ partes do        │ ─────► │ completo? roda? testes     │ ──► │ uma mudança de   │
│ contrato)        │        │ passam? contratos batem?   │     │ cenário na hora  │
└──────────────────┘        └───────────────────────────┘     └──────────────────┘
       completo × incompleto, roda × não roda   │   a NOTA sai aqui
```

### `make conferir` — a entrega está completa e roda?

```bash
make conferir        # confere as 8 partes
make conferir e=4    # confere só uma parte (de 1 a 8)
```

Cada linha é um item: ✅ o que está pronto, ❌ o que falta (o texto diz o que
resolve). A conferência:

1. vê se os arquivos de cada parte existem e estão preenchidos;
2. **roda o pipeline da equipe** e confere a camada `plataforma_gold`;
3. compara cada **contrato** com a tabela produzida (colunas, chave única, nulos, mínimo de linhas);
4. roda os **testes da equipe** (`pytest`);
5. confere o manifesto, o fluxo, os SLOs, o runbook, o catálogo e a linhagem.

Ela **não julga qualidade**. Isso é da banca.

### `make status` e `make progresso`

`make status` mostra os serviços e o resumo das partes; `make progresso` mostra
o placar das oito partes pela presença dos arquivos. Nenhum dos dois roda o
pipeline — a prova de verdade é o `make conferir`.

---

## 🎓 A banca

A nota é da banca, pela **[rubrica](./docs/rubrica.md)** (10 itens, pesos de 1 a
2). O `make conferir` é pré-requisito: uma entrega que não passa na conferência
não vai à banca. Na demonstração, a banca **muda um cenário na hora** e observa
como a equipe raciocina.

---

## 📏 As duas regras da Jornada

- **Nenhuma etapa passa só por subir o ambiente.** O `make conferir` sempre pede
  o trabalho da equipe (o pipeline, os contratos, os testes).
- **Os dados saem iguais em qualquer máquina.** A [fonte](./fonte/) tem semente
  fixa e as versões das bibliotecas estão travadas no container.

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **PostgreSQL** | `localhost:9841`, banco `plataforma`, usuário `sudoers`, senha `password` | o armazenamento da plataforma (já com os dados da Liga) |
| **plataforma** | container Python (`make plataforma` abre um shell) | onde o pipeline, os contratos e os testes da equipe rodam |

---

## 📺 Recursos complementares

Do canal da Sudoers, por parte do contrato. São opcionais.

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos que ajudam no dia a dia.

**A plataforma de dados de ponta a ponta**

- [ETL ou ELT? A escolha certa faz diferença!](https://www.youtube.com/shorts/mx1U1QcI9pk)
- [Cloud-Hybrid é o novo normal](https://www.youtube.com/shorts/wAEfPiUsmBk)
- [Governança de Machine Learning importa!](https://www.youtube.com/shorts/tRqdzuiGugA)
- [Como usar dados para tomar decisões eficazes   Guia Completo de Análise de Dados](https://www.youtube.com/shorts/APn3exscQRI)
- [Dados na Tomada de Decisões  Como obter insights e direcionar sua empresa](https://www.youtube.com/shorts/eTZ0a0qvSmQ)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas e artigos mais longos, para quem quer ir além da trilha.

**Parte 1 e 2 — problema, escopo e requisitos**

- [Aula 01 -  Mapa Engenharia de Dados 02   Olhando para o presente](https://www.youtube.com/watch?v=eMlWeO_bOyI)
- [Aula 17 -  Data Lake vs  DW vs Lake House](https://www.youtube.com/watch?v=fypYvwFgwNQ)

**Parte 3 — arquitetura e trade-offs**

- [Aula 08 -  Zonas  e Camada Medalhão](https://www.youtube.com/watch?v=U2IR65IFoRo)
- [Aula 12 - Formatos de Arquivos (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA)
- [Aula 04 - Data Mesh](https://www.youtube.com/watch?v=NbyxUyfEU-w)

**Parte 4 — pipeline e armazenamento**

- [Aula 05 - Ingestão Processamento](https://www.youtube.com/watch?v=Zf_tqpZoC0w)
- [Aula 14 - DBT](https://www.youtube.com/watch?v=EOar4HHU7wM)

**Parte 5 — contratos e testes**

- [Aula 01 - Qualidade em Dados](https://www.youtube.com/watch?v=FdxxQfWHMeQ)
- [Aula 19 - Entendendo DBT](https://www.youtube.com/watch?v=8FlTcSvS_gU)

**Parte 6 — orquestração e monitoramento**

- [Aula 20 - Introdução ao Airflow](https://www.youtube.com/watch?v=teOaGidr4a8)
- [Aula 16 - Airflow](https://www.youtube.com/watch?v=PjfHY-EWuZs)
- [Aula 21 - DataOps](https://www.youtube.com/watch?v=yTZyATYkNj8)
- [DBRE com PostgreSQL | Aula 03 – Confiabilidade, monitoramento e observabilidade](https://www.youtube.com/watch?v=UJb3nFhQ34s)

**Parte 7 — governança e segurança**

- [Aula 02 - Governança de Dados](https://www.youtube.com/watch?v=SaSXiymcBUE)
- [Aula 03 - Ferramentas e metodologia para governança](https://www.youtube.com/watch?v=p-1COTAHoS4)
- [DBRE com PostgreSQL | Aula 39 – Data Observability: métricas, linhagem e ferramentas](https://www.youtube.com/watch?v=tRf2_bHggu8)

**Parte 8 — custos e demonstração**

- [Aula 10 - Uso da Cloud](https://www.youtube.com/watch?v=jYb3bO_-6sA)
- [DBRE com PostgreSQL | Aula 63 – Banco na nuvem e FinOps: latência e custo](https://www.youtube.com/watch?v=Cda9bu9hlSM)

**A cadeia produtiva dos dados**

- [Capítulo 3: O Grão, o Dado e a Máquina — A Nova Cadeia Produtiva Digital](https://medium.com/@aquino.vale/cap%C3%ADtulo-3-o-gr%C3%A3o-o-dado-e-a-m%C3%A1quina-a-nova-cadeia-produtiva-digital-8bac3aab6705) — artigo
- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo

**Transformar dado em informação**

- [Transformando dados em informação](https://medium.com/@aquino.vale/transformando-dados-em-informa%C3%A7%C3%A3o-393c8cb8298d) — artigo
<!-- videos:fim aprofundar -->

O curso completo: [do Transacional ao Big Data](https://www.youtube.com/playlist?list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT).

---

## 📚 Material de apoio

* [📜 O contrato](./docs/contrato.md) — o que entregar e os critérios de aceite
* [🎓 A rubrica da banca](./docs/rubrica.md) — como a nota sai
* [✅ Checklist da equipe](./docs/checklist.md)
* [🧩 Os modelos](./templates/README.md) — para copiar para `entrega/`
* [🗃️ A fonte](./fonte/README.md) — os dados, iguais em qualquer máquina
* [🪟 Preparando o Windows](./docs/windows.md)
* [⌨️ Comandos](./docs/comandos.md) — todo `make` e o que ele faz

---

## 🤝 Contribuição

Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request*.

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece lendo o [contrato](./docs/contrato.md), depois copie os [modelos](./templates/README.md) para `entrega/`.
