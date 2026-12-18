# O que está errado

Os eventos de cadastro chegam **repetidos e fora de ordem**. O script faz
`sort_values("evento_em")` e depois `keep="first"` — ou seja, fica com o evento
**mais antigo** de cada cliente. A versão atual é a do **maior** `evento_em`.
