# O que esta errado

O script faz `to_sql(..., if_exists='replace')`: apaga a tabela e recalcula os
180 dias, marcando tudo como `incremental` e perdendo o historico. Numa carga
incremental, o historico fica parado e so os dias **depois da marca d'agua**
(o ultimo dia ja carregado) entram.
