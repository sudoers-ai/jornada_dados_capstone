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
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose

export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export COMPOSE_PROJECT_NAME PORTA_POSTGRES

.PHONY: ajuda verificar subir status derruba limpar logs consertar diagnostico \
        conferir progresso gabarito psql plataforma testar-trilha testar-docs

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Capstone: Production-Ready AI Data Platform"
	@echo "  ----------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  O contrato esta no README.md; a rubrica da banca em docs/rubrica.md."
	@echo "  A entrega da equipe fica na pasta entrega/ (comece pelos modelos em templates/)."
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe o armazenamento e o container da plataforma
	$(DC) up -d --build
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

# ---------------------------------------------------------------- provas
conferir:    ## a entrega esta completa e roda?  (p=N confere so a parte N)
	@bash scripts/conferir.sh "$(p)"

progresso:   ## o placar da entrega (as 8 partes, pela presenca dos arquivos)
	@bash scripts/esperar.sh >/dev/null 2>&1 || true
	@docker compose exec -T plataforma python -m liga.progresso

gabarito:    ## instala a entrega de referencia (manutencao): make gabarito g=/caminho
	@bash scripts/gabarito.sh "$(g)"

# ---------------------------------------------------------------- manutencao
testar-trilha: ## (manutencao) conferir vermelho no vazio e nas entregas .errada*, verde na referencia
	@python3 tests/testar_trilha.py $(if $(s),--solucoes $(s))

testar-docs: ## (manutencao) links, comandos make e as 8 partes batem entre si (sem Docker)
	@python3 tests/conferir_docs.py
