#!/usr/bin/env bash
# make status - "onde a equipe parou?"  Servicos + resumo das 8 partes do contrato.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}❌${F} O Docker nao esta respondendo. Ele esta aberto? (make verificar)"; echo; exit 1
fi

echo
prontos=0; criados=0; linha=""
for s in $SERVICOS; do
  case "$(saude "$s")" in
    healthy)  prontos=$((prontos + 1)); criados=$((criados + 1)); bola="${V}●${F}" ;;
    starting) criados=$((criados + 1)); bola="${A}●${F}" ;;
    ausente)  bola="${C}○${F}" ;;
    *)        criados=$((criados + 1)); bola="${R}●${F}" ;;
  esac
  linha="$linha${linha:+   }$bola $s"
done

if [ "$criados" = 0 ]; then
  echo -e "  ${N}servicos${F}  ${C}nenhum no ar${F}"
  echo; echo -e "  Suba o ambiente com ${N}make subir${F}."
  echo; exit 0
fi

echo -e "  ${N}servicos${F}  $prontos de 2 prontos"
echo -e "   $linha"
echo
if [ "$prontos" -lt 2 ]; then
  echo -e "  ${A}Os dois servicos precisam estar prontos.${F} Rode ${N}make subir${F}."
  echo; exit 0
fi

no_plataforma python -m liga.progresso
echo -e "  A prova de verdade: ${N}make conferir${F} (confere tudo) ou ${N}make conferir p=N${F} (uma parte)."
echo -e "  Depois do contrato, os chamados do dia a dia: ${N}make cenarios${F}."
echo
