#!/usr/bin/env bash
# Espera os containers ficarem saudaveis.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
LIMITE=300
for s in $SERVICOS; do
  c="${PROJETO}_$s"; inicio=$(date +%s)
  while true; do
    e=$(saude "$s")
    if [ "$e" = healthy ]; then
      echo -e "\r  ${V}✅${F} $c pronto                              "; break
    fi
    if [ "$e" = ausente ]; then
      echo -e "  ${R}❌${F} o container $c nao existe. Rode: make subir"; exit 1
    fi
    agora=$(date +%s)
    if [ $((agora - inicio)) -ge "$LIMITE" ]; then
      echo -e "\n  ${R}❌${F} $c nao ficou pronto em ${LIMITE}s (estado: $e)."
      echo "     Veja o motivo com: docker logs $c | tail -30"; exit 1
    fi
    echo -ne "\r  ${A}⏳${F} esperando $c ... ${C}$((agora - inicio))s${F}   "
    sleep 2
  done
done
