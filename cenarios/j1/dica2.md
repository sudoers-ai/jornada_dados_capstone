# O que está errado

O script soma o `valor_total` de **todos** os pedidos. Mas o financeiro só conta
o que foi faturado: os pedidos com `status = 'concluido'`. Os `cancelado` não
entram — e são eles que inflam o painel.
