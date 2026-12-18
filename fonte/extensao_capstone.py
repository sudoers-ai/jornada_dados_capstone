# -*- coding: utf-8 -*-
"""
Gera a fonte (camada de aterrissagem) do capstone a partir do MOMENTO da Liga.

O capstone nao inventa mais os proprios dados: a loja e a MESMA de todos os
cursos da Jornada (momento v1-padrao-2026-09). Este script le o OLTP do momento
(pessoas, pedidos, itens, produtos) de /momento/<MOMENTO>/ e escreve os quatro
arquivos que "chegam" todo dia, como se viessem do sistema transacional:

    clientes.csv  pedidos.csv  itens.csv  entregas.csv

O que e SO do capstone e uma EXTENSAO deterministica sobre o momento, com
semente propria (derivada de 42 e do nome do curso): a UF/cidade e o segmento
do cliente, o canal e o status do pedido, e a tabela de entregas (prazo e
atraso). A extensao NUNCA altera uma linha do momento: so acrescenta colunas e
a tabela de entregas. O resultado e identico em qualquer maquina.

    python3 fonte/extensao_capstone.py        # le /momento/${MOMENTO}
"""
import csv
import os
import random
import zlib
from datetime import date, datetime, timedelta

RAIZ = os.path.dirname(os.path.abspath(__file__))
MOMENTO = os.getenv("MOMENTO", "v1-padrao-2026-09")
MOM_DIR = os.getenv("MOMENTO_DIR", os.path.join("/momento", MOMENTO))

# semente propria do curso, derivada de 42 e do nome (deterministica)
SEMENTE = (42 * 1000003 + zlib.crc32(b"capstone")) % (2 ** 31)
random.seed(SEMENTE)

INICIO = date(2026, 3, 2)
UFS = ["SP", "MG", "RJ"]
CIDADES = {"SP": ["Sao Paulo", "Campinas", "Santos"],
           "MG": ["Belo Horizonte", "Uberlandia", "Juiz de Fora"],
           "RJ": ["Rio de Janeiro", "Niteroi", "Petropolis"]}
SEGMENTOS = ["varejo", "atacado", "assinatura"]
CANAIS = ["site", "app", "marketplace"]


def ler(nome):
    """Le um CSV do momento (formato COPY, sem cabecalho)."""
    with open(os.path.join(MOM_DIR, nome), encoding="utf-8") as fh:
        return list(csv.reader(fh))


def escrever(nome, cabecalho, linhas):
    caminho = os.path.join(RAIZ, nome)
    with open(caminho, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cabecalho)
        w.writerows(linhas)
    print("  %-16s %6d linhas" % (nome, len(linhas)))


# --- le o OLTP do momento -------------------------------------------------
pessoas = ler("pessoas.csv")                 # id, nome, sexo, dt_nasc
pedidos_m = ler("pedidos.csv")               # id, id_pessoa, dt_venda, valor_total
itens_m = ler("itens_pedidos.csv")           # id_pedido, id_produto, qtde, valor_total
produtos = ler("produtos.csv")               # id, id_categoria, descricao, valor_unit
PROD = {p[0]: (p[2], p[3]) for p in produtos}  # id -> (descricao, valor_unit)

# --- clientes: pessoas do momento + extensao (uf, cidade, segmento) -------
clientes = []
for p in pessoas:
    cid, nome = p[0], p[1]
    uf = random.choice(UFS)
    criado = INICIO - timedelta(days=random.randint(0, 400))
    clientes.append([cid, nome, uf, random.choice(CIDADES[uf]),
                     random.choice(SEGMENTOS), criado.isoformat()])
escrever("clientes.csv",
         ["cliente_id", "nome", "uf", "cidade", "segmento", "criado_em"], clientes)

# --- pedidos: pedidos do momento + extensao (canal, status) ---------------
pedidos = []
status_por_pedido = {}
data_por_pedido = {}
for r in pedidos_m:
    pid, id_pessoa, dt_venda, valor_total = r[0], r[1], r[2], r[3]
    dia = dt_venda[:10]
    canal = random.choice(CANAIS)
    status = "cancelado" if random.random() < 0.08 else "concluido"
    status_por_pedido[pid] = status
    data_por_pedido[pid] = dia
    pedidos.append([pid, id_pessoa, dia, canal, status, valor_total])
escrever("pedidos.csv",
         ["pedido_id", "cliente_id", "data_pedido", "canal", "status", "valor_total"], pedidos)

# --- itens: itens do momento + nome e preco unitario do produto -----------
itens = []
item_id = 0
for r in itens_m:
    id_pedido, id_produto, qtde = r[0], r[1], r[2]
    descricao, valor_unit = PROD[id_produto]
    item_id += 1
    itens.append([item_id, id_pedido, id_produto, descricao, qtde, valor_unit])
escrever("itens.csv",
         ["item_id", "pedido_id", "produto_id", "produto", "quantidade", "preco_unitario"], itens)

# --- entregas: extensao (so pedidos concluidos) ---------------------------
entregas = []
for pid, status in status_por_pedido.items():
    if status != "concluido":
        continue
    dia = date.fromisoformat(data_por_pedido[pid])
    prazo = dia + timedelta(days=random.randint(2, 7))
    atraso = random.random() < 0.15
    if atraso:
        entregue = prazo + timedelta(days=random.randint(1, 5))
    else:
        entregue = dia + timedelta(days=random.randint(1, 6))
    entregas.append([pid, dia.isoformat(), prazo.isoformat(),
                     entregue.isoformat(), "atrasada" if atraso else "no_prazo"])
# ordena por pedido_id (a fonte "chega" ordenada)
entregas.sort(key=lambda e: int(e[0]))
escrever("entregas.csv",
         ["pedido_id", "data_pedido", "prazo_entrega", "entregue_em", "situacao"], entregas)

print("Fonte gerada do momento %s (semente %d)." % (MOMENTO, SEMENTE))
