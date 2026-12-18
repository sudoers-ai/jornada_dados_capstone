#!/usr/bin/env bash
# Funcoes comuns aos scripts. Carregue com:  . scripts/comum.sh
set -uo pipefail
[ -f .env ] && set -a && . ./.env && set +a

PROJETO="${COMPOSE_PROJECT_NAME:-jornada_dados_capstone}"
SERVICOS="postgres plataforma"
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"
export PROJETO SERVICOS

# estado de saude de um servico: healthy | starting | parado | ausente
saude() {
  local c="${PROJETO}_$1" e
  e=$(docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}' "$c" 2>/dev/null) || e="ausente"
  case "$e" in
    healthy)  echo healthy ;;
    starting) echo starting ;;
    running)  echo healthy ;;
    "")       echo ausente ;;
    *)        echo "$e" ;;
  esac
}

no_plataforma() { docker compose exec -T plataforma "$@"; }

exigir_no_ar() {
  local falta=0
  for s in $SERVICOS; do
    [ "$(saude "$s")" = healthy ] || falta=1
  done
  if [ "$falta" = 1 ]; then
    echo -e "  ${A}Os servicos precisam estar prontos.${F} Rode ${N}make subir${F} e ${N}make status${F}."
    return 1
  fi
  return 0
}
