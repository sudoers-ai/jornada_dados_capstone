# O que está errado

O script faz `to_sql(..., if_exists='replace')`: recalcula e sobrescreve a tabela
**inteira**, marcando todos os dias como recalculados. O pedido é o contrário —
corrigir **só** os 3 dias de `chamados.s2_reprocessar` e deixar o resto parado.
