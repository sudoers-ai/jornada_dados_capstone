# O que esta errado

`valor_total` ja e o total do **pedido**. Ao juntar com `p2_itens`, cada pedido
passa a aparecer uma vez por item (fan-out), e a soma do `valor_total` fica
multiplicada pelo numero de itens. E um erro de **grao**.
