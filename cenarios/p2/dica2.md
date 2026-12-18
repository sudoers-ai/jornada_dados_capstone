# O que está errado

`valor_total` já é o total do **pedido**. Ao juntar com `p2_itens`, cada pedido
passa a aparecer uma vez por item (fan-out), e a soma do `valor_total` fica
multiplicada pelo número de itens. É um erro de **grão**.
