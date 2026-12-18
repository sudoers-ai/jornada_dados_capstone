# 🎓 Rubrica da banca

> ⬅️ [README principal](../README.md) · [o contrato](./contrato.md)

A **banca** dá a nota na demonstração (aula 3). O \`make conferir\` é
pré-requisito: ele garante que a entrega está **completa e roda**; a banca
avalia a **qualidade** das escolhas. Na demonstração, a banca **muda um
cenário na hora** (um requisito novo, um pico de volume, um dado sensível que
apareceu) e observa como a equipe raciocina.

## Como pontuar

Cada item vale de **0 a 3**:

| Nota | Quer dizer |
|---|---|
| 0 | ausente ou não funciona |
| 1 | básico: existe, mas raso ou sem justificativa |
| 2 | bom: resolve o pedido, com trade-offs claros |
| 3 | excelente: resolve bem, antecipa problemas e sustenta a mudança de cenário |

## Os itens

| # | Item | O que a banca procura | Peso |
|---|---|---|---|
| 1 | Escopo e foco | problema de negócio claro; foco (analytics/RAG) coerente com o resto | 1 |
| 2 | Requisitos não funcionais | frescor, volume, custo, segurança e disponibilidade com números, não frases vagas | 1 |
| 3 | Arquitetura | o desenho responde a **todos** os requisitos; camadas bem separadas | 2 |
| 4 | ADRs e trade-offs | decisões com alternativas e consequências, não só a escolha | 2 |
| 5 | Pipeline e armazenamento | ingestão, transformação e consumo organizados; reprocessável | 2 |
| 6 | Contratos e qualidade | contratos cobrem o que importa; testes pegam erro de verdade | 2 |
| 7 | Orquestração e monitoramento | dependências corretas; SLOs medíveis; runbook que alguém de plantão usaria | 2 |
| 8 | Governança e segurança | catálogo e linhagem úteis; dado sensível tratado | 1 |
| 9 | Custos | estimativa com base de cálculo; sabe o que mais pesa | 1 |
| 10 | Demonstração e mudança de cenário | roda ao vivo; a equipe reage bem ao cenário novo | 2 |

**Peso total: 16.** Nota final = (soma de item × peso) ÷ 48 × 10.

## Observações para a banca

- A conferência automática (\`make conferir\`) já garante presença, pipeline rodando,
  contratos batendo e testes passando. **Não gaste a banca nisso**: foque em
  qualidade, trade-offs e na reação à mudança de cenário.
- Peça à equipe para abrir **um ADR** e defender a alternativa que descartou.
- A mudança de cenário é sorteada na hora; sugestões em \`docs/cenarios_banca.md\`
  (uso interno da banca; não vem no repositório do aluno).
