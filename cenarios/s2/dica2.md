# O que esta errado

O script faz `to_sql(..., if_exists='replace')`: recalcula e sobrescreve a tabela
**inteira**, marcando todos os dias como recalculados. O pedido e o contrario —
corrigir **so** os 3 dias de `chamados.s2_reprocessar` e deixar o resto parado.
