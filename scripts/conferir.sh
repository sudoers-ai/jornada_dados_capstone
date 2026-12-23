#!/usr/bin/env bash
# make conferir - a entrega esta completa e roda?  (e=N, ou p=N, confere so uma parte)
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
exigir_no_ar || exit 1
no_plataforma python -m liga.conferir "${1:-}"
