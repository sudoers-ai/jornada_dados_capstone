# 🚨 Os chamados do dia a dia: como sao feitos

> ⬅️ [README principal](../README.md)

Para quem **mantem** o repositorio. A equipe usa so os comandos do README e do
[docs/comandos.md](../docs/comandos.md).

Depois do contrato, e assim que o dia a dia de uma plataforma de dados aparece:
alguem relata um problema — o painel nao bate, a carga dobrou, o dado veio sujo —
sem dizer a causa. Os chamados exercitam, em pequeno, o que o capstone cobra no
grande: camada de consumo correta, carga idempotente e incremental, deduplicacao,
reprocessamento por periodo e testes de dados.

## Um chamado e uma pasta

| Arquivo | O que e |
|---|---|
| `chamado.md` | o pedido: `# Titulo`, `**De:** quem pediu`, o "resolvido quando" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que esta errado, como resolver |
| `modelo.py` | o arquivo da equipe, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor e `liga/cenarios.py` (Python, no container da plataforma), o mesmo desenho
do `jornada_dados_ds_storytelling` e do `jornada_dados_ml`. Um pre-requisito que
falta vira `Recusa("o que fazer")`. O estado fica em `.cenarios.json` e `chamados/`,
os dois fora do git. Os dados de cada chamado ficam no schema `chamados` do banco.

## As regras

* **Nenhum atalho resolve.** O `make conferir` da entrega, o `make gabarito` e o `make subir` nao fecham chamado.
* **So vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu.
* **A conferencia refaz a conta** a partir dos dados do schema `chamados`, montados da fonte (`fonte/*.csv`, iguais em qualquer maquina). Cada chamado confere que a sua fonte continua intacta: o chamado se resolve no pipeline/analise, nao apagando dados.
* **A ultima linha diz o que falta**, em portugues: e ela que a Jornada mostra.
* **O repositorio nao sabe de moedas.** O relogio, o preco das dicas e as moedas sao da Jornada.
* **Sem solucao aqui:** o repositorio e publico. As solucoes ficam num lugar privado.

## Os nove chamados

### 🟢 Junior

| | O chamado | O defeito | Resolvido quando |
|---|---|---|---|
| `j1` | "A receita do painel nao bate com a do financeiro" | a soma por UF inclui pedidos cancelados | a receita por UF conta so os concluidos |
| `j2` | "A taxa de atraso esta baixa demais" | o denominador sao todos os pedidos, nao as entregas | a taxa por UF e atrasadas / entregas da UF |
| `j3` | "O ranking de produtos saiu estranho" | conta linhas de item em vez de somar a quantidade | a quantidade por produto e a soma de `quantidade` |

### 🟡 Pleno

| | O chamado | O defeito | Resolvido quando |
|---|---|---|---|
| `p1` | "A carga rodou duas vezes e o faturamento dobrou" | a ingestao nao e idempotente (pedidos repetidos) | a receita por canal usa cada pedido uma vez |
| `p2` | "O faturamento por segmento esta inflado" | juntar com itens multiplica o valor do pedido (fan-out) | a receita por segmento soma cada pedido uma vez |
| `p3` | "A carga reprocessa 180 dias toda noite" | o modelo refaz tudo em vez de so o que e novo | so os dias novos entram, e o total bate com o completo |

### 🔴 Senior

| | O chamado | O defeito | Resolvido quando |
|---|---|---|---|
| `s1` | "O mesmo cliente aparece com dados diferentes" | eventos de cadastro repetidos e fora de ordem | ha uma linha por cliente, com o ultimo valor |
| `s2` | "Reprocessar so os 3 dias que vieram errados" | falta um reprocessamento por periodo | os 3 dias batem, e os outros nao sao tocados |
| `s3` | "O dado ruim chegou a diretoria" | nao ha verificacao de qualidade entre as camadas | os testes da equipe aprovam o lote bom e barram os ruins |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py (passa) e PASTA/<c>.errada* (recusadas)
```

O teste guarda e devolve o estado da equipe, e falha se algo fora do schema
`chamados` mudar.
