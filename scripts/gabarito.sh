#!/usr/bin/env bash
# ==========================================================================
# make gabarito - instala a ENTREGA DE REFERENCIA em entrega/ (para manutencao).
#
# A entrega de referencia e a prova minima que passa o make conferir. Ela e
# guardada em repositorio PRIVADO (nao vem no clone do aluno). Aponte a pasta:
#
#     make gabarito g=/caminho/da/entrega_de_referencia
#
# Sem g=, procura em .gabarito/referencia (caso voce tenha copiado para la).
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
origem="${1:-.gabarito/referencia}"
if [ ! -d "$origem" ]; then
  echo -e "  ${A}A entrega de referencia nao esta aqui.${F}"
  echo "  Ela e guardada em repositorio privado (a banca e a manutencao a usam)."
  echo "  Uso: make gabarito g=/caminho/da/entrega_de_referencia"
  exit 1
fi
rm -rf entrega
mkdir -p entrega
cp -r "$origem"/. entrega/
echo -e "  ${V}✅${F} entrega de referencia instalada em entrega/ (a partir de $origem)."
echo "  Agora rode: make conferir"
