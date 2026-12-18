# O que esta errado

`groupby("produto").size()` conta **quantas linhas** cada produto tem — ou seja,
em quantos itens ele aparece. Mas cada linha pode vender 1, 2 ou 3 pecas. O
ranking de vendas e a **soma da coluna quantidade**.
