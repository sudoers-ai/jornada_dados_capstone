#!/usr/bin/env bash
# make limpar - para tudo e APAGA o banco (a pasta entrega/ da equipe fica).
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
echo
echo -e "  ${A}Isto vai parar os containers e APAGAR o banco (o volume).${F}"
echo -e "  A sua pasta entrega/ NAO e apagada."
echo
if [ "${SIM:-}" != 1 ]; then
  read -r -p "  Digite APAGAR para confirmar: " r
  [ "$r" = APAGAR ] || { echo "  cancelado."; exit 0; }
fi
docker compose down -v
echo -e "  ${V}✅${F} tudo parado e o banco apagado. Para recomecar: make subir"
