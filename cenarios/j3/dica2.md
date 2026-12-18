# O que está errado

`groupby("produto").size()` conta **quantas linhas** cada produto tem — ou seja,
em quantos itens ele aparece. Mas cada linha pode vender 1, 2 ou 3 peças. O
ranking de vendas é a **soma da coluna quantidade**.
