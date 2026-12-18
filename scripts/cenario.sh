#!/usr/bin/env bash
# ==========================================================================
# make cenario c=j1 | make dica c=j1 | make cenarios | make conferir c=j1
#
# Os chamados do dia a dia da plataforma. O trabalho fica em liga/cenarios.py,
# que roda dentro do container da plataforma (o mesmo do make conferir).
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

exigir_no_ar || exit 1
no_plataforma python -m liga.cenarios "$@"
