# A taxa de atraso nas entregas esta baixa demais

**De:** Caio, de Operacoes

> Olhei o indicador de **atraso nas entregas** por UF e ele parece **otimista**:
> esta mais baixo do que a gente sente na rua. Desconfio que a conta esta
> dividindo pelo numero errado. O script e o `chamados/j2.py`. Confere pra mim?

**Esta resolvido quando:** a tabela `chamados.j2` tem, por UF, a taxa de atraso em % calculada sobre as **entregas** daquela UF (atrasadas / entregas), e nao sobre todos os pedidos.

## Como resolver

1. Rode: `make rodar f=chamados/j2.py`
2. Lembre: so pedidos **concluidos** viram entrega. Pedido cancelado nao tem entrega, entao nao pode entrar no denominador.
3. Divida pelas entregas da UF, rode de novo e: `make conferir c=j2`
