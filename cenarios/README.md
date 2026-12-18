# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem **mantém** o repositório. A equipe usa só os comandos do README e do
[docs/comandos.md](../docs/comandos.md).

Depois do contrato, é assim que o dia a dia de uma plataforma de dados aparece:
alguém relata um problema — o painel não bate, a carga dobrou, o dado veio sujo —
sem dizer a causa. Os chamados exercitam, em pequeno, o que o capstone cobra no
grande: camada de consumo correta, carga idempotente e incremental, deduplicação,
reprocessamento por período e testes de dados.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o "resolvido quando" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo da equipe, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container da plataforma), o mesmo desenho
do `jornada_dados_ds_storytelling` e do `jornada_dados_ml`. Um pré-requisito que
falta vira `Recusa("o que fazer")`. O estado fica em `.cenarios.json` e `chamados/`,
os dois fora do git. Os dados de cada chamado ficam no schema `chamados` do banco.

## As regras

* **Nenhum atalho resolve.** O `make conferir` da entrega, o `make gabarito` e o `make subir` não fecham chamado.
* **Só vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu.
* **A conferência refaz a conta** a partir dos dados do schema `chamados`, montados da fonte (`fonte/*.csv`, iguais em qualquer máquina). Cada chamado confere que a sua fonte continua intacta: o chamado se resolve no pipeline/análise, não apagando dados.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os nove chamados

A causa de cada chamado e a solução ficam fora deste repositório (lugar privado).
Aqui vai só o código, o título e quem pediu.

### 🟢 Júnior

| | O chamado | Quem pediu |
|---|---|---|
| `j1` | "A receita do painel não bate com a do financeiro" | Rafaela, da Controladoria |
| `j2` | "A taxa de atraso está baixa demais" | Paulo, da Logística |
| `j3` | "O ranking de produtos saiu estranho" | Bruno, de Produto |

### 🟡 Pleno

| | O chamado | Quem pediu |
|---|---|---|
| `p1` | "A carga rodou duas vezes e o faturamento dobrou" | Diego, da Engenharia de Dados |
| `p2` | "O faturamento por segmento está inflado" | Rafaela, da Controladoria |
| `p3` | "A carga reprocessa 181 dias toda noite" | Diego, da Engenharia de Dados |

### 🔴 Sênior

| | O chamado | Quem pediu |
|---|---|---|
| `s1` | "O mesmo cliente aparece com dados diferentes" | Marina, do Marketing |
| `s2` | "Reprocessar só os 3 dias que vieram errados" | Diego, da Engenharia de Dados |
| `s3` | "O dado ruim chegou à diretoria" | Teresa, diretora de Operações |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py (passa) e PASTA/<c>.errada* (recusadas)
```

O teste guarda e devolve o estado da equipe, e falha se algo fora do schema
`chamados` mudar.
