# O que esta errado

Os eventos de cadastro chegam **repetidos e fora de ordem**. O script faz
`sort_values("evento_em")` e depois `keep="first"` — ou seja, fica com o evento
**mais antigo** de cada cliente. A versao atual e a do **maior** `evento_em`.
