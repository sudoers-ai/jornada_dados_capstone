#!/usr/bin/env bash
# make diagnostico - junta o que a manutencao precisa para ajudar.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
echo "=== versoes ==="; docker --version; docker compose version 2>/dev/null
echo "=== containers ==="; docker compose ps -a 2>/dev/null
echo "=== saude ==="; for s in $SERVICOS; do echo "$s: $(saude "$s")"; done
echo "=== entrega/ ==="; ls -R entrega 2>/dev/null | head -60
echo "=== logs postgres (30) ==="; docker logs "${PROJETO}_postgres" 2>&1 | tail -30
echo "=== logs plataforma (30) ==="; docker logs "${PROJETO}_plataforma" 2>&1 | tail -30
