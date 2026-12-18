# O que esta errado

O script soma o `valor_total` de **todos** os pedidos. Mas o financeiro so conta
o que foi faturado: os pedidos com `status = 'concluido'`. Os `cancelado` nao
entram — e sao eles que inflam o painel.
