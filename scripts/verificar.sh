#!/usr/bin/env bash
# ==========================================================================
# Confere o terreno ANTES de subir: Docker, Compose v2, porta e memoria.
# ==========================================================================
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
[ -f .env ] && set -a && . ./.env && set +a
PROJETO="${COMPOSE_PROJECT_NAME:-jornada_dados_capstone}"
PORTA_POSTGRES="${PORTA_POSTGRES:-9841}"
erros=0
ok()    { echo -e "  ${V}✅${F} $1"; }
aviso() { echo -e "  ${A}⚠️ ${F} $1"; }
erro()  { echo -e "  ${R}❌${F} $1"; erros=$((erros + 1)); }

echo
echo -e "${N}Conferindo o ambiente${F}"
echo
if ! command -v docker >/dev/null 2>&1; then
  erro "Docker nao encontrado. Instale: https://docs.docker.com/get-docker/"; echo; exit 1
fi
if ! docker info >/dev/null 2>&1; then
  erro "O Docker esta instalado, mas nao responde. Ele esta aberto? (no Linux: sudo systemctl start docker)"; echo; exit 1
fi
ok "Docker respondendo ($(docker --version | awk '{print $3}' | tr -d ','))"
if docker compose version >/dev/null 2>&1; then
  ok "Docker Compose v2 ($(docker compose version --short 2>/dev/null))"
else
  erro "Falta o Docker Compose v2. O comando e 'docker compose' (com espaco), nao 'docker-compose'."
fi

porta_ocupada() {
  local p="$1"
  if command -v ss >/dev/null 2>&1; then
    ss -ltn 2>/dev/null | awk '{print $4}' | grep -qE "[:.]${p}\$"
  elif command -v lsof >/dev/null 2>&1; then
    lsof -iTCP:"$p" -sTCP:LISTEN >/dev/null 2>&1
  else
    (exec 3<>"/dev/tcp/127.0.0.1/$p") >/dev/null 2>&1
  fi
}
if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx "${PROJETO}_postgres"; then
  ok "porta $PORTA_POSTGRES (PostgreSQL) em uso pelo proprio container - ja esta no ar"
elif porta_ocupada "$PORTA_POSTGRES"; then
  erro "porta $PORTA_POSTGRES (PostgreSQL) ocupada por outro programa."
  echo "       Abra o arquivo .env e troque PORTA_POSTGRES=$PORTA_POSTGRES por outra, ex.: PORTA_POSTGRES=$((PORTA_POSTGRES + 1))"
else
  ok "porta $PORTA_POSTGRES livre (PostgreSQL)"
fi

mem_kb=$(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0)
mem_gb=$(( mem_kb / 1024 / 1024 / 1024 ))
if [ "$mem_gb" -ge 4 ]; then
  ok "memoria disponivel para o Docker: ${mem_gb} GB"
elif [ "$mem_gb" -ge 2 ]; then
  aviso "memoria disponivel para o Docker: ${mem_gb} GB. Funciona, mas feche outros programas pesados."
else
  aviso "memoria para o Docker abaixo de 2 GB. Aumente em Docker Desktop > Settings > Resources."
fi
echo
if [ "$erros" -gt 0 ]; then
  echo -e "${R}${erros} problema(s) acima.${F} Corrija e rode ${N}make verificar${F} de novo."; echo; exit 1
fi
echo -e "${V}Tudo certo.${F} Proximo passo: ${N}make subir${F}"
echo
