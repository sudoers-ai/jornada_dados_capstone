# -*- coding: utf-8 -*-
"""
Chamado s3: o portao de qualidade entre a origem e a camada de consumo.

Para cada lote, diz se ele passa nos testes de dados. Grava chamados.s3
(lote, aprovado). Rode:

    make rodar f=chamados/s3.py
"""
import pandas as pd

from liga.cenarios import motor

LOTES = ["s3_lote_bom", "s3_lote_nulo", "s3_lote_dup", "s3_lote_neg", "s3_lote_orfao"]

# o problema esta aqui: NAO ha teste de dados nenhum. O portao aprova todo lote
# que chega — e foi assim que o dado ruim passou. Faltam as 3 regras do chamado.
veredicto = [(lote, True) for lote in LOTES]

pd.DataFrame(veredicto, columns=["lote", "aprovado"]).to_sql(
    "s3", motor(), schema="chamados", if_exists="replace", index=False)
print("portao gravado em chamados.s3 (%d lotes)" % len(veredicto))
