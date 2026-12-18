#!/bin/sh
# Carrega o momento congelado no banco, na PRIMEIRA subida.
# Roda depois de 00_schema.sql (ordem alfabetica do /docker-entrypoint-initdb.d).
# Carrega o OLTP da loja (public) e grava o nome do momento em liga.momento.
set -eu
MOM="/momento/$LIGA_MOMENTO"
echo "[momento] carregando $LIGA_MOMENTO (OLTP) de $MOM"

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" -f "$MOM/carga_oltp.sql"

CONTEUDO=$(cat "$MOM/MOMENTO.json")
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
     -v nome="$LIGA_MOMENTO" -v conteudo="$CONTEUDO" <<'SQL'
INSERT INTO liga.momento (momento, conteudo)
VALUES (:'nome', :'conteudo'::jsonb)
ON CONFLICT (momento) DO NOTHING;
SQL

echo "[momento] pronto"
