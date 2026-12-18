# -*- coding: utf-8 -*-
"""Conexao com o armazenamento da plataforma (PostgreSQL)."""
import os
import psycopg2

V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

_CFG = dict(host=os.getenv("PGHOST", "postgres"), dbname=os.getenv("PGDATABASE", "plataforma"),
            user=os.getenv("PGUSER", "sudoers"), password=os.getenv("PGPASSWORD", "password"))


def conexao():
    con = psycopg2.connect(**_CFG)
    con.autocommit = True
    return con


def valor(consulta, *args):
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta, args or None)
        linha = cur.fetchone()
        return linha[0] if linha else None
    finally:
        con.close()


def linhas(consulta, *args):
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta, args or None)
        return cur.fetchall()
    finally:
        con.close()


def colunas_de(schema, tabela):
    return [r[0] for r in linhas(
        "SELECT column_name FROM information_schema.columns "
        "WHERE table_schema=%s AND table_name=%s", schema, tabela)]
