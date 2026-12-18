# O que esta errado

O script aprova **todos** os lotes sem olhar os dados — por isso o lote sujo
passou. Faltam os **testes de dados**: `pedido_id` sem nulo e sem repetido,
`valor_total` sem nulo e nao-negativo, e `cliente_id` que exista em
`chamados.s3_clientes`.
