# O que está errado

O script faz `to_sql(..., if_exists='replace')`: apaga a tabela e recalcula os
181 dias, marcando tudo como `incremental` e perdendo o histórico. Numa carga
incremental, o histórico fica parado e só os dias **depois da marca d'água**
(o último dia já carregado) entram.
