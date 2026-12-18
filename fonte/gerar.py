# -*- coding: utf-8 -*-
"""
Gera os dados-fonte da plataforma, SEMPRE iguais em qualquer maquina.

A semente e fixa (SEMENTE) e as versoes das bibliotecas estao travadas no
container. O resultado e deterministico: reproduza com

    python3 fonte/gerar.py

Dominio: a Liga Sudoers e um e-commerce que entrega em SP, MG e RJ. A fonte
sao quatro arquivos que "chegam" todo dia, como se viessem de um sistema
transacional: clientes, pedidos, itens e entregas.
"""
import csv
import os
import random
from datetime import date, timedelta

SEMENTE = 20260817
random.seed(SEMENTE)

RAIZ = os.path.dirname(os.path.abspath(__file__))
INICIO = date(2026, 3, 2)
DIAS = 180
UFS = ["SP", "MG", "RJ"]
CIDADES = {"SP": ["Sao Paulo", "Campinas", "Santos"],
           "MG": ["Belo Horizonte", "Uberlandia", "Juiz de Fora"],
           "RJ": ["Rio de Janeiro", "Niteroi", "Petropolis"]}
SEGMENTOS = ["varejo", "atacado", "assinatura"]
CANAIS = ["site", "app", "marketplace"]
PRODUTOS = [("P001", "Teclado", 180.0), ("P002", "Mouse", 90.0),
            ("P003", "Monitor", 950.0), ("P004", "Headset", 260.0),
            ("P005", "Webcam", 210.0), ("P006", "Cadeira", 1200.0)]

N_CLIENTES = 200
N_PEDIDOS = 2400


def escrever(nome, cabecalho, linhas):
    caminho = os.path.join(RAIZ, nome)
    with open(caminho, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(cabecalho)
        w.writerows(linhas)
    print("  %-16s %6d linhas" % (nome, len(linhas)))


# clientes ----------------------------------------------------------------
clientes = []
for i in range(1, N_CLIENTES + 1):
    uf = random.choice(UFS)
    criado = INICIO - timedelta(days=random.randint(0, 400))
    clientes.append([i, "Cliente %03d" % i, uf, random.choice(CIDADES[uf]),
                     random.choice(SEGMENTOS), criado.isoformat()])
escrever("clientes.csv",
         ["cliente_id", "nome", "uf", "cidade", "segmento", "criado_em"], clientes)

# pedidos + itens + entregas ----------------------------------------------
pedidos, itens, entregas = [], [], []
item_id = 0
for pid in range(1, N_PEDIDOS + 1):
    cliente_id = random.randint(1, N_CLIENTES)
    dia = INICIO + timedelta(days=random.randint(0, DIAS - 1))
    canal = random.choice(CANAIS)
    # alguns pedidos cancelados (ruido realista, sempre o mesmo por semente)
    status = "cancelado" if random.random() < 0.08 else "concluido"
    n_itens = random.randint(1, 4)
    total = 0.0
    for _ in range(n_itens):
        item_id += 1
        prod = random.choice(PRODUTOS)
        qtd = random.randint(1, 3)
        preco = prod[2]
        total += qtd * preco
        itens.append([item_id, pid, prod[0], prod[1], qtd, "%.2f" % preco])
    pedidos.append([pid, cliente_id, dia.isoformat(), canal, status, "%.2f" % total])
    # entrega so para pedidos concluidos
    if status == "concluido":
        prazo = dia + timedelta(days=random.randint(2, 7))
        atraso = random.random() < 0.15
        entregue = prazo + timedelta(days=random.randint(1, 5)) if atraso else \
            dia + timedelta(days=random.randint(1, 6))
        entregas.append([pid, dia.isoformat(), prazo.isoformat(),
                         entregue.isoformat(), "atrasada" if atraso else "no_prazo"])

escrever("pedidos.csv",
         ["pedido_id", "cliente_id", "data_pedido", "canal", "status", "valor_total"], pedidos)
escrever("itens.csv",
         ["item_id", "pedido_id", "produto_id", "produto", "quantidade", "preco_unitario"], itens)
escrever("entregas.csv",
         ["pedido_id", "data_pedido", "prazo_entrega", "entregue_em", "situacao"], entregas)
print("Fonte gerada (semente %d)." % SEMENTE)
