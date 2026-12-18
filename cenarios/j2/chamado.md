# A taxa de atraso nas entregas está baixa demais

**De:** Paulo, da Logística

> Olhei o indicador de **atraso nas entregas** por UF e ele parece **otimista**:
> está mais baixo do que a gente sente na rua. Desconfio que a conta está
> dividindo pelo número errado. O script é o `chamados/j2.py`. Confere pra mim?

**Está resolvido quando:** a tabela `chamados.j2` tem, por UF, a taxa de atraso em % calculada sobre as **entregas** daquela UF (atrasadas / entregas), e não sobre todos os pedidos.

## Como resolver

1. Rode: `make rodar f=chamados/j2.py`
2. Lembre: só pedidos **concluídos** viram entrega. Pedido cancelado não tem entrega, então não pode entrar no denominador.
3. Divida pelas entregas da UF, rode de novo e: `make conferir c=j2`
