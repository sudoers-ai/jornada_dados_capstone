# O que esta errado

A carga rodou duas vezes e nao e **idempotente**: o mesmo `pedido_id` aparece
repetido. Ao somar `valor_total` direto, cada pedido repetido conta mais de uma
vez. A camada de consumo tem que tratar cada pedido uma unica vez.
