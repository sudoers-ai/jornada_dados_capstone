# ==========================================================================
# Liga Sudoers - Capstone: Production-Ready AI Data Platform - atalhos
#
#   make ajuda       lista tudo
#
# Dois atalhos acompanham a entrega:
#   make status      onde paramos?  (os servicos e as 8 partes do contrato)
#   make conferir    a entrega esta completa e roda?  (parte por parte)
#
# A nota NAO sai daqui: o make conferir so diz completo x incompleto, roda x
# nao roda. A qualidade e avaliada pela banca, com a rubrica (docs/rubrica.md).
#
# As ferramentas e os dados vem da familia de imagens da Jornada, fixados em
# liga.versao (familia 2027.1, momento v1-padrao-2026-09). liga.mk cuida de
# instalar, atualizar, restaurar-momento e conferir-momento.
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose

export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export COMPOSE_PROJECT_NAME PORTA_POSTGRES

# --- liga.mk: familia de imagens e momento de dados da Liga ---------------
# nomes do banco deste curso (liga.mk usa estes valores):
LIGA_SERVICO_BANCO := postgres
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_USER       := sudoers
LIGA_DB_NAME       := plataforma
# conferir-momento: confere o OLTP do momento tabela por tabela (sha256)
LIGA_CMD_CONFERIR  := bash scripts/conferir_momento.sh
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir status derruba limpar logs consertar diagnostico \
        conferir progresso gabarito psql plataforma testar-trilha testar-docs \
        rodar cenario dica cenarios testar-cenarios testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Capstone: Production-Ready AI Data Platform"
	@echo "  ----------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-18s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  O contrato esta no README.md; a rubrica da banca em docs/rubrica.md."
	@echo "  A entrega da equipe fica na pasta entrega/ (comece pelos modelos em templates/)."
	@echo "  Chamados do dia a dia (depois do contrato): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso  ## sobe o armazenamento (com os dados da Liga) e a plataforma
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@echo ""
	@echo "  Tudo no ar. A equipe trabalha na pasta entrega/."
	@echo "  Onde paramos?  make status      A entrega roda?  make conferir"
	@echo ""

status:      ## onde paramos? os servicos e as 8 partes do contrato
	@bash scripts/status.sh

derruba:     ## para os containers (MANTEM o banco e a entrega)
	$(DC) down

limpar:      ## para tudo e APAGA o banco (a pasta entrega/ fica)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=postgres)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga o banco)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que a manutencao precisa
	@bash scripts/diagnostico.sh

# ---------------------------------------------------------------- trabalho
plataforma:  ## abre um shell no container da plataforma
	@docker compose exec plataforma bash

psql:        ## abre o psql no armazenamento (saia com \q)
	@docker compose exec postgres psql -v ON_ERROR_STOP=1 -U sudoers -d plataforma

rodar:       ## roda um arquivo .py no container (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@docker compose exec -T plataforma python "$(f)"

# ---------------------------------------------------------------- provas
conferir:    ## a entrega, uma parte (make conferir e=1) ou um chamado (c=j1): esta certo?
	@if [ -n "$(c)" ]; then bash scripts/cenario.sh conferir "$(c)"; else bash scripts/conferir.sh "$(or $(e),$(p))"; fi

progresso:   ## o placar da entrega (as 8 partes, pela presenca dos arquivos)
	@bash scripts/esperar.sh >/dev/null 2>&1 || true
	@docker compose exec -T plataforma python -m liga.progresso

gabarito:    ## instala a entrega de referencia (manutencao): make gabarito g=/caminho
	@bash scripts/gabarito.sh "$(g)"

# ---------------------------------------------------------------- manutencao
testar-trilha: ## (manutencao) conferir vermelho no vazio e nas entregas .errada*, verde na referencia
	@python3 tests/testar_trilha.py $(if $(s),--solucoes $(s))

testar-docs: ## (manutencao) links, comandos make e as 8 partes batem; e a sentinela da familia (sem Docker)
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py
	@python3 tests/test_recusa.py
	@$(MAKE) --no-print-directory conferir-videos

# Guarda: a prova publica apaga e refaz o seu trabalho (chamados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar ## (CI) a entrega vazia reprova, os chamados reprovam sem solucao, e os docs batem
	@$(MAKE) --no-print-directory testar-docs
	$(DC) up -d
	@bash scripts/esperar.sh
	@echo "  [sem-solucao] a entrega vazia deve REPROVAR na conferencia..."
	@if docker compose exec -T plataforma python -m liga.conferir >/dev/null 2>&1; then \
	  echo "  X a conferencia aprovou com a entrega vazia"; exit 1; \
	else echo "  ok a conferencia reprova a entrega vazia"; fi
	@echo "  [sem-solucao] os modelos copiados sem preencher devem REPROVAR..."
	@docker compose exec -T plataforma python tests/testar_modelos.py
	@$(MAKE) --no-print-directory testar-cenarios

testar-com-solucao: ## (provas privadas) aplica SOLUCOES= e confere que aprovam e as erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=/caminho" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	$(DC) up -d
	@bash scripts/esperar.sh
	@python3 tests/testar_trilha.py --solucoes "$(SOLUCOES)"
	@$(MAKE) --no-print-directory testar-cenarios s="$(SOLUCOES)/cenarios"

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh >/dev/null 2>&1 || true
	@rm -rf saida/cenarios_sol; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/cenarios_sol; fi
	@docker compose exec -T plataforma python tests/testar_cenarios.py $(if $(s),--solucoes saida/cenarios_sol); r=$$?; rm -rf saida/cenarios_sol; exit $$r
