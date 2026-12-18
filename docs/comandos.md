# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo \`make\` deste repositório é um atalho para comandos \`docker\`. Rode sempre
na **pasta raiz**. No Windows, tudo aqui é digitado no terminal do Ubuntu (WSL):
veja [Preparando o Windows](./windows.md).

## Ambiente

| \`make\` | Equivalente | Para quê |
|---|---|---|
| \`make verificar\` | \`bash scripts/verificar.sh\` | confere Docker, porta e memória antes de subir |
| \`make instalar\` | \`docker compose pull\` | baixa as ferramentas prontas da Jornada (só na 1a vez) |
| \`make subir\` | \`docker compose up -d\` | sobe o armazenamento (com os dados da Liga) e a plataforma |
| \`make status\` | \`bash scripts/status.sh\` | os serviços estão prontos? em que parte estamos? |
| \`make derruba\` | \`docker compose down\` | para tudo, **mantendo** o banco e a entrega |
| \`make limpar\` | \`bash scripts/limpar.sh\` (pede \`APAGAR\`) | para tudo e **apaga o banco** (a entrega fica) |
| \`make logs s=postgres\` | \`docker compose logs -f postgres\` | segue os logs de um serviço |
| \`make consertar\` | \`docker compose up -d --force-recreate\` | recria os containers sem apagar o banco |
| \`make diagnostico\` | \`bash scripts/diagnostico.sh\` | relatório para a manutenção |
| \`make atualizar\` | troca para a versão nova da Jornada | só quando não há chamado aberto |
| \`make restaurar-momento\` | recarrega os dados da Liga (APAGA o banco) | \`SIM=1\` pula a confirmação |
| \`make conferir-momento\` | os dados do banco batem com o momento da Liga? | a loja é a mesma em todos os cursos |

## Trabalho

| \`make\` | Equivalente | Para quê |
|---|---|---|
| \`make plataforma\` | \`docker compose exec plataforma bash\` | um shell no container da plataforma |
| \`make psql\` | \`docker compose exec postgres psql -U sudoers -d plataforma\` | SQL direto no armazenamento (saia com \`\q\`) |

## Provas

| \`make\` | Equivalente | Para quê |
|---|---|---|
| \`make conferir\` | \`docker compose exec plataforma python -m liga.conferir\` | a entrega está completa e roda? (as 8 partes) |
| \`make conferir p=4\` | \`... python -m liga.conferir 4\` | confere só uma parte (de 1 a 8) |
| \`make progresso\` | \`... python -m liga.progresso\` | o placar das 8 partes (presença dos arquivos) |

## Chamados do dia a dia

Depois do contrato. Cada chamado é um problema real da plataforma, criado no seu
ambiente. O repositório não sabe de tokens — isso é da Jornada.

| `make` | Para quê |
|---|---|
| `make cenarios` | lista os nove chamados (abertos, resolvidos, dicas vistas) |
| `make cenario c=j1` | abre um chamado (`c=0` desfaz os abertos) |
| `make rodar f=chamados/j1.py` | roda o seu arquivo do chamado no container |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make dica c=j1` | a próxima dica (são 3 por chamado) |

## Manutenção (para quem mantém o repositório)

| \`make\` | Para quê |
|---|---|
| \`make gabarito g=/caminho\` | instala a entrega de referência (privada) em \`entrega/\` |
| \`make testar-trilha s=/caminho\` | \`conferir\` vermelho no vazio e nas entregas \`.errada*\`, verde na referência |
| \`make testar-docs\` | links, comandos \`make\` e as 8 partes batem entre si (não precisa do Docker) |
| `make testar-cenarios s=/caminho` | abre e reprova cada chamado; com `s=`, roda as soluções (e recusa as erradas) |
